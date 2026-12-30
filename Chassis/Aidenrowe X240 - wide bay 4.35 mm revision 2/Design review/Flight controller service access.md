# Flight-controller connector access, revision 2

The current KiCad board has no component placements or board outline. This analysis gives the board designer a mounting reference and a candidate side for a service connector. The schematic and board file were left untouched.

## Geometry used

All dimensions are millimetres. With the deck at z = 0 and the stack centre at x = y = 0, a 41-wide by 39-long component envelope from z = 13 to 19 has zero intersection with the twelve printed parts. Four existing stack positions are centred at (±15.25, ±15.25). The mounting centres therefore sit 5.25 from the side edges and 4.25 from the ends of the proposed rectangle. The electronic speed controller reaches z = 10.621 below it. The resulting 2.379 gap must accommodate any protruding solder, fastener ends and vibration. The board edge, hole diameter, standoffs and final populated thickness remain open.

## Plug approach

A straight rectangular insertion path 12 wide by 7 high spans z = 13 to 20. It runs outward from a proposed board edge to 65 from centre. These are assumed dimensions for investigating service access. Cable overmoulds, fingers, port housing depth and installed wiring can require more space. The screen used 13 offsets per edge at 2 mm spacing through ±12 and tested each against the twelve installed part meshes. The [104 observations](USB%20service%20access%20screen.csv) cover both the closed frame and the frame with canopy and saddle removed.

No sampled approach clears the closed frame. Removing the canopy and saddle clears all 13 tested left and right approaches, five near the front centreline and none at the rear. On the right centreline, rotating the canopy and antenna adapter about their rear mounting axis with the battery and saddle removed gives the following overlap with the insertion path.

| Canopy angle | Printed material inside path (cubic millimetres) |
|---|---:|
| 0° | 168.000 |
| 5° | 134.454 |
| 10° | 7.869 |
| 15°, 20°, 25°, 30° | 0.000 at each sampled angle |

A right-edge port near y = 0 is a candidate for canopy-open servicing. Right-side placement also leaves the left side available for the proposed speed-controller harness route. Put the actual connector and cable on the populated layout and repeat the check with the hinge, harness, straps and retention hardware installed. Measure the plug grip and straight withdrawal distance. No shell opening was cut on the basis of the assumed plug size.

## Connector now in Fusion version 4

The GCT USB4105 reference is positioned with its opening at x = 20.5 and its mounting plane at z = 16. The KiCad family's shell width, height and stake length agree with the selected GCT USB4105-GF-A drawing. Its installed bounding box spans x = 12.720 to 20.500, y = −4.470 to 4.470 and z = 15.050 to 19.310. The shell is therefore 0.310 above the original populated-board planning limit. That local projection cleared every printed part with the canopy closed and at each 5° opening increment through 30°, with the saddle removed when open. Reserve at least this connector height at the port if adopting this mounting plane.

At 15° opening the assumed plug approach can expand 3.18 mm in each side and vertical direction together before meeting the canopy. At 20° this allowance rises to 7.03 mm. These are margins to the modeled plastic with the plug moving straight outward. The room needed for a particular hand, cable bend and strain relief remains a physical check.
