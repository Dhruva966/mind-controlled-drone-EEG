# Raspberry Pi 4 Model B mechanical reference

The enclosed [STEP assembly reference](Raspberry%20Pi%204B%20-%20community%20mechanical%20reference.step) is adapted from the measured Raspberry Pi 4 Model B reconstruction by KillmeNull. STEP (Standard for the Exchange of Product Model Data) stores the three-dimensional geometry in millimetres. We extracted the Pi component from the author's expansion-board assembly and rotated it about its X axis by +90° to place the board flat. This adaptation of the Pi reference is available under the same Creative Commons Attribution–NonCommercial–ShareAlike 4.0 International license. [Source at reviewed revision](https://github.com/KillmeNull/raspberry-pi-4-lte-3d/tree/61c07c6305bde147b7ceec880b5ef8f1642cb4d9) · [Author’s measurement methods](https://github.com/KillmeNull/raspberry-pi-4-lte-3d/blob/61c07c6305bde147b7ceec880b5ef8f1642cb4d9/docs/MEASUREMENTS.md) · [License](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## Placement in the reference file

The board underside is at Z = 0. From above, the origin is the board’s lower-left corner, the USB (Universal Serial Bus) stacks are on the right, and the 40-pin header is along the top. The official drawing confirms the 85 × 56 mm outline, 58 × 49 mm mounting pattern, and connector centers listed below. Raspberry Pi's mechanical downloads list a drawing for Model B. Some connector shells and the underside memory-card holder in this three-dimensional reconstruction use scaled or typical dimensions. [Raspberry Pi mechanical drawing](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf) · [Official mechanical file directory](https://pip.raspberrypi.com/categories/559-mechanical)

| Feature | Position in millimetres | Evidence |
| --- | --- | --- |
| Board fastening | Four 2.70 mm holes. X = 3.5 or 61.5, Y = 3.5 or 52.5. | Cylindrical faces measured after reopening the exported STEP. Centers and hole diameter agree with official drawing. |
| Right-hand ports | USB 2.0 / 3.0 stacks at Y = 9 / 27. Ethernet at Y = 45.75. Shells reach X = 88. | Centerlines from official drawing. Overhang from the author's caliper measurements. |
| Lower ports | USB-C power at X = 11.2, micro-HDMI (High-Definition Multimedia Interface) at X = 26 and 39.5. Cables approach from negative Y. | Centerlines from chained dimensions on official drawing. |
| microSD (micro Secure Digital) slot and seated card | X = −2.5 to 13, Y = 22 to 34, Z = −1.5 to 0. Card withdraws toward negative X. | Bounds measured on the exported solid. Source lists seated card position and overhang as measured, with typical thickness. |
| Complete reference | X = −2.5 to 88, Y = −2.4 to 56, Z = −1.5 to 17.5. | Reimported solid geometry checked with Open CASCADE. All 38 solids import together as a valid shape. |

The source board includes heatsinks from the author's unit. Socket shells and the single combined slot/card solid represent occupied space. Verify the real card release, fingertip access, plug overmoulds, cable bends, component heights and clearance below the board on the owned Pi before finalizing the cradle.
