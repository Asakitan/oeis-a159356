from collections import Counter
from math import comb
from itertools import product

def direct(n):
    origins=list(product((0,1),repeat=2))
    states={(0,0,0,0):1}
    for i,j in product(range(n),repeat=2):
        mask=tuple(int(r<=i<r+n-1 and c<=j<c+n-1) for r,c in origins)
        following=Counter(states)
        for v,mult in states.items():
            for s in (1,4):
                w=tuple(x+s*t for x,t in zip(v,mask))
                if max(w)<=4:
                    following[w]+=mult
        states=following
    return states[4,4,4,4]

def polynomial(n):
    co=(-185184,518112,-555412,236596,32735,-78248,34142,-6716,519)
    y=sum(c*n**i for i,c in enumerate(co))
    assert y%288==0
    return y//288

seq=[0]*3+[direct(n) for n in range(3,12)]
assert seq[3:]==[polynomial(n) for n in range(3,12)]
num=[sum((-1)**j*comb(9,j)*seq[n-j] for j in range(min(n,9)+1)) for n in range(12)]
h=[1,0,722,12589,36357,22846,692,-535,-12,0]
assert num==[0,0]+[h[j]-(-1)**j*comb(9,j) for j in range(10)]
print("Exact array counts at nine proof nodes:",*seq[3:])
print("Numerator coefficients:",*num)
