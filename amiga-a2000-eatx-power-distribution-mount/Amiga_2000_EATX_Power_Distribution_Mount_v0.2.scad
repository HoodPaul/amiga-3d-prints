/*
  Amiga 2000 EATX Power Distribution Board Mount, v0.2.
  126 mm mounting centres. Fits a 68 x 12 mm PCB with two M3 fixing holes
  at 62 mm centres.

  A 3 mm plate and two 3 mm x 5 mm ribs reinforce the open span. The ends
  of each rib are 5 mm inward from the centre of the corresponding slot,
  measured along x, leaving flat mounting areas for the metal crossbars.
  The PCB sits on 2 mm posts. M3 nut pockets open on the rear. The rear of
  the plate is flat for the fan-mount surface; nuts are not insulated.
  Print flat on the rear face, with ribs and supports up.
*/
$fn=96;

pcb_length=68.0;
pcb_width=12.0;
pcb_hole_spacing=62.0;
mount_hole_spacing=126.0;
end_margin=6.0;
bar_width=28.0;
plate_thickness=3.0;
post_height=2.0;
post_diameter=9.2;
corner_radius=2.5;
mount_slot_length=6.5;
mount_slot_width=4.5; // M4 clearance or M3 with adequate washers
rib_thickness=3.0;
rib_height=5.0;       // above the top surface of the base plate
rib_end_from_mount_center=5.0;
rib_start=end_margin+rib_end_from_mount_center;
rib_ramp=5.0;
pcb_bolt_clearance=3.4;
nut_across_flats=5.8;
nut_pocket_depth=2.6;

length=mount_hole_spacing+2*end_margin;
center_x=length/2;
center_y=bar_width/2;
mount_x=[end_margin,length-end_margin];
pcb_x=[center_x-pcb_hole_spacing/2,center_x+pcb_hole_spacing/2];
overall_post_height=plate_thickness+post_height;
overall_height=plate_thickness+rib_height;
nut_roof=overall_post_height-nut_pocket_depth;

assert(pcb_hole_spacing<pcb_length);
assert(mount_slot_length>=mount_slot_width);
assert(nut_roof>=1.2,"Need at least 1.2 mm above nut pocket");
assert(post_diameter/2>nut_across_flats/sqrt(3),"Nut pocket extends outside boss");
assert(bar_width>=pcb_width+2*rib_thickness,"PCB must fit between the ribs");
assert(rib_start>=corner_radius,"Ribs must sit over the plate");
assert(rib_end_from_mount_center>mount_slot_length/2,"Rib must end inboard of the slot");
assert(length>2*(rib_start+rib_ramp),"Rib geometry is invalid");

module rounded_plate(){
    hull() for(x=[corner_radius,length-corner_radius],y=[corner_radius,bar_width-corner_radius])
        translate([x,y,0])cylinder(r=corner_radius,h=plate_thickness);
}
module mounting_slot(x){
    hull() for(dx=[-(mount_slot_length-mount_slot_width)/2,(mount_slot_length-mount_slot_width)/2])
        translate([x+dx,center_y,-.1])cylinder(d=mount_slot_width,h=overall_height+.2);
}
module rear_nut_pocket(x){
    translate([x,center_y,-.1])rotate([0,0,30])
        cylinder(r=nut_across_flats/sqrt(3),h=nut_pocket_depth+.1,$fn=6);
}
module pcb_bolt_hole(x){
    translate([x,center_y,-.1])cylinder(d=pcb_bolt_clearance,h=overall_post_height+.2);
}
module edge_rib(y){
    // x/z profile is linearly extruded across the rib width. Ramped ends
    // leave no overhang and reduce abrupt changes in section at the mounting.
    translate([0,y+rib_thickness,plate_thickness])rotate([90,0,0])
        linear_extrude(height=rib_thickness)
            polygon(points=[
                [rib_start,0],
                [rib_start+rib_ramp,rib_height],
                [length-rib_start-rib_ramp,rib_height],
                [length-rib_start,0]
            ]);
}
module bar(){
    difference(){
        union(){
            rounded_plate();
            edge_rib(0);
            edge_rib(bar_width-rib_thickness);
            for(x=pcb_x)translate([x,center_y,plate_thickness])cylinder(d=post_diameter,h=post_height);
        }
        for(x=mount_x)mounting_slot(x);
        for(x=pcb_x){rear_nut_pocket(x);pcb_bolt_hole(x);}
    }
}
bar();
