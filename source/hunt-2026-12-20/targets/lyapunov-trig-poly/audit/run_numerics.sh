#!/bin/bash
# Audit of P334: command lines behind numerics.out (one thread, no rigour).
# Usage: AUDIT=<this folder>; mkdir work; cd work; then
#   gcc -O3 -march=native -ffast-math -o lyap_audit $AUDIT/lyap_audit.c -lm
#   gcc -O3 -march=native -ffast-math -o toral      $AUDIT/toral_lyap.c -lm
#   gcc -O2 -o ctrl $AUDIT/control_precision.c -lquadmath -lm
#   gcc -O3 -march=native -ffast-math -shared -fPIC -o libs.so $AUDIT/search_small.c -lm     (for search_small.py, in the current folder)
#   bash $AUDIT/run_numerics.sh
# Not included here: the adversarial search (search_small.py), the potentials V = a for other matrices (toral_gen.py),
# and the Fourier truncations (truncations.py); start these three in the same folder.

##### part 1
echo "### positive controls (L = 0 expected)"
echo "f = exp(phi(2x)) + exp(-phi(x)), phi = cos 2 pi x (Bjerkloev), E=-0.1,0,0.1"
./lyap_audit 2 1e8 21 -0.1 0.1 3 e 1 0
echo "same, phi = 0.7 cos 2 pi x + 0.4 sin 4 pi x"
./lyap_audit 2 1e8 22 -0.1 0.1 3 e 0.7 0 0 0.4
echo "K = 3, phi = cos 2 pi x"
./lyap_audit 3 1e8 23 -0.1 0.1 3 e 1 0
echo "step function b0+b1-1 (Shamis), E=-0.1,0,0.1"
./lyap_audit 2 1e8 24 -0.1 0.1 3 s
echo
echo "### K = 2, f = lambda (cos 2 pi x + cos 4 pi x), minimum over |E| <= 2.5+lambda, then fine"

##### part 2
echo "### K = 2, f = lambda (cos 2 pi x + cos 4 pi x): minimum of L over the grid E = -3.2(0.04)3.2+..., N = 2e7; then grid 0.01 around it, N = 1e8"
for l in 2 1.5 1.2 1 0.9 0.8 0.7 0.6 0.5 0.4 0.35 0.3; do
  R=$(python3 -c "print(round(2.04+2*$l,2))"); NE=$(python3 -c "print(min(256,int(2*$R/0.04)+1))")
  E1=$(./lyap_audit 2 2e7 31 -$R 0.04 $NE p $l 0 $l 0 | tail -1 | sed 's/.*E=//')
  S=$(python3 -c "print($E1-0.1)")
  echo "lambda=$l coarse argmin $E1 ; $(./lyap_audit 2 1e8 32 $S 0.01 21 p $l 0 $l 0 | tail -1)"
done

##### part 3
echo "### invariance L(f o T) = L(f): f = cos 2 pi x and f = cos 4 pi x (K = 2), E = 0, 1.5"
./lyap_audit 2 5e7 41 0 1.5 2 p 1 0 | head -2
./lyap_audit 2 5e7 42 0 1.5 2 p 0 0 1 0 | head -2
echo "### full energy scans: grid step 0.04 (N = 2e7) over |E| <= 2.04 + sum|coef|, then step 0.01 near the minimum (N = 1e8)"
scan () { # K R params...
  K=$1; R=$2; shift 2
  NE=$(python3 -c "print(min(256,int(2*$R/0.04)+1))")
  E1=$(./lyap_audit $K 2e7 51 -$R 0.04 $NE p "$@" | tail -1 | sed 's/.*E=//')
  S=$(python3 -c "print($E1-0.1)")
  echo "K=$K f=[$*]: coarse argmin $E1 ; $(./lyap_audit $K 1e8 52 $S 0.01 21 p "$@" | tail -1)"
}
echo "--- cosine"
for l in 0.1 0.25 0.5 1 2; do scan 2 $(python3 -c "print(2.04+$l)") $l 0; done
for l in 0.1 0.25 0.5 1 2; do scan 3 $(python3 -c "print(2.04+$l)") $l 0; done
echo "--- K = 3, lambda (cos 2 pi x + cos 6 pi x)"
for l in 0.4 0.5 0.7 1; do scan 3 $(python3 -c "print(2.04+2*$l)") $l 0 0 0 $l 0; done
echo "--- K = 2, lambda (cos 2 pi x - cos 4 pi x)"
for l in 0.5 1 1.13; do scan 2 $(python3 -c "print(2.04+2*$l)") $l 0 -$l 0; done
echo "--- K = 2, polynomials in exp(4 pi i x) plus a lower term"
scan 2 3.5 0.05 0 1 0
scan 2 4.0 0.05 0 0.7 0 0 0 0.7 0
scan 2 4.5 0.3 0 0.5 0.2 -0.4 0.1 0.3 -0.6
scan 2 4.5 0 0.8 0 0.8

