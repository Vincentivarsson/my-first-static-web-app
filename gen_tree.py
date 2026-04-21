import math

def vadd(a,b): return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
def vsub(a,b): return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def vscale(v,s): return (v[0]*s,v[1]*s,v[2]*s)
def vdot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def vcross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def vnorm(v):
    l=math.sqrt(vdot(v,v))
    return vscale(v,1/l) if l>1e-10 else (0,0,1)

tris=[]

def emit_tri(a,b,c):
    n=vnorm(vcross(vsub(b,a),vsub(c,a)))
    tris.append((n,a,b,c))

def branch(p1,p2,w1,w2,cs=True,ce=True):
    d=vnorm(vsub(p2,p1))
    up=(1,0,0) if abs(d[2])>0.9 else (0,0,1)
    r=vnorm(vcross(d,up))
    u=vnorm(vcross(r,d))
    def c(p,w,rs,us): return vadd(p,vadd(vscale(r,w*rs),vscale(u,w*us)))
    A1,B1,C1,D1=c(p1,w1,1,1),c(p1,w1,-1,1),c(p1,w1,-1,-1),c(p1,w1,1,-1)
    A2,B2,C2,D2=c(p2,w2,1,1),c(p2,w2,-1,1),c(p2,w2,-1,-1),c(p2,w2,1,-1)
    emit_tri(A1,B2,B1); emit_tri(A1,A2,B2)
    emit_tri(D1,C1,C2); emit_tri(D1,C2,D2)
    emit_tri(A1,D1,D2); emit_tri(A1,D2,A2)
    emit_tri(B1,C2,C1); emit_tri(B1,B2,C2)
    if cs: emit_tri(A1,B1,C1); emit_tri(A1,C1,D1)
    if ce: emit_tri(A2,D2,C2); emit_tri(A2,C2,B2)

# Trunk
branch((0,0,0),(0,0,80),6,2.5)

# 4 main branches
branch((0,0,50),(38,8,88),2.5,1.8,cs=False)
branch((0,0,55),(-35,-5,90),2.5,1.8,cs=False)
branch((0,0,48),(10,38,85),2.5,1.8,cs=False)
branch((0,0,60),(-8,-32,92),2.5,1.8,cs=False)

# Sub-branches from B1 (38,8,88)
branch((38,8,88),(58,-5,110),1.8,1.0,cs=False)
branch((38,8,88),(55,22,112),1.8,1.0,cs=False)
branch((38,8,88),(42,10,118),1.8,1.0,cs=False)

# Sub-branches from B2 (-35,-5,90)
branch((-35,-5,90),(-55,8,110),1.8,1.0,cs=False)
branch((-35,-5,90),(-52,-18,112),1.8,1.0,cs=False)
branch((-35,-5,90),(-38,-5,118),1.8,1.0,cs=False)

# Sub-branches from B3 (10,38,85)
branch((10,38,85),(-5,58,108),1.8,1.0,cs=False)
branch((10,38,85),(28,55,110),1.8,1.0,cs=False)
branch((10,38,85),(12,42,116),1.8,1.0,cs=False)

# Sub-branches from B4 (-8,-32,92)
branch((-8,-32,92),(-22,-50,112),1.8,1.0,cs=False)
branch((-8,-32,92),(8,-52,110),1.8,1.0,cs=False)
branch((-8,-32,92),(-8,-35,118),1.8,1.0,cs=False)

# Tertiary branches
branch((58,-5,110),(72,-12,124),1.0,0.5,cs=False)
branch((58,-5,110),(68,8,126),1.0,0.5,cs=False)
branch((55,22,112),(70,32,126),1.0,0.5,cs=False)
branch((55,22,112),(56,38,128),1.0,0.5,cs=False)
branch((42,10,118),(52,5,132),1.0,0.5,cs=False)
branch((42,10,118),(45,22,130),1.0,0.5,cs=False)

branch((-55,8,110),(-70,18,124),1.0,0.5,cs=False)
branch((-55,8,110),(-68,-6,126),1.0,0.5,cs=False)
branch((-52,-18,112),(-65,-28,126),1.0,0.5,cs=False)
branch((-52,-18,112),(-50,-32,128),1.0,0.5,cs=False)
branch((-38,-5,118),(-48,5,132),1.0,0.5,cs=False)

branch((-5,58,108),(-18,70,124),1.0,0.5,cs=False)
branch((-5,58,108),(5,72,126),1.0,0.5,cs=False)
branch((28,55,110),(40,68,126),1.0,0.5,cs=False)
branch((28,55,110),(25,70,128),1.0,0.5,cs=False)
branch((12,42,116),(18,55,130),1.0,0.5,cs=False)

branch((-22,-50,112),(-35,-62,126),1.0,0.5,cs=False)
branch((-22,-50,112),(-15,-66,128),1.0,0.5,cs=False)
branch((8,-52,110),(22,-65,126),1.0,0.5,cs=False)
branch((8,-52,110),(5,-68,128),1.0,0.5,cs=False)
branch((-8,-35,118),(-15,-48,132),1.0,0.5,cs=False)

# Write STL
lines=["solid tree"]
for n,a,b,c in tris:
    lines.append(f"  facet normal {n[0]:.6f} {n[1]:.6f} {n[2]:.6f}")
    lines.append("    outer loop")
    for v in (a,b,c):
        lines.append(f"      vertex {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}")
    lines.append("    endloop")
    lines.append("  endfacet")
lines.append("endsolid tree")
print('\n'.join(lines))
