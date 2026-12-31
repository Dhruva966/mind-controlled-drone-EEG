# Installing the Pololu regulator

The two holes in the Pololu D24V22Fx manufacturer model align with the printed posts for item 2858. A nominal 2 mm screw leaves 0.092 mm radial clearance in the modeled board hole. This is a digital measurement. A trial screw head 3.8 mm across and 2 mm tall clears the nearest modeled component by 0.885 mm on the inboard screw and 0.304 mm on the outboard screw. Compare the actual head, solder and board revision before tightening.

1. With the bottom plate, arms, camera guard and canopy off, insert both nuts from below. The screening used a hexagon 4 mm across the flats and 1.6 mm thick. Retain the loose nuts while fitting the board.
2. Lower the regulator onto its two posts. Place both screws from the top and install the regulator before adding the guard or closing the frame. The model assumes the mounting pads bear on the posts. Check the regulator underside and any added solder clear the base.
3. To reach both screws later with a straight driver, remove the canopy and camera guard. To replace a nut, additional lower-frame disassembly is needed. A hinged canopy at 30 degrees still blocks the inner screw for the tested tool. The outer driver clears the canopy at that angle and still crosses the camera guard.

In Fusion version 9, show “Service check - straight 4 mm driver access to Pololu regulator” to inspect the two tool paths. Each cylinder runs from 4.8 to 65 mm above the frame datum. The assumed tool is 4 mm across. Its handle, fingers, actual tip geometry, wiring and fastening torque are outside this check. The service guides are hidden by default and excluded from all printable parts.

[Gauge intersections with all 12 print meshes](Regulator%20tool%20access.csv). An intersection means the indicated part occupies the modeled path. A clear result for a seated nut or shaft does not imply a clear insertion path.

## Receiver strap on the opposite end of the frame

The receiver perch has a transverse tunnel. A trial flexible band 2.5 mm wide and 0.7 mm thick passes through it, under the perch and back over the receiver. The modeled route is centered at Y = −29 mm with inside side faces at X = 5 and 17 mm, lower face at Z = 3.15 mm, inside upper face at Z = 10.25 mm and 1.3 mm inside corner radii. Its smallest gaps were 0.369 mm to receiver electronics, 0.550 mm to the main body, 0.900 mm to the closed canopy and 2.025 mm to the routed antenna model.

A trial buckle 4 × 5 × 3 mm on the inboard side at X = 2.7, Y = −29 and bottom Z = 9.2 mm clears the receiver and lid. The outward-facing alternative at X = 18 mm collides with the lid. With battery and saddle off and canopy open 30 degrees, a 4.6 × 5.6 × 20 mm access gauge clears the inboard buckle path.

The loop has clearance before tightening. A narrow tight band could push directly on small electronic packages. Confirm the real wrap, protection over components, cable exit, closure dimensions and ability to remove the band before relying on it. The receiver board and antenna require separate retention.
