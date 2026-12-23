# Amiga 2000 EATX Power Distribution Board Mount

A reinforced one-piece mounting bar for the [Amiga Power Distribution](https://github.com/HoodPaul/amiga-power-distribution) PCB in a **Fractal Design Focus G** case used for an Amiga 2000 EATX build. It spans two unused fan mounting holes at 126 mm centres.

![Mount with illustrative PCB](Preview.jpg)

The mount fits a **68 × 12 mm PCB with two M3 holes at 62 mm centres**. The PCB sits centrally between the fan-hole fixings. The PCB and fasteners shown are not included in the print files.

## Files

| File | Description |
| --- | --- |
| [3MF](Amiga_2000_EATX_Power_Distribution_Mount_v0.2.3mf) | Print-oriented model in millimetres |
| [STL](Amiga_2000_EATX_Power_Distribution_Mount_v0.2.stl) | Printable mesh; import in millimetres |
| [OpenSCAD](Amiga_2000_EATX_Power_Distribution_Mount_v0.2.scad) | Editable parametric model |
| [Dimensions PNG](Dimensions.png) / [SVG](Dimensions.svg) | Mounting layout and cross section |

The 3MF contains geometry without a printer-specific slicing profile. The dimension drawing is illustrative and is not a full-size drilling template.

## Dimensions

| Feature | Dimension |
| --- | --- |
| Overall bar | 138 × 28 mm |
| Fan mounting centres | 126 mm, with 6.5 × 4.5 mm slots |
| PCB mounting centres | 62 mm |
| Plate / PCB clearance | 3 mm / 2 mm |
| Edge ribs | 3 mm wide × 5 mm above the plate |
| Rib end | 5 mm inboard of each slot centre |
| PCB bolt holes | 3.4 mm diameter |
| Rear M3 nut pockets | 5.8 mm across flats × 2.6 mm deep |
| Overall height at ribs | 8 mm, before the PCB and screw heads |

The 6.5 mm-long mounting slots extend 3.25 mm from each centre, leaving 1.75 mm along the bar from the inner slot end to the beginning of the rib ramp. Check the metal mounting bars do not extend into the ramp. The gap between the ribs is 22 mm, giving a nominal 5 mm each side of the 12 mm PCB; check connector and plug clearance.

## Printing and installation

Print the flat rear on the build plate, with the ribs and PCB supports upwards, at 100% scale. PETG, 0.2 mm layers, at least four walls and solid infill are suggested starting settings for the unsupported span. The roofs above the rear nut pockets need to bridge; inspect the slicer preview and use removable support in the pockets if needed.

Insert two standard M3 nuts into the rear pockets and use two short M3 screws to secure the PCB. Fasten the end slots to the case using suitable screws and washers that cover the slots. The 4.5 mm slot width accommodates M4 clearance; smaller screws require appropriate washers. Check case-hole dimensions and fastener engagement.

The plate protects the soldered middle of the PCB, but the rear nut pockets are open and the fasteners are not insulated. Confirm that the PCB mounting holes and fasteners cannot short 5 V or 12 V to the case. Check solder-tail, connector, metal bar and case-lid clearance before powering the board. Secure cables so they do not pull on the PCB.

## Validation

The 3MF and STL have been checked as a single closed mesh, including the end slots and rear nut pockets. Strength and physical fit depend on the print, fixings and installation; check the first print under the intended load.

## Related project

[Amiga 2000 EATX Case](https://github.com/HoodPaul/Amiga-2000-EATX-Case)
