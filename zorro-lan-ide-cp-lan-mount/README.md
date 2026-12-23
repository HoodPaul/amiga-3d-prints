# Zorro LAN IDE CP - LAN Mount

An adjustable internal mount for the separate LAN socket PCB of the Amiga Zorro LAN IDE CP card. Designed around a 19 × 19 mm rear opening and 28 mm case-fixing centres, as used in the RetroZen Amiga 4000D replica case. Check dimensions for other cases.

![Front and rear views](Preview.png)

## Files

- [Printable STL, v0.8](Zorro-LAN-IDE-CP-LAN-Mount-v0.8.stl)
- [Editable OpenSCAD model, v0.8](Zorro-LAN-IDE-CP-LAN-Mount-v0.8.scad)
- [Geometry validation](Validation.json)

## Design

The mount combines a 2 mm faceplate, two 2 mm PCB support feet and top-loading captive M3 nut channels. The nut holders extend continuously down to the feet. Each foot and its holder have matching widths; the original outer foot edges and PCB screw positions are retained.

| Feature | Dimension |
| --- | --- |
| NIC opening | 16.20 mm wide × 14.00 mm high |
| Case opening reference | 19 × 19 mm |
| Case fixing centres | 28 mm horizontally |
| Case bolt clearance | 3.4 mm |
| Slot centre travel | 4 mm total, ±2 mm |
| M3 nut channel | 5.7 mm across flats, nominal 2.6 mm deep |
| Nut-channel rear wall | 1 mm |
| Faceplate and feet | 2 mm thick |
| Left foot/holder width | 8.9127 mm |
| Right foot/holder width | 9.3293 mm |
| PCB mounting-hole spacing across bracket | 31.242 mm |

The PCB holes are staggered in depth by 0.508 mm. In assembly coordinates, with the inner case face at Y=0 and socket centreline at X=0, the hole centres are (-15.4127, 10.61262) and (15.8293, 11.12062) mm. PCB underside is Z=-7.51 mm relative to the case-opening centre. The two feet differ slightly in width because of these PCB mounting positions.

The model assumes a 1 mm case wall, 1.6 mm PCB and a 7 mm socket overhang from the PCB edge. These are editable parameters. The opening is a close-fitting bezel around the connector body, not a clearance envelope for its projecting spring tabs.

## Printing

STL units are millimetres. Print at 100% scale in the supplied orientation, with the case-contact face flat on the build plate. Suggested starting settings are PETG, 0.2 mm layers, four walls and 40% infill. The rear walls bridge the nut channels; check bridge quality and avoid support trapped inside them. The STL is a single connected, closed mesh.

## Fitting

1. Check the reduced opening against the fitted socket, including its spring tabs and cable-latch access. Do not force the socket through it or flatten spring tabs.
2. Slide one standard M3 hex nut into each channel from the top. Nyloc nuts are not intended. Keep upright until the case bolts engage.
3. Fit two M3 case bolts with washers loosely, initially at the midpoints of the slots.
4. Secure the PCB through the two feet with suitable M3 bolts, nuts and washers. Check underside bolt-head clearance and clearance around PCB tracks and components.
5. Adjust alignment and tighten gently. The slots provide mechanical adjustment only; actual movement is limited by socket-to-case clearance.

Choose bolt lengths to suit the complete hardware stack. The reduced opening and reinforced supports require a physical fit check before final assembly.

## Revision 0.8

The opening is 16.20 × 14.00 mm, centred horizontally with the lower edge retained. Compared with v0.7, each side moves inward by 0.10 mm and the top moves down by 0.36 mm. Wider feet and continuous nut-holder supports improve the connection to the base. Mounting-hole positions and nominal M3 nut/slot dimensions are retained. A 0.01 mm Boolean overlap at the nut-channel front avoids coincident mesh surfaces.

This revision has been checked digitally but has not yet been physically print-tested. Documentation is generalised for reuse and omits individual build history.
