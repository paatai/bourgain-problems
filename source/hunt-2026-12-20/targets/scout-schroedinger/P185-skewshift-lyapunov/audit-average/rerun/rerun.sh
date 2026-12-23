G=0.6180339887498949; S=0.4142135623730951
{ ./avg $G 0.4 0.9 1.1 4000000 60; ./avg $G 0.2 0.9 1.1 4000000 60; ./avg $G 0.1 0.9 1.1 4000000 60
./avg $S 0.4 -0.6 -0.4 4000000 60; ./avg $S 0.2 -0.6 -0.4 4000000 60; ./avg $S 0.1 -0.6 -0.4 4000000 60; } > avg_re.out
diff avg_re.out ../frozen-average/avg.out && echo "avg.out reproduced exactly"
(time python3 ../frozen-average/m4.py) > m4_re.out 2> m4_re.err; diff m4_re.out ../frozen-average/m4.out && echo "m4.out reproduced exactly"; tail -4 m4_re.err
