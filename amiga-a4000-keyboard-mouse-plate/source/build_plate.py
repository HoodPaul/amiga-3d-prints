"""Amiga A4000 Keyboard-Mouse Plate v0.2. All dimensions in mm.

Connector pattern verified against Acill PCB and Amphenol drawing.
An 85 mm plate for a 75 mm opening. Check the actual case and connector fit.
Run with CadQuery 2.7+. Outputs are placed in the project directory.
Optionally pass --connector-step PATH to repeat the manufacturer-model check.
"""
from pathlib import Path
import argparse
import json
import math
import cadquery as cq

OUT = Path(__file__).resolve().parent.parent
P = dict(width=85.0, height=20.0, face_thickness=2.0,
         port_pitch=35.052, port_centre_height=10.0,
         port_pair_offset=0.0, fixing_pitch=24.99, fixing_hole=3.4,
         cutout_width=20.4, cutout_height=11.4, cutout_angle=10.0,
         cutout_corner=0.8, rib_height=2.0, rib_projection=4.0, rib_width=72.0, case_gap=75.0)

def cutout_wire(p):
    w, h = p['cutout_width'], p['cutout_height']
    inset = h * math.tan(math.radians(p['cutout_angle']))
    # Installed top is +Y. Broad side of the D is at the top.
    vertices = [(-w/2,h/2),(w/2,h/2),(w/2-inset,-h/2),(-w/2+inset,-h/2)]
    wire = cq.Workplane('XY').polyline(vertices).close().val()
    return wire.fillet2D(p['cutout_corner'], wire.Vertices())

def build(p=P):
    w,h,t = p['width'],p['height'],p['face_thickness']
    plate = cq.Workplane('XY').box(w,h,t,centered=(True,False,False))
    rib = cq.Workplane('XY').box(p['rib_width'],p['rib_height'],p['rib_projection'],
                                centered=(True,False,False)).translate((0,h-p['rib_height'],t))
    part = plate.union(rib)
    wire = cutout_wire(p)
    for x in [-p['port_pitch']/2+p['port_pair_offset'], p['port_pitch']/2+p['port_pair_offset']]:
        slot = cq.Workplane('XY').add(wire).toPending().extrude(t+2).translate((x,p['port_centre_height'],-1))
        part = part.cut(slot)
        for dx in [-p['fixing_pitch']/2,p['fixing_pitch']/2]:
            hole=cq.Workplane('XY').circle(p['fixing_hole']/2).extrude(t+2).translate((x+dx,p['port_centre_height'],-1))
            part=part.cut(hole)
    return part.clean()

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--connector-step',type=Path,help='Path to the original Amphenol connector STEP model')
    args=parser.parse_args()
    part=build()
    shape=part.val()
    assert shape.isValid(), 'Invalid CAD solid'
    assert len(shape.Solids())==1, 'Bracket must be one connected solid'
    bb=shape.BoundingBox()
    assert abs(bb.xlen-P['width'])<1e-6
    assert abs(bb.ylen-P['height'])<1e-6
    assert abs(bb.zlen-(P['face_thickness']+P['rib_projection']))<1e-6
    name='Amiga_A4000_Keyboard_Mouse_Plate_v0.2'
    cq.exporters.export(part,str(OUT/(name+'.stl')),tolerance=0.015,angularTolerance=0.05)
    cq.exporters.export(part,str(OUT/(name+'.step')))
    vertices, triangles = shape.tessellate(0.015,0.05)
    mesh={'vertices':[v.toTuple() for v in vertices],'triangles':triangles}
    (OUT/'mesh.json').write_text(json.dumps(mesh))
    report={'status':'Digital geometry checks only; physical fit not recorded',
            'parameters_mm':P,'valid_CAD':shape.isValid(),'solid_count':len(shape.Solids()),
            'bounds_mm':[bb.xlen,bb.ylen,bb.zlen], 'volume_mm3':shape.Volume(),
            'fixing_centres_x_from_left_mm':[
                P['width']/2+x+dx for x in [-P['port_pitch']/2,P['port_pitch']/2]
                for dx in [-P['fixing_pitch']/2,P['fixing_pitch']/2]],
            'triangles':len(triangles),
            'overlap_each_side_mm':(P['width']-P['case_gap'])/2,
            'rib_clearance_each_side_of_gap_mm':(P['case_gap']-P['rib_width'])/2}
    # Compare bracket and rib against the actual manufacturer connector model.
    # The flange mating plane is y=-0.4 in the Amphenol STEP coordinate system.
    model_path=args.connector_step
    if model_path is not None:
        if not model_path.is_file():
            parser.error('Connector STEP file does not exist')
        connector=cq.importers.importStep(str(model_path)).val()
        clashes=[]
        for x in [-P['port_pitch']/2,P['port_pitch']/2]:
            placed=connector.rotate((0,0,0),(1,0,0),90).translate((x,P['port_centre_height']-6.275,P['face_thickness']+0.4))
            clash=shape.intersect(placed)
            clashes.append(clash.Volume())
        report['manufacturer_STEP_interference_mm3']=clashes
        assert max(clashes)<1e-5, f'Connector interference: {clashes}'
        report['rib_to_connector_flange_vertical_gap_mm']=P['height']-P['rib_height']-(P['port_centre_height']+6.275)
    (OUT/'Validation.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