##### part 4
echo "### small coupling in the dangerous family f = lambda (cos 2 pi x + cos 4 pi x), K = 2: is min L / lambda^6 bounded below?"
echo "lambda=0.30"; ./lyap_audit 2 1e9 61 -0.19 0.01 9 p 0.30 0 0.30 0 | tail -1
echo "lambda=0.25"; ./lyap_audit 2 2e9 62 -0.165 0.01 9 p 0.25 0 0.25 0 | tail -1
echo "lambda=0.20"; ./lyap_audit 2 4e9 63 -0.14 0.01 8 p 0.20 0 0.20 0

##### part 5: toral automorphisms
F="1 1 0 1 0 1 1 2 1 1 3 2"
echo "### cat map, TORAL_EXAMPLE: V = lambda f, f = cos x1 + cos x2 + cos(2x1+x2) + cos(3x1+2x2) (times 2 pi)"
echo "lambda=2 near E=1"; ./toral 2 1 1 1 2e7 1 2 1 0 -6 $F
echo "lambda=2, E=0.98 (0.04) 1.02; E=-1,0,2"; ./toral 2 1 1 1 4e6 2 2 0.98 0.04 2 $F; ./toral 2 1 1 1 4e6 3 2 -1 1 4 $F
for l in 1 1.9 2.1 3; do echo "lambda=$l, E=1"; ./toral 2 1 1 1 4e6 4 $l 1 1 1 $F; done
echo "### cat map, TORAL_REMARK: V = 4 cos x1 (cos x2 + cos(x1+x2)), near E=1"
G="1 1 1 1 1 -1 1 2 1 1 0 1"
./toral 2 1 1 1 2e7 5 2 1 0 -6 $G
echo "### A = [[2,1],[3,2]], V = 4 cos x1 cos x2, near E = 0"
H="1 1 1 1 1 -1"
./toral 2 1 3 2 2e7 6 2 0 0 -6 $H
echo "E = 0.02, 1"; ./toral 2 1 3 2 4e6 7 2 0.02 0.98 2 $H

##### part 6: cat map example across the couplings
echo "### cat map, potential lambda*v, v = 2[cos x1 + cos x2 + cos(2x1+x2) + cos(3x1+2x2)] (all coefficients 1): minimum over E, and Herman's bound log(lambda)"
F="2 1 0 2 0 1 2 2 1 2 3 2"
for l in 0.25 0.5 0.8 0.9 0.95 1 1.05 1.1 1.25 1.5 2; do
  R=$(python3 -c "print(round(2.2+8*$l,3))")
  D=$(python3 -c "print(round((2*2.2+16*$l)/126,5))")
  A=$(./toral 2 1 1 1 1e6 11 $l -$R $D 127 $F | sed 's/=/ /g' | sort -k4,4g | sed -n 1p | awk '{print $2}')
  S=$(python3 -c "print(round($A-1.5*$D,5))"); d=$(python3 -c "print(round(3*$D/60,6))")
  M=$(./toral 2 1 1 1 1e7 12 $l $S $d 61 $F | sed 's/=/ /g' | sort -k4,4g | sed -n 1p)
  python3 - "$l" "$M" <<'PY'
