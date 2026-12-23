#!/bin/bash
# complete scan of [-1.6,1.6]: one energy in every cell of length lambda^2 (0.05), lambda^2/2 (0.1), lambda^2/4 (0.2)
cd "$(dirname "$0")"
( for a in gold sqrt2 e cub3; do timeout 300 /tmp/c1_dos $a 0.2 320 100000 11; timeout 300 /tmp/c1_dos $a 0.1 640 100000 12; timeout 300 /tmp/c1_dos $a 0.05 1280 100000 13; done ) > c1_scan.txt 2>&1
echo done >> c1_scan.txt
