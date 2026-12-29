# Amiga 2000 EATX Drive Caddy – Fractal Design Focus G

Two-part printable replacement for the original metal 5.25-inch drive cage in a **Fractal Design Focus G** case fitted with an **Amiga 2000 EATX** motherboard. The carrier suspends from the chassis frame, leaving clearance beneath and alongside the drives for the motherboard.

![Installed CAD assembly, front and rear views](Preview.png)

Designed for one slimline optical drive and two standard 3.5-inch floppy drives, or a floppy drive and a mechanically compatible Gotek replacement. The stack is centred horizontally, with all drive bezels aligned to a common front plane.

## Draft print in the Focus G

![Draft 3D-printed carrier in the Focus G front panel with a slim DVD drive at the top, a floppy drive in the middle and a Gotek fascia below](a2000-eatx-drive-carrier-draft.png)

The draft print shows how the three bezels sit within the original mesh surround. The [A2000 EATX build diary](https://hoodpaul.github.io/amiga-builds/builds/a2000-eatx.html#case-and-drive-fit) covers the case fit. See [Key dimensions and revisions](#key-dimensions-and-revisions) for the optical drive rail and lower mounting hole positions in the released carrier.

## Files

| Part | Printable STL | Editable STEP |
| --- | --- | --- |
| Outer chassis mounting frame, V0.10 | [STL](A2000_FocusG_V0.10_Outer_Frame.stl) | [STEP](A2000_FocusG_V0.10_Outer_Frame.step) |
| Inner drive carrier, V0.9d | [STL](A2000_FocusG_V0.9d_Inner_Carrier.stl) | [STEP](A2000_FocusG_V0.9d_Inner_Carrier.step) |

[Complete assembly STEP](A2000_FocusG_Assembly.step) shows both printed components in their installed positions. STL files are already oriented front-face down for printing; STEP files use installed orientation. Dimensions are in millimetres.

## Drive compatibility

| Position | Reference drive |
| --- | --- |
| Top | LG / HL-DT-ST GT80N slimline 12.7 mm SATA CD/DVD drive |
| Middle | Samsung SFD-321B 3.5-inch floppy drive |
| Bottom | Second Samsung SFD-321B, or Gotek with compatible 3.5-inch mounting positions |

Reference optical drive measured bezel: 129 × 13.7 mm, body: 128 × 12.9 mm; overall depth: 129 mm. Floppy drive measured bezel: 101.8 × 25.9 mm, body: 101.6 × 26.2 mm; overall depth: 149.4 mm including bezel. Check alternative drive dimensions and mounting hole patterns before printing. The optical drive requires an appropriate interface and power adaptor; electronics, cables and the motherboard supports are not part of this caddy.

## Key dimensions and revisions

- Outer chassis frame: 180 mm maximum width, 114 mm overall height, 125.4 mm printed depth. Asymmetric factory mounting positions are retained (30/105 mm on the left and 30/115 mm on the right, viewed from the front; both 16.5 mm down from the top).
- Inner fascia: 150 × 85 mm, 3 mm thick; front plane projects 28 mm forward of the metal chassis reference.
- V0.10 outer frame: reinforced lower corners and four additional slide-in M3 nut pockets for the front chassis fixings, in addition to the existing upper chassis nut pockets.
- V0.9d inner carrier incorporates the 150 mm fascia, the optical-drive locating rail moved 0.5 mm to the right (viewed from the front), and the four lower FDD mounting holes raised 1 mm. Upper FDD fixings and the remaining geometry are unchanged.

## Printing

Suggested starting settings for a 0.4 mm nozzle:

- ABS or PETG for the finished parts; PLA is suitable for dimensional trial prints.
- 0.20 mm layer height, strength profile, 5 wall loops, 25% gyroid infill and 5 top/bottom layers.
- Use the supplied front-face-down orientation at 100% scale. Check the slicer preview for unsupported ledges and nut-pocket bridges; use local supports where required and keep the pockets clear.
- Use an enclosed printer for ABS, an appropriate filament profile, suitable fume ventilation, and a brim where needed. Check shrinkage and the 150 mm fascia fit before producing further copies.

## Hardware and installation

- Standard M3 hex nuts and suitably sized screws: eight chassis nut locations in the outer frame and four carrier suspension nut locations in the inner frame. Check the physical screw lengths, nut fit and alignment before final assembly.
- Use the original drive manufacturer's appropriate mounting screws (the slim optical drive uses smaller fixings; the floppy drive holes provide M3 clearance).
- Slide the front chassis nuts into their pockets before installing the outer frame. The bottom pockets load upwards from the lower edge and the lower side pockets load inwards from their outside edges.
- Secure the outer frame to the chassis. Fit the carrier from inside the case and secure it from below through the upper rails into the captive suspension nuts. Load the drives from inside the case, using the locating rail for the optical drive, and secure each drive with its side screws.
- Check front-panel tabs, lugs, bezel and tray movement, motherboard/component clearance, and cable connections. Depending on the case, the original drive-bay retaining tabs may need clearance adjustment. Do not force the bezel or the plastic mounting points; tighten gently.

The two released parts were checked as valid single CAD solids, with watertight STL meshes and zero modelled overlap between the frame and carrier. Actual clearance depends on the case, drives and printer. The final hole and rail adjustments follow the physical test fit; check these on the printed assembly.

## Related project

[Amiga 2000 EATX Case](https://github.com/HoodPaul/Amiga-2000-EATX-Case)
