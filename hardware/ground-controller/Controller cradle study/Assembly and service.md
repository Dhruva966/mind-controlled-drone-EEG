# Upright Pi rear controller cradle, Fusion v2

**Mechanical study for a ground controller.** The native Fusion document **Ground station - Xbox One controller and Raspberry Pi 4B rear cradle R1** is saved in the Autodesk Drone folder. The flight assembly remains separately saved at v13. The white model is an Xbox One S exterior reference, the blue part is the new removable cradle, and the green board is a Raspberry Pi 4 Model B. The Pi receives the controller input over a cable. The video or radio receiver, transmitter module, batteries, straps and cable harnesses are outside this mechanical layout.

## What the mount does

Two curved shoes rest against the controller’s back with space for compliant pads. Two slots in the outer ears take removable straps. The straps loop around the left and right grip roots; they can be pre-threaded with the cradle off the controller. The blue rails support the Pi at all four board holes. Use four through fasteners with nuts on the controller side. Install the board hardware with the bracket off the controller. The controller needs no new holes or glue. The straps, buckle positions, pads and screws have not been physically selected or tested.

| Interface | Modeled size or check |
| --- | --- |
| Controller appearance reference | 6.02 in / 152.9 mm wide. The model is 4.26 in / 108.2 mm tall, about 0.25 in / 6.3 mm taller than the external general reference. The owner's exact controller revision is unknown. |
| Raspberry Pi 4 Model B | Source board 3.35 × 2.20 in / 85 × 56 mm on a 2.28 × 1.93 in / 58 × 49 mm mounting pattern. Thirty-eight imported solids include connector bodies, the underside card/socket and the source unit's heatsinks. |
| Pi through-holes | Four 0.110 in / 2.8 mm cradle holes for proposed M2.5 screws. Verify actual hardware, washers, nut depth, room to tighten and nearby component clearance. |
| Possible strap and pads | Each eye is 0.47 × 0.15 in / 12 × 3.8 mm for nominal 0.39 in / 10 mm flexible webbing. Sampled space along the rearward direction ranges 0.067–0.073 in / 1.69–1.86 mm across the curved shoe faces on this exterior. Grip comfort, actual shell fit and sufficient pad compression remain open. |
| Integral cradle | About 4.30 in / 109.2 mm wide, 2.61 in / 66.4 mm high and 12.80 cubic centimetres of solid volume. The open centre preserves space under the board and access to the card. |

## Card access and ports

The board stands vertically. Its long axis points up, with the Ethernet and USB (Universal Serial Bus) Type-A sockets at the top. Its microSD (micro Secure Digital) socket sits on the *underside* of the board, and its mouth points down. The card can move straight toward the gap between the grip tips. USB-C power and the two small display connectors face the side. A board plane set 0.63 in / 16 mm behind the rearmost point of this shell separates the electronics and side connectors from the controller.

The installed card mouth is **1.00 in / 25.5 mm** above the lowest modeled grip tip in this upright posture. An explicit 0.55 × 0.12 × 0.89 in / 14 × 3 × 22.5 mm withdrawal corridor (width × thickness × length) cleared the cradle by **0.56 in / 14.30 mm**. The corridor reaches 0.12 in / 3 mm above the grip-tip plane and remains at least 0.53 in / 13.5 mm behind the shell. A second 0.79 in / 20 mm wide fingertip approach cleared the cradle by **0.45 in / 11.54 mm**. Actual finger access and actual card release, especially with straps and cables installed, need a bench check. A tilted controller resting on a desk has a different clearance.

The upper USB/Ethernet group has at least **0.88 in / 22.37 mm** clearance to the blue plastic across a 1.18 in / 30 mm straight plug approach. This is an empty-space test. Angled plugs, the real USB-C power plug, cable boots, bend radius and strain relief need checking with the user's cables. The controller's own USB port, battery cover, trigger sweep and a hand wrapped around each grip must be tested with both straps fitted. The Pi cradle comes off for ordinary controller service.

## Before printing

Confirm the controller's model number under its battery cover, try a paper or card mockup against its rear, and measure the two pad locations on the actual controller. The width-scaled exterior is an appearance asset. Its faceting and height difference matter for pressure on the grips. The Raspberry Pi study uses a measured community assembly with heatsinks that may differ from the owned unit. A real board, real cable plugs and one actual microSD extraction are required before releasing a print. No job has been sliced for the printer.

The frame part is **Rear cradle R1 - fit study.stl**, generated from **build_cradle.py**. The Autodesk archive captures the assembly. The source component licenses and attribution are in the [controller reference notes](<../../../Ground station/Xbox One S reference/Attribution and scale.md>) and [Pi provenance](<References/Pi model provenance.md>); preserve both with any redistribution, including renderings. The components retain their respective license terms.
