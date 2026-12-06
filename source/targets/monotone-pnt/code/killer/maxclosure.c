/* Maximum-weight up-set of the odd subcube {x odd, 0 < x < 2^n} (NUMERICAL tool).
 *
 * Node i in [0, V), V = 2^d, d = n-1, represents x = 2i+1 (bit b of i = digit b+1 of x).
 * Given integer weights w[i], find an up-set A (x in A, y >= x coordinatewise => y in A)
 * maximizing sum_{i in A} w[i].  Picard's reduction: s->i cap w[i] (w>0), i->t cap -w[i] (w<0),
 * i -> i|2^b cap INF.  Max closure = sum_{w>0} w - maxflow; A = residual-reachable set from s.
 * Dinic's algorithm on the implicit hypercube graph (forward arcs never saturate; the residual of
 * the reverse arc i|2^b -> i is the flow fl[i*d+b]).
 *
 * usage: maxclosure d weights.bin mask_out.bin      (weights: V little-endian int64)
 * prints: maxflow, sum_pos, closure_value, closure_size, phases
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef int64_t i64;
#define INF ((i64)1 << 62)

static int d;
static i64 V;
static i64 *cs, *ct, *fl;
static int *lev, *it;
static i64 *queue_;
static int levt;
static i64 *pathNode;
static int *pathArc;

static int bfs(void) {
    i64 head = 0, tail = 0;
    for (i64 i = 0; i < V; i++) lev[i] = -1;
    for (i64 i = 0; i < V; i++)
        if (cs[i] > 0) { lev[i] = 1; queue_[tail++] = i; }
    levt = -1;
    while (head < tail) {
        i64 u = queue_[head++];
        if (levt >= 0 && lev[u] + 1 >= levt) continue;
        if (ct[u] > 0 && levt < 0) { levt = lev[u] + 1; continue; }
        for (int b = 0; b < d; b++) {
            i64 bit = (i64)1 << b, v;
            if (!(u & bit)) {
                v = u | bit;
            } else {
                v = u & ~bit;
                if (fl[v * d + b] <= 0) continue;
            }
            if (lev[v] < 0) { lev[v] = lev[u] + 1; queue_[tail++] = v; }
        }
    }
    return levt >= 0;
}

/* residual capacity of arc k out of u (k = 0: to t; 1..d: forward bit k-1; d+1..2d: reverse bit k-d-1),
   target in *pv (-1 for t); returns 0 if arc does not exist */
static inline i64 arc_res(i64 u, int k, i64 *pv) {
    if (k == 0) { *pv = -1; return ct[u]; }
    if (k <= d) {
        int b = k - 1; i64 bit = (i64)1 << b;
        if (u & bit) return 0;
        *pv = u | bit; return INF;
    }
    int b = k - d - 1; i64 bit = (i64)1 << b;
    if (!(u & bit)) return 0;
    i64 v = u & ~bit; *pv = v; return fl[v * d + b];
}

static i64 push_from(i64 src) {
    i64 total = 0;
    int top = 0;
    pathNode[0] = src;
    while (cs[src] > 0) {
        i64 u = pathNode[top];
        int moved = 0;
        while (it[u] <= 2 * d) {
            int k = it[u];
            i64 v = -2;
            i64 r = arc_res(u, k, &v);
            if (r > 0) {
                if (k == 0) {
                    if (lev[u] + 1 == levt) {
                        i64 bott = cs[src] < ct[u] ? cs[src] : ct[u];
                        for (int q = 0; q < top; q++) {
                            i64 w; i64 rr = arc_res(pathNode[q], pathArc[q], &w);
                            if (rr < bott) bott = rr;
                        }
                        cs[src] -= bott; ct[u] -= bott; total += bott;
                        for (int q = 0; q < top; q++) {
                            i64 a = pathNode[q]; int kk = pathArc[q];
                            if (kk <= d) { int b = kk - 1; fl[a * d + b] += bott; }
                            else { int b = kk - d - 1; i64 vv = a & ~((i64)1 << b); fl[vv * d + b] -= bott; }
                        }
                        moved = 2; break;
                    }
                } else if (lev[v] == lev[u] + 1) {
                    pathArc[top] = k; pathNode[++top] = v; moved = 1; break;
                }
            }
            it[u]++;
        }
        if (moved == 1) continue;
        if (moved == 2) { top = 0; continue; }
        /* dead end */
        if (top == 0) break;
        top--; it[pathNode[top]]++;
    }
    return total;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s d weights.bin mask_out.bin\n", argv[0]); return 1; }
    d = atoi(argv[1]); V = (i64)1 << d;
    cs = calloc(V, sizeof(i64)); ct = calloc(V, sizeof(i64));
    fl = calloc((size_t)V * d, sizeof(i64));
    lev = malloc(V * sizeof(int)); it = malloc(V * sizeof(int));
    queue_ = malloc(V * sizeof(i64));
    pathNode = malloc((V + 2) * sizeof(i64)); pathArc = malloc((V + 2) * sizeof(int));
    if (!cs || !ct || !fl || !lev || !it || !queue_ || !pathNode || !pathArc) { fprintf(stderr, "oom\n"); return 2; }
    i64 *w = malloc(V * sizeof(i64));
    FILE *fp = fopen(argv[2], "rb");
    if (!fp || fread(w, sizeof(i64), V, fp) != (size_t)V) { fprintf(stderr, "read error\n"); return 3; }
    fclose(fp);
    i64 sumpos = 0;
    for (i64 i = 0; i < V; i++) {
        if (w[i] > 0) { cs[i] = w[i]; sumpos += w[i]; }
        else ct[i] = -w[i];
    }
    i64 flow = 0; int phases = 0;
    while (bfs()) {
        phases++;
        for (i64 i = 0; i < V; i++) it[i] = 0;
        for (i64 i = 0; i < V; i++)
            if (lev[i] == 1 && cs[i] > 0) flow += push_from(i);
    }
    /* after the last bfs (t unreachable, full BFS), lev[i] >= 0 iff reachable from s */
    unsigned char *mask = malloc(V);
    i64 val = 0, size = 0;
    for (i64 i = 0; i < V; i++) {
        mask[i] = lev[i] >= 0;
        if (mask[i]) { val += w[i]; size++; }
    }
    /* sanity: closure must be an up-set */
    i64 bad = 0;
    for (i64 i = 0; i < V; i++) if (mask[i])
        for (int b = 0; b < d; b++) if (!mask[i | ((i64)1 << b)]) bad++;
    fp = fopen(argv[3], "wb"); fwrite(mask, 1, V, fp); fclose(fp);
    printf("%lld %lld %lld %lld %d %lld\n", (long long)flow, (long long)sumpos, (long long)val,
           (long long)size, phases, (long long)bad);
    return 0;
}
