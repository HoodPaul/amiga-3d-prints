// Amiga A4000 Keyboard-Mouse Plate v0.2, all dimensions in mm.
// 85 mm plate for a 75 mm opening. Check dimensions against the intended case.
// Outside face lies on the print bed; inside and top rib face upwards.
// Broad side of each D opening is at +Y (installed top).

plate_width = 85;                  // 75 mm gap plus 5 mm overlap per side
plate_height = 20;                 // nominal case dimension
plate_thickness = 2;
port_centre_height = 10;           // nominal distance above bottom
port_pair_offset = 0;              // centred port pattern
port_pitch = 35.052;               // CN975/CN976 PCB origins
fixing_pitch = 24.99;              // Amphenol drawing
fixing_hole_diameter = 3.4;
opening_width = 20.4;              // pre-fillet trapezoid envelope
opening_height = 11.4;
opening_side_angle = 10;
opening_corner_radius = 0.8;
rib_width = 72;                    // retains 1.5 mm clearance at each gap edge
rib_height = 2;
rib_projection = 4;                // added inside depth; total depth = 6
$fn = 96;

module d_opening() {
    inset = opening_height * tan(opening_side_angle);
    offset(r=opening_corner_radius)
        offset(delta=-opening_corner_radius)
            polygon([
                [-opening_width/2, opening_height/2],
                [ opening_width/2, opening_height/2],
                [ opening_width/2-inset,-opening_height/2],
                [-opening_width/2+inset,-opening_height/2]
            ]);
}

module bracket() {
    difference() {
        union() {
            translate([-plate_width/2,0,0])
                cube([plate_width,plate_height,plate_thickness]);
            translate([-rib_width/2,plate_height-rib_height,plate_thickness])
                cube([rib_width,rib_height,rib_projection]);
        }
        for (x=[-port_pitch/2+port_pair_offset,port_pitch/2+port_pair_offset]) {
            translate([x,port_centre_height,-1])
                linear_extrude(height=plate_thickness+2) d_opening();
            for (dx=[-fixing_pitch/2,fixing_pitch/2])
                translate([x+dx,port_centre_height,-1])
                    cylinder(d=fixing_hole_diameter,h=plate_thickness+2);
        }
    }
}

color([0.025,0.025,0.03]) bracket();
