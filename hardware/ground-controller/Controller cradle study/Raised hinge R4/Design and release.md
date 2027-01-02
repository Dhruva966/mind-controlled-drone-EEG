# Raised rear supports and shoulder hinge, R4

Fusion version 8 leaves both lower grips clear of the previous pad positions and removes the lower-right hinge and both diagonals leading to it. The blue door stays attached by a single removable pin above the player's right shoulder button. Viewed from behind the controller, that hinge appears on the left. Version 7 preserves the earlier arrangement.

[Before, version 7](<01 - Previous v7 rear grip area.png>) · [After, same camera position](<02 - Raised shoes and hinge from the same rear view.png>) · [Rear shoes exposed with the Pi temporarily hidden](<03 - Rear shoes visible with Pi hidden.png>)

## What moved

The two curved pads, called shoes, support the rear shell. Left and right below are from the player's perspective. The height of a shoe's outside face is measured from the local shell along the front-to-back axis at the center of that shoe. This distinguishes the protrusion your fingers might feel from the smaller space underneath for compliant padding.

| Feature | Earlier version 7 | Raised version 8 |
| --- | --- | --- |
| Each shoe center relative to the vertical centerline and grip-tip height | 1.61 in (41 mm) to each side, 1.85 in (47 mm) high | 1.30 in (33 mm) to each side, 2.80 in (71 mm) high. Each moved 0.31 in (8 mm) inward and 0.94 in (24 mm) up. |
| Nominal curved shoe footprint | 0.724 × 0.409 in (18.4 × 10.4 mm), cropped near the left connector | 0.551 × 0.315 in (14 × 8 mm), 0.102 in (2.6 mm) deep along the front-to-back axis |
| Outside face above local shell, measured at each shoe center | Left 0.160 in (4.068 mm), right 0.507 in (12.878 mm) | Left and right 0.173 in (4.400 mm). Right fell by 0.334 in (8.478 mm), left rose by 0.013 in (0.332 mm). |
| Inside gap to shell at each shoe center | Left 0.071 in (1.800 mm), right 0.039 in (0.985 mm) | Left and right 0.071 in (1.800 mm). Across the raised shoe regions, the smallest direct distances to the shell are 0.050 in (1.270 mm) left and 0.046 in (1.168 mm) right. |
| Spacing between the two hinge bearing centers | 4.199 in (106.65 mm), two short pins spanning the grip height | 0.677 in (17.20 mm), two sets of knuckles on one shared pin above the right grip |
| Highest hinge hardware above the grip-tip plane | 4.759 in (120.87 mm) | 5.481 in (139.23 mm), 0.723 in (18.36 mm) taller. The assembly reaches 1.223 in (31.06 mm) above the bare controller's highest point. |
| Volume of the two printed pieces | 1.189 in³ (19.48 cm³) | 0.977 in³ (16.01 cm³), about 18% less solid-model volume. Sliced filament usage and physical mass depend on print setup. |

The shorter hinge span gives the hand more room at the cost of leverage. If the open door is loaded sideways with the same bending moment perpendicular to its pin, a simple two-bearing estimate gives 106.65 / 17.2 = **6.2 times the bearing reaction**. The actual force distribution also depends on part stiffness and whether the two opposite latch screws are engaged. No force, wear or breakage test has been performed. The smaller contact areas may also raise pressure on the shell for the same clamp force.

## Assembly and movement

The printed front door and rear carrier are individual watertight parts. The two left latch screws still use #8-32 threads and 0.171 in (4.35 mm) nominal holes. On the opposite side a 0.118 × 1.181 in (3 × 30 mm) headed pin drops through the aligned printed knuckles from above. A split cotter passes through the pin below the lowest knuckle. The modeled stack is 1.020 in (25.90 mm). With 0.005 in (0.13 mm) under the head, the closest edge of the pin's cross-hole clears the lowest printed cheek by 0.052 in (1.32 mm). The modeled bent cotter is a simplified hardware reference. Its installed position clears the neutral right bumper by 0.169 in (4.30 mm) and trigger by 0.303 in (7.69 mm). Pliers and the user's finger pads need a real-world check. [Boneham clevis-pin drawing](https://www.bonehamusa.com/wp-content/uploads/2017/10/Clevis-Pins-Metric-ISO-DIN.pdf) · [Accu 1 × 10 mm split cotter](https://accu-components.com/us/split-pins/63785-HSPP-1-10-A4)

For removal, disconnect the controller cable, take out both left screws, hold the door open 120°, and slide the controller toward you and about 35° to your left. It can stay upright. In the reviewed motion the controller moved 2.76 in (70 mm) left and 3.94 in (100 mm) forward, ending 1.86 in (47.26 mm) from the nearest remaining part. Returning along the same path re-seats it. The minimum sampled withdrawal gap was 0.036 in (0.915 mm). A bound covering intermediate positions was just over 0.035 in (0.902 mm). The hinge stays pinned and the Pi stays attached throughout. [Partial withdrawal](<04 - Upright controller partly withdrawn with door attached.png>) · [Complete withdrawal](<05 - Controller completely removed and Pi attached.png>) · [Reviewed geometry and trajectory](<Independent review/Reviewed files and trajectory.json>)

The two moving hinge leaves have 0.016 in (0.40 mm) of modeled clearance to their fixed plastic cheeks. Both leaf feeds were flattened near the hinge to obtain that clearance through the 120° sweep. The remaining minimum moving metal clearance, to the pin, is 0.0074 in (0.188 mm). The left latch has a 0.012 in (0.30 mm) gap when closed. These are nominal model measurements. Check whether the actual pin rotates or slides freely with the cotter installed, whether both triggers and bumpers can travel fully with fingers in position, and whether the bare door sags when open. Verify pad contact and shell pressure using the actual Xbox revision before tightening the screws.

[Native Fusion archive](<Controller mount R4 - public Fusion v8.f3d>) · [Front door](<Player-right hinged front door R4.stl>) · [Rear carrier](<Rear support with raised shoes R4.stl>) · [Editable geometry generator](build_raised_hinge.py) · [Measurements during opening](<Independent review/Door rotation.csv>) · [Measurements during withdrawal](<Independent review/Controller withdrawal.csv>)

The public archive replaces the local account name in Fusion's joint-icon path. It reopened with all 51 component occurrences and the same mesh and solid geometry and hinge limits as the original export. The original remains available locally.

Controller geometry and views derive from BatonyRobson’s Xbox One S reference (Creative Commons Attribution 4.0). The Pi model derives from KillmeNull’s Raspberry Pi 4 Model B reference (Creative Commons Attribution–NonCommercial–ShareAlike 4.0). See the project records for source files, model changes and license terms. [Controller attribution](<../../../../Ground station/Xbox One S reference/Attribution and scale.md>) · [Pi provenance](<../References/Pi model provenance.md>)
