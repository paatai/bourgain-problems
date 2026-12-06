#!/bin/sh
# Reproduce every exact certificate and table in NUMERICS.md (about one minute on one core,
# plus the optional long box run for n = 7 at the end).
set -e
cd "$(dirname "$0")"
python3 construct.py                     > construct.out
python3 certify.py certs/r_n*.json       > certify_run.out
python3 sos_check.py certs/r_n*.json     > sos_run.out
python3 bnb_check.py certs/r_n02.json certs/r_n03.json certs/r_n04.json certs/r_n05.json \
        certs/r_n06.json certs/r_n08.json certs/r_n09.json > bnb_run.out
python3 span_dim_exact.py                > span_dim_exact.out
python3 rank_profile.py                  > rank_profile.out
python3 hopf_stiefel.py                  > hopf_stiefel.out
python3 test_certifier.py                > test_certifier.out
python3 sympy_recheck.py                 > sympy_recheck.out
python3 numerical_sanity.py              > numerical_sanity.out
tail -n 1 certify_run.out sos_run.out bnb_run.out sympy_recheck.out test_certifier.out hopf_stiefel.out
# optional, slow (tens of minutes): witness-free box method for the perturbed n = 7 family
# python3 bnb_check.py certs/r_n07.json > bnb_run_n07.out
