# Amiga A4000 Keyboard-Mouse Plate

A one-piece cover plate for the two side-mounted DE-9 mouse/joystick ports on an Amiga A4000D. The 85 mm-wide face covers a 75 mm case opening with 5 mm overlap on each side when centred. An inside top rib stiffens the plate while leaving the overlapping ends flat against the case.

![Amiga A4000 Keyboard-Mouse Plate](Preview.png)

## Files

| File | Description |
| --- | --- |
| [STL](Amiga_A4000_Keyboard_Mouse_Plate_v0.2.stl) | Printable mesh; import in millimetres |
| [STEP](Amiga_A4000_Keyboard_Mouse_Plate_v0.2.step) | Editable CAD solid |
| [OpenSCAD](Amiga_A4000_Keyboard_Mouse_Plate_v0.2.scad) | Editable parametric model |
| [Dimensions PNG](Dimensions.png) / [SVG](Dimensions.svg) | Front and side dimension drawing |
| [CadQuery source](source/build_plate.py) | Generates the STL and STEP |
| [Validation](Validation.json) | Recorded geometry and connector-clearance checks |

Current revision: **v0.2**. The drawing is not a full-size drilling template.

## Dimensions

| Feature | Dimension |
| --- | --- |
| Overall face | 85 × 20 mm |
| Face thickness | 2 mm |
| Intended case opening | 75 mm wide |
| Side overlap | 5 mm per side when centred |
| Port centre spacing | 35.052 mm |
| Port centres above bottom edge | 10 mm |
| Port centres from left edge | 24.974 and 60.026 mm |
| Fixing centres at each port | 24.99 mm |
| Four fixing holes | 3.4 mm diameter, for M3 clearance |
| Inside top rib | 72 mm long × 2 mm high × 4 mm inward projection |
| Overall depth at rib | 6 mm |

The rib leaves 1.5 mm clearance at each side of a centred 75 mm opening. The port pattern is based on CN975/CN976 on the Acill A4000 Rev B replica PCB and Amphenol L717SDE09PA4CH3R connectors. Verify the 20 mm height, port alignment and available rib space against the intended installation.

## Printing

Print in **black PETG**, with the broad flat outside face on the build plate and the rib facing upwards. The supplied STL is already in this orientation and needs no supports.

Suggested starting settings are a 0.4 mm nozzle, 0.2 mm layers, four walls and solid infill. Use the filament manufacturer's temperature settings. Import in millimetres at 100% scale and inspect the narrow webs between the port openings and fixing holes in the slicer.

## Installation

1. Switch off and disconnect the computer.
2. Offer the plate up to both ports and centre it over the case opening. Check that the face sits flat and the rib clears the case and connector bodies.
3. Check that both plugs insert fully with the 2 mm plate in place.
4. Secure through the four clearance holes using suitable M3 screws or jackposts into the specified connectors' M3 inserts. Select the length for the actual assembly, checking thread engagement and avoiding bottoming out. Tighten gently by hand.

The plate mounts through the connector fixings. Check that the case supports it adequately during plug insertion and removal. A plastic plate does not provide the electrical shielding or chassis bonding of the original metal part.

## Validation

The supplied STL is a single closed mesh, and the STEP model is a valid single solid. Digital checks against the Amphenol connector STEP model found no positive-volume interference. The nominal gap between the top rib and connector flange is 1.725 mm.

Physical fit and loading have not been recorded. Check the actual case, connector variant and cable plugs before relying on the plate for support.

## Editing and rebuilding

Use the OpenSCAD model for parametric edits or import the STEP into a CAD application. Keep the port and fixing pitches unchanged when resizing the outer face for the same motherboard and connectors.

The CadQuery source reproduces the supplied geometry using CadQuery 2.7 or later:

```bash
python source/build_plate.py
```

To repeat the connector-interference check, pass the original manufacturer STEP file:

```bash
python source/build_plate.py --connector-step /path/to/connector.stp
```

`source/make_drawing.py` generates the dimension drawing using Matplotlib and CadQuery. Its layout and annotations describe the supplied v0.2 dimensions; update them after changing the design. `source/render_preview.py` renders `mesh.json` using Blender after running the CadQuery builder.

## Design references

- [Acill A4000 Rev B PCB layout](https://github.com/Acill/A4000RevB/blob/master/Kicad/A4k-Replica-Acill.kicad_pcb)
- [Amphenol L717SDE09PA4CH3R](https://www.amphenol-cs.com/product/l717sde09pa4ch3r.html)
- [Amphenol mechanical drawing](https://cdn.amphenol-cs.com/media/wysiwyg/files/drawing/l717sdxxxpa4ch3r.pdf)
- [Amphenol STEP model](https://cdn.amphenol-cs.com/media/wysiwyg/files/3d/sl717sde09pa4ch3r_l777sde09pa4ch3r_l717sde09pa4ch3rc309.zip)

Manufacturer reference files are not included in this folder. The selected 3R connector has M3 rear inserts; verify the threads on alternative connectors before fitting hardware.
