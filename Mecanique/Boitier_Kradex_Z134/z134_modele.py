import cadquery as cq, math
# Kradex Z134 (ABS, noir) - cotes plan Kradex 2025 : 148 x 70 x 35 mm
# origine : centre du boitier, fond exterieur (z = 0), z vers le haut
L_EAR, W = 148.0, 70.0          # plaque de fond avec oreilles
L_B, W_B = 119.8, 70.0          # embase : exterieur
L_I, W_I = 115.0, 65.0          # embase : interieur
H_B = 8.0                       # hauteur embase (plan de joint)
FLOOR = 2.0                     # fond
EAR_T = 3.0                     # epaisseur des oreilles
H_TOT = 35.0
CL_B, CW_B = 119.45, 69.45      # couvercle, bas
CL_T, CW_T = 113.7, 63.7        # couvercle, haut
WALL_C, TOP_C = 2.0, 2.0
POST_XY, POST_D, POST_H = (39.0, 18.5), 5.2, 7.5     # piliers PCB (haut a z = 7,5)
BOSS_XY, BOSS_D_B, BOSS_D_C, BOSS_Z = (50.0, 27.5), 7.0, 5.95, 9.1
quad=lambda x,y:[(sx*x,sy*y) for sx in (-1,1) for sy in (-1,1)]

# ---------- EMBASE
plate=cq.Workplane('XY').sketch().rect(L_EAR,W).vertices().fillet(14).finalize().extrude(EAR_T)
body=cq.Workplane('XY').sketch().rect(L_B,W_B).vertices().fillet(6).finalize().extrude(H_B)
base=plate.union(body)
cav=cq.Workplane('XY').workplane(offset=FLOOR).sketch().rect(L_I,W_I).vertices().fillet(4).finalize().extrude(H_B)
base=base.cut(cav)
# levre de centrage du couvercle (0,6 x 1 mm) sur le haut de la paroi
lip=cq.Workplane('XY').workplane(offset=H_B-1).sketch().rect(L_B,W_B).vertices().fillet(6).rect(L_B-1.2,W_B-1.2,mode='s').finalize().extrude(1)
base=base.cut(lip)
# oreilles : trou central D4,5 + 2 boutonnieres 16 x 4,5 (entraxe 134)
for sx in (-1,1):
    x=sx*67.0
    base=base.cut(cq.Workplane('XY').center(x,0).circle(2.25).extrude(EAR_T+1))
    for sy in (-1,1):
        base=base.cut(cq.Workplane('XY').center(x,sy*16).slot2D(16,4.5,90).extrude(EAR_T+1))
# piliers PCB
for x,y in quad(*POST_XY):
    p=cq.Workplane('XY').workplane(offset=FLOOR-0.1).center(x,y).circle(POST_D/2).extrude(POST_H-FLOOR+0.1)
    base=base.union(p).cut(cq.Workplane('XY').workplane(offset=POST_H-5).center(x,y).circle(1.25).extrude(5.1))
# fûts de vis du couvercle (vis par le dessous)
for x,y in quad(*BOSS_XY):
    b=cq.Workplane('XY').center(x,y).circle(BOSS_D_B/2).extrude(BOSS_Z)
    base=base.union(b).cut(cq.Workplane('XY').center(x,y).circle(1.6).extrude(BOSS_Z+1))
    base=base.cut(cq.Workplane('XY').center(x,y).circle(2.9).extrude(3.0))   # lamage
# ---------- COUVERCLE
h=H_TOT-H_B
taper=math.degrees(math.atan(((CL_B-CL_T)/2)/h))
cov=(cq.Workplane('XY').workplane(offset=H_B).sketch().rect(CL_B,CW_B).vertices().fillet(6).finalize()
     .extrude(h,taper=taper))
try: cov=cov.faces('>Z').edges().fillet(2.0)
except Exception as e: print('fillet top skipped',e)
inner=(cq.Workplane('XY').workplane(offset=H_B-0.01).sketch().rect(CL_B-2*WALL_C,CW_B-2*WALL_C).vertices().fillet(4.5).finalize()
     .extrude(h-TOP_C+0.01,taper=taper))
cov=cov.cut(inner)
for x,y in quad(*BOSS_XY):
    b=cq.Workplane('XY').workplane(offset=BOSS_Z).center(x,y).circle(BOSS_D_C/2).extrude(H_TOT-TOP_C-BOSS_Z+0.2)
    cov=cov.union(b).cut(cq.Workplane('XY').workplane(offset=BOSS_Z).center(x,y).circle(1.25).extrude(12))
# ---------- export
col=cq.Color(0.13,0.13,0.14)
for name,obj in (('Base',base),('Cover',cov)):
    a=cq.Assembly(name=f'Kradex_Z134_{name}'); a.add(obj,name=f'Z134_{name}',color=col)
    a.save(f'Kradex_Z134_{name}.step')
    bb=obj.val().BoundingBox(); print(name, round(bb.xlen,2),round(bb.ylen,2),round(bb.zmin,2),round(bb.zmax,2))
a=cq.Assembly(name='Kradex_Z134'); a.add(base,name='Base',color=col); a.add(cov,name='Cover',color=cq.Color(0.2,0.2,0.22)); a.save('Kradex_Z134.step')
cq.exporters.export(base.union(cov),'z134_preview.stl')
