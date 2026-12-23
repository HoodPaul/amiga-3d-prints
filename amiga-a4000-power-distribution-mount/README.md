# Amiga 4000 Power Distribution Board Mount

A one-piece mounting bracket for the [Amiga Power Distribution](https://github.com/HoodPaul/amiga-power-distribution) PCB on the side of an optical drive in an Amiga 4000. The PCB mounting row sits 25 mm above the drive fixing row, with a protective backing behind the board.

![Mount with illustrative PCB](Preview.jpg)

The mount fits a **68 × 12 mm PCB with two M3 holes at 62 mm centres**. Check the actual drive and case clearances before printing, including any CPU fan, the drive top and case lid. The illustration shows a reference PCB; the PCB and fasteners are not included in the print files.

## Files

| File | Description |
| --- | --- |
| [3MF](Amiga_A4000_Power_Distribution_Mount_v0.3.3mf) | Print-oriented model in millimetres |
| [STL](Amiga_A4000_Power_Distribution_Mount_v0.3.stl) | Printable mesh; import in millimetres |
| [OpenSCAD](Amiga_A4000_Power_Distribution_Mount_v0.3.scad) | Editable parametric model |
| [Dimensions PNG](Dimensions.png) / [SVG](Dimensions.svg) | Front and rear layout drawing |

The 3MF contains geometry without a printer-specific slicing profile. The dimension drawing is illustrative and is not a full-size drilling template.

## Dimensions

| Feature | Dimension |
| --- | --- |
| Overall bracket | 91.5 × 38.5 mm |
| CD-ROM fixing centres | 79.5 mm nominal, with 5.5 × 3.5 mm slots |
| PCB fixing centres | 62 mm |
| Vertical offset between fixing rows | 25 mm centre to centre |
| Plate / PCB clearance | 2 mm / 2 mm |
| PCB bolt holes | 3.4 mm diameter |
| Rear M3 nut pockets | 5.8 mm across flats × 2.6 mm deep |
| Overall height at PCB supports | 4 mm, before the PCB and screw heads |

## Printing and installation

Print the flat rear on the build plate, with the supports upwards, at 100% scale. PETG, 0.2 mm layers, at least four walls and solid infill are suggested starting settings. The roofs above the rear nut pockets need to bridge; inspect the slicer preview and use removable support in the pockets if needed.

Insert two standard M3 nuts into the rear pockets and use two short M3 screws to secure the PCB. Attach the bracket using two suitable screws through the optical-drive slots. Choose screw lengths for the actual PCB and drive, keeping PCB screw tips within the rear face and drive screws within the drive manufacturer's permitted engagement depth.

The plate separates the soldered middle of the PCB from the drive, but the rear nut pockets are open and the fasteners are not insulated. Confirm that the PCB mounting holes and fasteners cannot short 5 V or 12 V to the drive case. Check solder tails clear the plate and supports, and verify connector pinouts before powering the board.

## Validation

The 3MF and STL have been checked as a single closed mesh. The nominal mounting geometry has been verified digitally; physical case, drive and fan clearances depend on the installation.
