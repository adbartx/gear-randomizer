import numpy as np
from functools import reduce
import operator as op

cislo=np.random.randint(0, 2, 16)

enumerate(cislo)

list=list(enumerate(cislo))

index=reduce( op.xor,[i for i, bit in enumerate(cislo) if bit])
cislo[10] = not cislo[10]
print(index)