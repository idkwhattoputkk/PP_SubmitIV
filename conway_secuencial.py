import numpy as np
from time import time

MAX_X = 750
MAX_Y = 750

def posx(x, max_x=MAX_X): return (x + max_x) % max_x
def posy(y, max_y=MAX_Y): return (y + max_y) % max_y
def indice(x, y, max_x=MAX_X): return posx(x) + posy(y) * max_x

def vecinos(x,y,v):
    return (v[indice(x-1,y-1)]+v[indice(x-1,y)]+v[indice(x-1,y+1)]+
            v[indice(x,y-1)] +v[indice(x,y+1)]+
            v[indice(x+1,y-1)]+v[indice(x+1,y)]+v[indice(x+1,y+1)])

def conway(outv, inv):
    for i in range(MAX_X):
        for j in range(MAX_Y):
            n = vecinos(i,j,inv)
            outv[indice(i,j)] = 1 if (inv[indice(i,j)] and n in (2,3)) or (not inv[indice(i,j)] and n == 3) else 0

if __name__ == "__main__":
    tiempos=[]
    for k in range(5):
        v = np.random.choice([1,0], MAX_X*MAX_Y, p=[0.5,0.5]).astype("int32")
        out = np.empty_like(v)
        t1=time(); conway(out,v); t2=time()
        dur=t2-t1
        tiempos.append(dur)
        print(f"Corrida {k+1}: {dur:.3f} s")
    t_min,t_max=min(tiempos),max(tiempos)
    print("\nPromedio (sin min y max):",(sum(tiempos)-t_min-t_max)/3,"s")
