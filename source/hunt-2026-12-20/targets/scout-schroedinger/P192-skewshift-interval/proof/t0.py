from verify_lemma1 import *
import time
t=time.time();print(count(Fr(3597,1000),E_MINUS),count(Fr(3597,1000),E_PLUS),time.time()-t)
for e in (Fr(-81,1000),Fr(-798,10000),Fr(-7969,100000),Fr(-7968,100000),Fr(-79,1000)): print(float(e),count(Fr(35974,10000),e),number(Fr(35974,10000),e))
for e in (Fr(-72,1000),Fr(-711,10000),Fr(-70985,1000000),Fr(-70980,1000000),Fr(-70,1000)): print(float(e),count(Fr(39845,10000),e),number(Fr(39845,10000),e))
