/*
  Amiga 4000 Power Distribution Board Mount, v0.3.
  PCB mounting centres are 25 mm ABOVE CD-ROM mounting-slot centres.
  Two hexagonal M3 nut pockets open on the rear (drive side); round bolt
  clearance holes pass from the PCB supports into the nut pockets.

  Coordinates: x along PCB length; y upwards when fitted (PCB is above
  CD screws); z outward from CD side, z=0 is against the drive.
  Keep PCB screw ends within the rear face. Mounting nuts are not
  electrically isolated from the drive casing.
*/
$fn=96;

pcb_length=68.0;
pcb_width=12.0;
pcb_hole_spacing=62.0;
cd_hole_spacing=79.5;      // provisional; elongated slots allow adjustment
vertical_offset=25.0;      // centre of CD slot to centre of PCB hole
cd_y=5.5;                  // slot centre above the bracket's bottom edge
top_margin=2.0;            // above the 12 mm wide PCB
end_margin=6.0;
plate_thickness=2.0;
post_height=2.0;           // PCB clearance above flat plate
post_diameter=9.2;
corner_radius=2.5;
cd_slot_length=5.5;
cd_slot_width=3.5;
pcb_bolt_clearance=3.4;
nut_across_flats=5.8;
nut_pocket_depth=2.6;

length=cd_hole_spacing+2*end_margin;
pcb_y=cd_y+vertical_offset;
plate_width=pcb_y+pcb_width/2+top_margin;
mid_x=length/2;
pcb_x=[mid_x-pcb_hole_spacing/2,mid_x+pcb_hole_spacing/2];
cd_x=[end_margin,length-end_margin];
overall_height=plate_thickness+post_height;
nut_roof=overall_height-nut_pocket_depth;

assert(pcb_hole_spacing<pcb_length);
assert(cd_y>cd_slot_width/2);
assert(plate_width-pcb_y>=pcb_width/2);
assert(cd_slot_length>=cd_slot_width);
assert(nut_roof>=1.2,"Need at least 1.2 mm above nut pocket");
assert(post_diameter/2>nut_across_flats/sqrt(3),"Nut pocket extends outside boss");

module rounded_plate(){
    hull() for(x=[corner_radius,length-corner_radius],y=[corner_radius,plate_width-corner_radius])
        translate([x,y,0]) cylinder(r=corner_radius,h=plate_thickness);
}
module drive_slot(x){
    hull() for(dx=[-(cd_slot_length-cd_slot_width)/2,(cd_slot_length-cd_slot_width)/2])
        translate([x+dx,cd_y,-.1]) cylinder(d=cd_slot_width,h=overall_height+.2);
}
module rear_nut_pocket(x){
    translate([x,pcb_y,-.1]) rotate([0,0,30])
        cylinder(r=nut_across_flats/sqrt(3),h=nut_pocket_depth+.1,$fn=6);
}
module pcb_bolt_hole(x){
    translate([x,pcb_y,-.1])cylinder(d=pcb_bolt_clearance,h=overall_height+.2);
}
module mount(){
    difference(){
        union(){
            rounded_plate();
            for(x=pcb_x)translate([x,pcb_y,plate_thickness])cylinder(d=post_diameter,h=post_height);
        }
        for(x=cd_x)drive_slot(x);
        for(x=pcb_x){rear_nut_pocket(x);pcb_bolt_hole(x);}
    }
}
mount();
