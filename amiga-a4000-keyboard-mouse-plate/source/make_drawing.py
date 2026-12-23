from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle,Circle
from build_plate import P,cutout_wire

root=Path(__file__).resolve().parent.parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
fig=plt.figure(figsize=(12,7.1),facecolor='#f6f7f9')
fig.text(.065,.93,'AMIGA A4000 KEYBOARD-MOUSE PLATE',fontsize=19,weight='bold',color='#172238')
fig.text(.065,.885,'v0.2  •  All dimensions in mm  •  Check fit against the intended case',fontsize=11,color='#b35415')
ax=fig.add_axes([.065,.31,.71,.50]); ax.set_aspect('equal');ax.axis('off')
ax.add_patch(Rectangle((0,0),85,20,facecolor='#30343a',edgecolor='#161a20',lw=1.2))
ax.plot([6.5,78.5],[18,18],ls='--',lw=1,color='#9bb4ce')
ax.plot([-3,88],[10,10],ls=(0,(5,3,1,3)),lw=.6,color='#7a899b')
# Sample each actual filleted CAD wire edge in traversal order.
edges=list(cutout_wire(P).Edges()); pts=[]
edge=edges.pop(0)
pts.extend([edge.positionAt(i/24).toTuple()[:2] for i in range(25)])
while edges:
    last=pts[-1]
    opts=[]
    for i,e in enumerate(edges):
        for reverse in [False,True]:
            p=e.positionAt(1 if reverse else 0)
            opts.append((math.hypot(p.x-last[0],p.y-last[1]),i,reverse))
    _,i,rev=min(opts);e=edges.pop(i)
    pts.extend([e.positionAt(1-j/24 if rev else j/24).toTuple()[:2] for j in range(1,25)])
for x in [24.974,60.026]:
    ax.add_patch(Polygon([(x+a,10+b) for a,b in pts],facecolor='#f6f7f9',edgecolor='#161a20',lw=.9))
    ax.plot([x,x],[-2,23],color='#7a899b',lw=.65,ls=(0,(5,3,1,3)))
    for dx in [-12.495,12.495]:
        ax.add_patch(Circle((x+dx,10),1.7,facecolor='#f6f7f9',edgecolor='#161a20',lw=.9))

def dim(x1,y1,x2,y2,label,vertical=False,colour='#183d68'):
    ax.annotate('',xy=(x1,y1),xytext=(x2,y2),arrowprops=dict(arrowstyle='<->',color=colour,lw=.9,shrinkA=0,shrinkB=0))
    ax.text((x1+x2)/2 +(-1.6 if vertical else 0),(y1+y2)/2+(0 if vertical else 1.0),label,
            ha='right' if vertical else 'center',va='center' if vertical else 'bottom',
            rotation=90 if vertical else 0,color=colour,fontsize=10,
            bbox=dict(facecolor='#f6f7f9',edgecolor='none',pad=1))
for x in [0,85]:ax.plot([x,x],[-9,0],color='#8291a2',lw=.65)
dim(0,-7,85,-7,'85  overall width')
for y in [0,20]:ax.plot([-10,0],[y,y],color='#8291a2',lw=.65)
dim(-8,0,-8,20,'20',True)
dim(24.974,25,60.026,25,'35.052  PCB port pitch')
for x in [12.479,37.469]:ax.plot([x,x],[10,35],color='#8291a2',lw=.65)
dim(12.479,33,37.469,33,'24.99  fixing pitch')
ax.text(91,13,'4 × Ø3.4\nM3 clearance',fontsize=10,color='#183d68',va='center')
ax.annotate('',xy=(72.521,10),xytext=(90,13),arrowprops=dict(arrowstyle='-',lw=.8,color='#183d68'))
ax.text(91,3,'Port centre height:\n10 above bottom',fontsize=9,color='#7a4c24',va='center')
for x in [5,80]: ax.plot([x,x],[-16,21],color='#be7c3e',lw=.7,ls=':')
dim(5,-16,80,-16,'75 case gap  /  5 overlap each side',colour='#945d2c')
ax.set_xlim(-15,121);ax.set_ylim(-22,40)

side=fig.add_axes([.79,.35,.15,.40]);side.set_aspect('equal');side.axis('off')
side.add_patch(Polygon([(0,0),(2,0),(2,18),(6,18),(6,20),(0,20)],facecolor='#30343a',edgecolor='#161a20',lw=1.2))
side.annotate('',xy=(0,24),xytext=(6,24),arrowprops=dict(arrowstyle='<->',lw=.9,color='#183d68'))
side.text(3,25,'6 total',ha='center',color='#183d68',fontsize=10)
side.text(-2,8,'2 mm face',rotation=90,ha='center',va='center',fontsize=10,color='#183d68')
side.text(8,18,'4 mm inward\nprojection\n2 mm rib height',va='center',fontsize=9,color='#183d68')
side.text(3,-4,'SIDE VIEW',ha='center',fontsize=9,weight='bold',color='#172238')
side.set_xlim(-4,20);side.set_ylim(-6,30)

fig.text(.065,.25,'Verified pattern',fontsize=12,weight='bold',color='#172238')
fig.text(.065,.205,'CN975 / CN976: 35.052 mm apart. Amphenol L717SDE09PA4CH3R: 24.99 mm fixing centres.',fontsize=10,color='#43526a')
fig.text(.065,.15,'Printing and fitting',fontsize=12,weight='bold',color='#172238')
fig.text(.065,.075,'85 mm face with a 72 mm inside rib for a 75 mm case opening. Check height and port alignment before fitting.\nPrint flat outside face down, with the rib upwards. The supplied STL needs no supports.',fontsize=10,color='#43526a',linespacing=1.7)
fig.savefig(root/'Dimensions.svg',facecolor=fig.get_facecolor())
fig.savefig(root/'Dimensions.png',dpi=140,facecolor=fig.get_facecolor())
