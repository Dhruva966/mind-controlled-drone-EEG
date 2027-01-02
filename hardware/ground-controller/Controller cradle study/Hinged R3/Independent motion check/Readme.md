# Can the controller come out with the hinge attached?

**Yes, on the reviewed geometry.** Release both left latch screws, keep the right hinge pins and cotters installed, and open the door 120°. The controller comes out toward the player’s left and forward with a small tilt to clear the lower right hinge. The Pi and rear support stay put. Reinsertion follows the same path in reverse. The smallest sampled gap during withdrawal was **0.018 in / 0.466 mm**, at the starting pose between the controller and rear cradle. This makes fit on the actual controller and print especially important.

![Four stages of removal on the actual reviewed meshes](Removal%20and%20reinsertion.png)

## Reproducible path

All distances are measured from the fully seated position. Left and right refer to the person holding the controls. Forward here means **toward the player**. The positions are measurements for replaying the model, not instructions to measure fractions of a millimeter by hand.

| Stage | Left | Forward | Up | Raise right grip relative to left | Tip the top toward the player |
|---|---:|---:|---:|---:|---:|
| Controller seated, door open | 0 in / 0 mm | 0 in / 0 mm | 0 in / 0 mm | 0° | 0° |
| Start the tilt around the lower hinge | 0.197 in / 5 mm | 0.354 in / 9 mm | −0.236 in / −6 mm | 8° | 11° |
| Lift and move diagonally past the hinge | 0.748 in / 19 mm | 0.984 in / 25 mm | 0.394 in / 10 mm | 6° | 1° |
| Pull completely away and return upright | 3.937 in / 100 mm | 3.15 in / 80 mm | 0.118 in / 3 mm | 0° | 0° |

The final position places the controller center approximately 5.039 in / 128 mm from its original position, leaving **2.506 in / 63.65 mm** between the nearest controller and fixture surfaces. The illustrated distance provides a clear endpoint. A separating-plane check already places the entire controller on the far side of the assembly at approximately 3.898 in / 99 mm of displacement along the tested trajectory.

The hinge rotates about the vertical line at X = 1.772 in / 45 mm, Y = −1.26 in / −32 mm. During extraction the door stays at +120°. The assumed controller rotation center in installed coordinates is (0, −1.142, 2.165) in / (0, −29, 55) mm. Pitch about the world X axis is applied first, then roll about the world Y axis. Translation and both angles vary linearly between the four poses. [Exact millimeter transforms, Fusion centimeter transforms and reviewed file fingerprints](Trajectory%20and%20reviewed%20geometry.json)

## What the numerical check covers

| Check | Result |
|---|---|
| Opening the door while the controller stays seated | 1,501 poses from 0° through 120°. Minimum sampled surface separation was **0.007 in / 0.188 mm** from a clevis pin to a rotating hinge bore. The moving door stayed at least 0.012 in / 0.299 mm from the complete controller at sampled angles. |
| Controller withdrawal and reverse insertion | 1,508 poses on the three path segments. Minimum sampled gaps by segment were **0.018 in / 0.466 mm, 0.049 in / 1.245 mm and 0.125 in / 3.176 mm**. Complete controller housing, both sticks and triggers, bumpers, directional pad and controls were included in their neutral poses. Obstacles were the open door, stationary rear support, Pi, both clevis pins, both installed split cotters and both captive left nuts. Both released latch screws were completely removed from the moving joint. |
| Clearance between sampled positions | Checking the maximum possible motion of every surface point between samples gives conservative lower bounds of **0.005 in / 0.134 mm throughout opening** and **0.016 in / 0.408 mm throughout extraction**. These values cover the interpolated paths between the poses. The electrical cable and the user's hands are outside this calculation. |
| Left screw service | With the opposite-side nuts held by their pockets, a straight 0.5 in / 12.7 mm diameter tool, 1.181 in / 30 mm beyond the head, cleared the modeled Pi by **0.098 in / 2.49 mm upper** and **0.202 in / 5.13 mm lower**. A nominal 0.344 in / 8.731 mm across-flats nut could be preloaded into each detached rear pocket along a 0.827 in / 21 mm straight approach. Check the actual screw head, nut dimensions and cotter tails. |
| Controller connector and system button | A 0.63 in / 16 mm wide top-center USB (Universal Serial Bus) window clears the front and rear plastic by **0.281 in / 7.14 mm and 0.346 in / 8.79 mm**. A 0.709 in / 18 mm diameter straight probe can reach the system button with **0.031 in / 0.78 mm** spare. An approximately 0.787 in / 20 mm probe grazes the fork. |
| Pi card and plugs | A 0.551 in / 14 mm wide, 0.118 in / 3 mm thick, 0.886 in / 22.5 mm long microSD (micro Secure Digital) withdrawal corridor clears the front and rear by **0.285 in / 7.23 mm and 0.209 in / 5.31 mm**. The sample left display-plug path clears the rear by 0.102 in / 2.60 mm. The nearest clamp surface to the sample upward Pi plug corridor is 0.154 in / 3.91 mm away. |

Gap means the shortest distance between the nominal triangle surfaces. For opening, each door point's motion per 0.08° step is bounded using the largest distance to the hinge axis. For withdrawal, each interval bounds translation plus rotation times the farthest controller point from the specified rotation center. The sum of endpoint gaps minus that movement, divided by two, gives a conservative clearance across the interval. The check uses rigid parts, undistorted and unloaded. [All opening poses](Hinge%20sweep.csv) · [All withdrawal poses](Removal%20path.csv)

The Xbox One S exterior is a width-scaled appearance model. The Pi reference conservatively includes the archived heatsink bodies. Actual controller revision, pad pressure, print tolerances, pin/bore fit, cotter bends and hand access need a tabletop trial. Disconnect the controller cable for the modeled removal. Test slowly with power off and the real controller before relying on a stop or the printed hinge under load.

## Credits

Controller artwork is by BatonyRobson, licensed under Creative Commons Attribution 4.0. The rendering uses the untextured static pose, scaled and moved for this study. The Pi reconstruction is derived from KillmeNull’s Raspberry Pi 4 Model B reference. [Controller source, license and adjustments](<../../../../../Ground station/Xbox One S reference/Attribution and scale.md>) · [Pi source and license](<../../References/Pi model provenance.md>)
