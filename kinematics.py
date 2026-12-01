"""DABINA V3.0 — Dabi Gizachew Megersa, RUDN. Planar rigid fit.
Python 3 standard library only. Coordinates in mm, angles in radians.
"""
import argparse
import json
import math


def fit(P, Q):
    if len(P) != len(Q) or len(P) < 2 or not all(len(p)==2 and all(math.isfinite(x) for x in p) for p in P+Q):
        raise ValueError('Invalid paired coordinates')
    a, b = ([sum(p[j] for p in A)/len(A) for j in range(2)] for A in (P,Q))
    A = [[p[j]-a[j] for j in range(2)] for p in P]
    B = [[p[j]-b[j] for j in range(2)] for p in Q]
    c = sum(x*X+y*Y for (x,y),(X,Y) in zip(A,B))
    s = sum(x*Y-y*X for (x,y),(X,Y) in zip(A,B))
    if sum(x*x+y*y for x,y in A)<1e-12 or math.hypot(c,s)<1e-12:
        raise ValueError('Degenerate geometry')
    theta = math.atan2(s,c)
    C,S = math.cos(theta),math.sin(theta)
    def rotate(p):
        return [C*p[0]-S*p[1],S*p[0]+C*p[1]]
    T = [x-y for x,y in zip(b,rotate(a))]
    residual = [[q[j]-r[j]-T[j] for j in range(2)] for q,r in zip(Q,map(rotate,P))]
    return dict(theta=theta,rotation_deg=math.degrees(theta),T=T,centroid=[x-y for x,y in zip(b,a)],H=[[C,-S,T[0]],[S,C,T[1]],[0,0,1]],res=residual,rms=math.sqrt(sum(x*x+y*y for x,y in residual)/len(P)))


def verify():
    P=[[0,0],[100,0],[0,50],[100,50]]
    for angle,tx,ty in [(0,0,0),(0,12,-8),(15,12,-8),(-35,-9,2)]:
        a=math.radians(angle); C,S=math.cos(a),math.sin(a)
        Q=[[C*x-S*y+tx,S*x+C*y+ty] for x,y in P]
        r=fit(P,Q)
        assert abs(r['theta']-a)<1e-10 and math.dist(r['T'],[tx,ty])<1e-8 and r['rms']<1e-8
    try: fit([[0,0],[0,0]],[[1,1],[1,1]])
    except ValueError: pass
    else: raise AssertionError('Degenerate geometry accepted')
    print('PASS: four rigid transformations and degenerate geometry rejection')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--verify',action='store_true');p.add_argument('--input');a=p.parse_args()
    if a.verify: verify()
    elif a.input:
        with open(a.input,encoding='utf-8') as f: d=json.load(f)
        print(json.dumps(fit(d['P'],d['Q']),indent=2))
    else: p.print_help()