import sys,math
l=float(sys.argv[1]); w=sys.argv[2].split()
print(f"lambda={l:5.2f}: min L = {float(w[3]):.5f} +- {float(w[5]):.5f} at E = {float(w[1]):.4f};  log(lambda) = {math.log(l):.4f}")
PY
done

##### part 7: zooms
# successive zooms around the minimum over E (same orbit for all energies of one scan)
zoom() { # a b c d  lambda  range  "terms"
  L=$5; R=$6; F="$7"; C=0; W=$R
  for z in 1 2 3 4 5; do
    D=$(python3 -c "print(repr(2*$W/40))"); S=$(python3 -c "print(repr($C-$W))")
    M=$(./toral $1 $2 $3 $4 4e6 $((20+z)) $L $S $D 41 $F | sed 's/=/ /g' | sort -k4,4g | sed -n 1p)
    C=$(echo $M | awk '{print $2}'); W=$(python3 -c "print(repr($W/8))")
  done
  echo "lambda=$L: min L = $(echo $M | awk '{print $4}') +- $(echo $M | awk '{print $6}') at E = $C (last window +-$(python3 -c "print('%.1e'%($W*8))"))"
}
F="2 1 0 2 0 1 2 2 1 2 3 2"
echo "### cat map, lambda*v, v = example of TORAL_EXAMPLE.md (coefficients 1)"
for l in 0.5 0.8 0.9 0.95 0.98 1 1.02 1.05 1.1; do zoom 2 1 1 1 $l 3 "$F"; done
echo "### cat map, lambda*2cos(2 pi x1)"
for l in 0.5 0.8 1 1.2 1.5; do zoom 2 1 1 1 $l 2.5 "2 1 0"; done
echo "### cat map, lambda*(2cos(2 pi x1)+2cos(2 pi x2))"
for l in 0.5 0.8 1 1.2 1.5; do zoom 2 1 1 1 $l 2.5 "2 1 0 2 0 1"; done

##### part 8: families in which the second-order term of L vanishes at some energy (K = 2, g = cos 2 pi x)
scan () { # label, params...
  T="$1"; shift
  R=$(python3 -c "import sys; print(round(2.04+sum(abs(float(t)) for t in sys.argv[1:]),2))" "$@")
  NE=$(python3 -c "print(min(256,int(2*$R/0.04)+1))")
  E1=$(./lyap_audit 2 2e7 81 -$R 0.04 $NE p "$@" | tail -1 | sed 's/.*E=\([-0-9.]*\).*/\1/')
  S=$(python3 -c "print($E1-0.1)")
  echo "$T f=[$*]: coarse argmin $E1 ; $(./lyap_audit 2 1e8 82 $S 0.01 21 p "$@" | tail -1)"
}
echo "### g + g(2x) + g(4x), times lambda: second-order term vanishes at E = +-1"
for l in 1 0.7 0.5 0.4 0.3 0.2; do scan "lambda=$l" $l 0 $l 0 0 0 $l 0; done
echo "### g + g(4x), times lambda: second-order term vanishes at E = +-sqrt 2"
for l in 1 0.7 0.5 0.4 0.3 0.2; do scan "lambda=$l" $l 0 0 0 0 0 $l 0; done
echo "### g + 2 g(2x) + g(4x), times lambda: second-order term vanishes at E = 0 to a higher order"
for l in 0.6 0.5 0.4 0.35 0.3 0.25; do scan "lambda=$l" $l 0 $(python3 -c "print(2*$l)") 0 0 0 $l 0; done

##### part 9: is the argument of the spectral density D in the small-coupling formula 2k or k?  (E = 2 cos k)
echo "### f = 0.1 (cos 2 pi x + cos 4 pi x), K = 2, D(s) = 1 + cos s"
for E in 1.0 0.5; do
  python3 -c "
import math; k=math.acos($E/2); D=lambda s: 1+math.cos(s); c=0.01/(8*math.sin(k)**2)
print('E=$E: with D(2k) %.6f, with D(k) %.6f' % (c*D(2*k), c*D(k)))"
  ./lyap_audit 2 3e7 91 $E 0.1 1 p 0.1 0 0.1 0 | head -1
done
