# -*- coding: utf-8 -*-
"""Genera sopas de letras y crucigramas (determinista) a partir de juegos_src.py."""
import random

def sopa(words,seed):
    rnd=random.Random(seed);n=max(11,max(len(w) for w in words)+2)
    D=[(0,1),(1,0),(1,1),(0,-1),(-1,0),(-1,-1),(1,-1),(-1,1)]
    for intento in range(200):
        g=[[''] * n for _ in range(n)];ok=True;pos={}
        for w in sorted(words,key=len,reverse=True):
            puesto=False
            for _ in range(300):
                dr,dc=rnd.choice(D[:3] if rnd.random()<.55 else D)
                r=rnd.randrange(n);c=rnd.randrange(n)
                er,ec=r+dr*(len(w)-1),c+dc*(len(w)-1)
                if not(0<=er<n and 0<=ec<n):continue
                if all(g[r+dr*i][c+dc*i] in('',w[i]) for i in range(len(w))):
                    for i,ch in enumerate(w):g[r+dr*i][c+dc*i]=ch
                    pos[w]=[r,c,dr,dc];puesto=True;break
            if not puesto:ok=False;break
        if ok:break
    else:raise SystemExit('sopa: no cabe '+str(words))
    abc='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return {'n':n,'g':[''.join(ch or rnd.choice(abc) for ch in row) for row in g],'w':words,'p':[pos[w] for w in words]}

def crucigrama(items,seed):
    rnd=random.Random(seed)
    items=sorted(items,key=lambda x:-len(x[0]))
    best=None
    for intento in range(400):
        order=items[:1]+rnd.sample(items[1:],len(items)-1) if intento else items
        cells={};placed=[]
        def can(w,r,c,d):
            dr,dc=(0,1) if d==0 else(1,0);cross=0
            if (r-dr,c-dc) in cells or (r+dr*len(w),c+dc*len(w)) in cells:return -1
            for i,ch in enumerate(w):
                p=(r+dr*i,c+dc*i)
                if p in cells:
                    if cells[p]!=ch:return -1
                    cross+=1
                else:
                    if (p[0]+dc,p[1]+dr) in cells or (p[0]-dc,p[1]-dr) in cells:return -1
            return cross
        for k,(w,cl) in enumerate(order):
            if k==0:
                for i,ch in enumerate(w):cells[(0,i)]=ch
                placed.append((w,cl,0,0,0));continue
            opts=[]
            for (pw,pc,pr,pcc,pd) in placed:
                for i,ch in enumerate(w):
                    for j,ch2 in enumerate(pw):
                        if ch!=ch2:continue
                        d=1-pd
                        r,c=(pr+j-0,pcc-i) if d==1 else(pr-i,pcc+j)
                        if pd==1: r,c=pr+j,pcc-i  # existente vertical, nueva horizontal
                        else: r,c=pr-i,pcc+j      # existente horizontal, nueva vertical
                        x=can(w,r,c,d)
                        if x>=1:opts.append((x,r,c,d))
            if opts:
                opts.sort(key=lambda o:-o[0]);_,r,c,d=opts[0] if rnd.random()<.6 else rnd.choice(opts)
                dr,dc=(0,1) if d==0 else(1,0)
                for i,ch in enumerate(w):cells[(r+dr*i,c+dc*i)]=ch
                placed.append((w,cl,r,c,d))
        def area(cs):
            return (max(r for r,c in cs)-min(r for r,c in cs)+1)*(max(c for r,c in cs)-min(c for r,c in cs)+1)
        if best is None or len(placed)>len(best[1]) or(len(placed)==len(best[1]) and area(cells)<area(best[0])):best=(dict(cells),placed)
    cells,placed=best
    r0=min(r for r,c in cells);c0=min(c for r,c in cells)
    R=max(r for r,c in cells)-r0+1;C=max(c for r,c in cells)-c0+1
    ent=[{'w':w,'k':cl,'r':r-r0,'c':c-c0,'d':d} for w,cl,r,c,d in placed]
    starts=sorted({(e['r'],e['c']) for e in ent});num={p:i+1 for i,p in enumerate(starts)}
    for e in ent:e['n']=num[(e['r'],e['c'])]
    ent.sort(key=lambda e:(e['d'],e['n']))
    return {'R':R,'C':C,'e':ent}

def juego(items,seed,preg=None):
    cw=crucigrama(items,seed)
    usados={e['w'] for e in cw['e']}
    ws=sopa([w for w,_ in items],seed+1)
    if preg:ws['q']=preg
    return {'cw':cw,'ws':ws}


def nuevo(spec,seed):
    """spec = (tipo, intro, items): tipo 'rel' | 'ord' | 'ws' | 'cw'."""
    k,intro,items=spec
    if k=='rel':return {'k':'rel','i':intro,'p':[list(x) for x in items]}
    if k=='ord':return {'k':'ord','i':intro,'s':list(items)}
    if k=='ws':
        ws=sopa([w for w,_ in items],seed);ws['q']=[q for _,q in items];return {'k':'ws','ws':ws}
    if k=='cw':return {'k':'cw','cw':crucigrama([tuple(x) for x in items],seed)}
    raise SystemExit('tipo de juego desconocido '+k)
