# Removable propeller guards — independent digital fit review

The reviewed geometry clears the nominal frame, four spinning propeller envelopes and the modeled electronics in the installed position. This is a prototype. An early design revision had **2.716 mm³ of real interference** between two supports and each arm at its motor mount. On the revised exported meshes, the supports clear those surfaces. The original airframe has no holes or cuts added for these guards.

## What was checked

All eight installed meshes in `Installed STL` were checked against one another and the twelve STL (stereolithography) files in `Chassis/Aidenrowe X240 - wide bay 4.35 mm revision 2/Individual print jobs/Frame STL`. The comparison also used the installed portfolio antenna route, conservative boxes enclosing the regulator, electronic speed controller, receiver, and USB (Universal Serial Bus) connector, the nominal battery body, and the optional front-right antenna pilot and ties. The external flexible wire runs were unavailable. The full set of 276 pair results is in [Independent clearances.csv](Independent%20clearances.csv). A box-based lower bound understates the actual separation. A search capped at 10 mm certifies at least that distance.

| Check | Result |
| --- | --- |
| All eight meshes | Each is a single closed solid. Four upper guard bodies and four removable lower jaws. |
| Upper and lower jaw against printed arm file | 0.177 mm smallest surface gap on each of the four arms, measured before tightening. |
| Upper to lower jaw | 0.800 mm separation before tightening. The gap lets the screws draw the two pieces together. Grip depends on the actual printed profile, stiffness and screw pressure. |
| Full propeller sweep | 5.098 mm closest surface gap for every upper. A cylinder enclosing all blade angles used a 63.5 mm radius and height range 18.1–27.1 mm above the motor mounting surface. Expanding radially and vertically by 2 mm leaves 3.098 mm. The 2 mm is a sensitivity check, not a flex or impact prediction. |
| Motor envelope | 3.071 mm minimum to a 29 mm diameter, 33.1 mm tall motor envelope, excluding flexible leads. |
| Other guards, electronic boxes, pilot/antenna ties, remaining central frame parts | Zero intersection with any guard in the installed state. |
| Physical fasteners and tools represented by cylinders | 88 additional placement checks. At each of the eight clamp holes a nominal 4.17 mm diameter shaft through both ears and a straight 12.7 mm tool diameter at the top and bottom cleared both jaws and the arm. The 16 motor screw locations also permitted a straight 6 mm diameter approach from below past the new guards. Remove propellers for assembly. Tool and head diameters, bolt length, lead bend, washers, nut engagement and seating still need the actual hardware. |

## Printing and use

One upper guard in its installed horizontal plane (also flipped over) occupies **145.73 × 145.73 mm**. One lower jaw occupies **39.40 × 39.40 mm**. A 20 mm outer brim on all sides gives an estimated 185.73 × 185.73 mm and 79.40 × 79.40 mm respectively, within the nominal 256 × 256 mm build plate. Toolpath, purge exclusion, support footprints, possible curling and a connected brim still require inspection after slicing. These are size checks only.

The clamp has an open-ended 9 mm wide by 4.5 mm high nominal wire channel across the top of the arm. Measure the insulated wires together along the actual arm. With power disconnected, set the upper and lower jaws around a previously printed arm and check wire slack, arm profile, screw access and whether the clamp twists, slides or dents the arm under hand pressure. Fit one guard first. With motor power disconnected, turn the correctly mounted propeller by hand and gently deflect the guard toward it at each end and at the center of the arc. Any touch or looseness needs correction. The 280-degree guard leaves an open inward arc and open top and bottom. Flight loads, vibration, impact strength, clamp creep and blade flex have not been tested.

The nominal solid volume is 17.973 cm³ per upper guard and 2.697 cm³ per lower jaw. Four sets total 82.68 cm³. At an assumed polylactic acid density of 1.24 g/cm³, the completely solid plastic equivalent is about 102.5 g. Actual printed mass depends on toolpaths and excludes screws and locknuts. Weigh one installed prototype before committing to four.
