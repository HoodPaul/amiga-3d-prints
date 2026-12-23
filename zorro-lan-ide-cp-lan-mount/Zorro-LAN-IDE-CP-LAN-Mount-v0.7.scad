// Zorro LAN IDE CP - LAN Mount, revision 0.7
// Units mm. x across case, y into case, z upwards.
// Inside case wall y=0. Case aperture x,z = +/-9.5.
// Case fixings x=+/-14,z=0. PCB component side up.
// Print orientation puts case-contact face on build plate.
$fn=64;
print_orientation=true;
case_pitch=28;
socket_overhang=7; // PCB front edge to socket face, user measurement
wall_thickness=1; // ASSUMED: measure actual case; socket face flush outside
pcb_thickness=1.6; // ASSUMED: measure board
housing_height=13.97; // Bel SI-50170-F sheet 3 maximum housing
socket_height=15.21; // envelope including upper EMI spring
socket_width=17.98; // envelope including side EMI springs
opening_width=16.4; // 1 mm added on each side
opening_height=socket_height+0.4-1.25; // top lowered 1.25 mm; bottom retained
top_clearance=0.2;
upright_thickness=2;
base_thickness=2;
pcb_underside=9.5-top_clearance-socket_height-pcb_thickness;
adjust_up=4;
bolt_clearance=3.4;
// Derived from Gerber hole 4 and 7, socket axis at original Y=30.165
hole_x=[-15.4127,15.8293];
edge_to_hole=[4.61262,5.12062];
// socket face at outside wall (-wall_thickness)
board_edge=socket_overhang-wall_thickness;
module yhole(x,z){translate([x,-1,z]) rotate([-90,0,0]) cylinder(h=8,d=bolt_clearance);}
// Top-loading sliding tracks for standard M3 hex nuts.
nut_af=5.7;
nut_depth=2.6;
nut_back_wall=1;
nut_track_top=8;
nut_track_bottom=-adjust_up/2-nut_af/sqrt(3)-1;
// Each leg and holder share an outline; retain original outer foot edges.
function leg_left(i)=min(hole_x[i]-3.5,(i==0?-1:1)*case_pitch/2-4);
function leg_right(i)=max(hole_x[i]+3.5,(i==0?-1:1)*case_pitch/2+4);
module nut_track(i){translate([leg_left(i),upright_thickness-0.01,pcb_underside-base_thickness])
 cube([leg_right(i)-leg_left(i),nut_depth+nut_back_wall+0.01,
       nut_track_top-(pcb_underside-base_thickness)]);}
module nut_track_void(x){translate([x,upright_thickness+nut_depth,0]) rotate([90,0,0])
 linear_extrude(height=nut_depth+0.01) hull(){ // 0.01 mm Boolean overlap at face
 translate([0,-adjust_up/2]) rotate(30) circle(r=nut_af/sqrt(3),$fn=6);
 translate([0,nut_track_top+4]) rotate(30) circle(r=nut_af/sqrt(3),$fn=6);
 }}
module bracket(){difference(){union(){
 for(i=[0:1]) nut_track(i);
 // continuous 2 mm faceplate behind the case, with 2 mm top border
 translate([-18,0,pcb_underside-base_thickness])
 cube([36,upright_thickness,11.5-(pcb_underside-base_thickness)]);
 // Continuous 2 mm feet, matching holder widths; PCB holes unchanged.
 for(i=[0:1]) let(y=board_edge+edge_to_hole[i])
 translate([leg_left(i),0,pcb_underside-base_thickness])
 cube([leg_right(i)-leg_left(i),y+3.5,base_thickness]);
 }
 for(x=[-case_pitch/2,case_pitch/2]) nut_track_void(x);
 // Reduced bezel opening: bottom z=-6.11, top z=8.25
 translate([-opening_width/2,-1,pcb_underside+pcb_thickness-0.2])
 cube([opening_width,upright_thickness+2,opening_height]);
 // slots centred on case aperture centreline; nominal bolts at slot midpoints
 for(x=[-case_pitch/2,case_pitch/2]) hull(){yhole(x,adjust_up/2);yhole(x,-adjust_up/2);}
 for(i=[0:1]) translate([hole_x[i],board_edge+edge_to_hole[i],pcb_underside-4]) cylinder(h=6,d=bolt_clearance);
}}
if(print_orientation) rotate([90,0,0]) bracket(); else bracket();
