# Direct-bed, wide-brim printing · X240 revision 2

**Archived grouped comparison. Hold all four grouped jobs.** The stricter first-layer check found disconnected support roots or brim strands. The current printing plan specifies one frame part per job. See the [individual job status](../Individual%20print%20jobs/README.md).

**Pilot print files for digital review and physical trials.** The four numbered jobs target the Bambu Lab P1S. Each contains three different frame pieces. All twelve finished pieces have their original plastic directly on the bed. Each has actual outer-brim extrusions on layer one. The slicer was set to 20 mm outer brim, zero brim gap and zero raft layers. It adds removable support only below geometry that needs it. Actual adhesion, support release and resistance to flight loads need physical testing.

**Bambu Lab P1S · 0.4 mm nozzle · Generic PLA (polylactic acid) · textured PEI (polyetherimide) plate.** Total estimate **42 h 16 min 38 s and 300.17 g**. The profile uses four walls, 25% sparse infill, 0.20 mm nominal model layers, 220 °C model nozzle temperature and 55 °C bed temperature. The plate runs its normal startup flush and parking sequence. Native settings cap all model deposition at 20 mm/s to protect the first strands over support. This increases print time. The brim is programmed at 15 mm/s; support itself can run faster.

## [Plate 1](Plate%201.gcode.3mf)

12h 8m 31s · 82.80 g. Nearest gap between separate deposited first-layer footprints is approximately 9.6 mm. [First-layer paths](Plate%201%20first%20layer.png)

| Part / sections | Original model footprint at 0.10 mm, mm² | Minimum exterior brim coverage, mm | Nearest bed edge, mm | Earliest supported model Z / max over-support feed, mm / mm/s | Screened bridge gap, mm |
| --- | ---: | ---: | ---: | --- | ---: |
| [Back_Left_Arm](Layer%20audit/Back_Left_Arm.png) | 1859.8 | 19.2 | 9.4 | 0.6 / 20.0 | 3.0 |
| [Back_Right_Arm](Layer%20audit/Back_Right_Arm.png) | 1859.9 | 19.1 | 9.4 | 0.6 / 20.0 | 3.3 |
| [ESC_Wire_Protector_reversed](Layer%20audit/ESC_Wire_Protector_reversed.png) | 82.8 | 19.2 | 15.8 | 17.6 / 17.0 | 0.0 |

## [Plate 2](Plate%202.gcode.3mf)

9h 41m 49s · 67.47 g. Nearest gap between separate deposited first-layer footprints is approximately 7.6 mm. [First-layer paths](Plate%202%20first%20layer.png)

| Part / sections | Original model footprint at 0.10 mm, mm² | Minimum exterior brim coverage, mm | Nearest bed edge, mm | Earliest supported model Z / max over-support feed, mm / mm/s | Screened bridge gap, mm |
| --- | ---: | ---: | ---: | --- | ---: |
| [Front_Left_Arm](Layer%20audit/Front_Left_Arm.png) | 2421.3 | 19.2 | 8.8 | 0.6 / 20.0 | 3.3 |
| [Battery_saddle](Layer%20audit/Battery_saddle.png) | 542.6 | 19.1 | 24.2 | 1.8 / 20.0 | 2.6 |
| [Camera_protector_5_degree_noches](Layer%20audit/Camera_protector_5_degree_noches.png) | 764.5 | 19.1 | 21.6 | 0.6 / 20.0 | 3.0 |

## [Plate 3](Plate%203.gcode.3mf)

14h 35m 8s · 109.93 g. Nearest gap between separate deposited first-layer footprints is approximately 8.6 mm. [First-layer paths](Plate%203%20first%20layer.png)

| Part / sections | Original model footprint at 0.10 mm, mm² | Minimum exterior brim coverage, mm | Nearest bed edge, mm | Earliest supported model Z / max over-support feed, mm / mm/s | Screened bridge gap, mm |
| --- | ---: | ---: | ---: | --- | ---: |
| [Front_Right_Arm](Layer%20audit/Front_Right_Arm.png) | 2421.2 | 19.1 | 9.8 | 0.6 / 20.0 | 3.0 |
| [Canopy](Layer%20audit/Canopy.png) | 1061.4 | 19.1 | 10.6 | 0.6 / 20.0 | 3.0 |
| [bottom](Layer%20audit/bottom.png) | 565.7 | 19.3 | 29.4 | 4.8 / 20.0 | 3.0 |

## [Plate 4](Plate%204.gcode.3mf)

5h 51m 10s · 39.97 g. Nearest gap between separate deposited first-layer footprints is approximately 7.9 mm. [First-layer paths](Plate%204%20first%20layer.png)

| Part / sections | Original model footprint at 0.10 mm, mm² | Minimum exterior brim coverage, mm | Nearest bed edge, mm | Earliest supported model Z / max over-support feed, mm / mm/s | Screened bridge gap, mm |
| --- | ---: | ---: | ---: | --- | ---: |
| [Drone_Body](Layer%20audit/Drone_Body.png) | 1043.9 | 19.2 | 8.6 | 1.2 / 20.0 | 3.0 |
| [antenna_adaptor](Layer%20audit/antenna_adaptor.png) | 267.5 | 19.3 | 10.2 | 9.0 / 20.0 | 2.7 |
| [ESC_or_Wire_Protector](Layer%20audit/ESC_or_Wire_Protector.png) | 82.9 | 19.2 | 13.6 | 17.6 / 19.0 | 0.0 |

## Geometry and adhesion checks

The body and bottom rest on their broad side faces. Both wire covers rest on a diagonal flat face. The arms keep their long beam in the bed plane. The canopy, camera guard and antenna adapter use side orientations. The battery saddle sits on its broad base. The footprint column measures a horizontal section of each original part mesh 0.10 mm above its lowest point; disposable anchors are excluded.

Some support feet initially lacked peripheral bed adhesion even with the slicer’s outer brim enabled. For those pieces, narrow single-layer outlines next to the support feet give Bambu Studio an edge from which to generate its own brim. These thin outlines are part of print preparation, separate from the installed assembly. Trim them with the brim after cooling. They are 0.20 mm high and follow support boundaries. Where they touch the original arm edge, the largest calculated material overlap is 0.063 mm³. No additional layer is placed between the finished part and the plate. The source and auxiliary triangle counts are recorded in the [embedded mesh inventory](Embedded%20mesh%20inventory.csv).

The first-layer images use blue for actual brim extrusion, orange for local support and charcoal for model or anchor. A 0.20 mm raster of the deposited paths was checked around all exterior model/support-foot boundaries. Every part covered the complete 15 mm exterior test band allowing bead-scale spaces. Measured external width was at least 19.1 mm. Support enclosed within a part’s perimeter shares that surrounding bed footprint. The separate plate images include physical supports that first contact the model higher up. The table reports the first detected height and maximum feed for model material spatially above local supports. A small raster support footprint is an estimate. Physical adhesion depends on plate condition and the loaded filament.

## Whole-file review

The archive, embedded G-code checksum, configured printer and temperatures, every tagged model/support deposition height and feed, model-position matching, bed edges, front-left cutter exclusion, representative roof and full-height views were checked. Circular extrusion moves were subdivided to 0.01 mm arc tolerance. Each per-part view projects every depositing layer along two side axes and shows the layer with most roof toolpath. The bridge estimate samples a 0.33 mm grid against substrate up to 0.45 mm below the strand. It cannot predict sag or validate strength. The largest indicated span is about 3.3 mm. Physical checks still include the motor seats, regulator/receiver mounting access, canopy travel and supports inside the guard and shell.

A preliminary plate 4 generated Bambu floating-shell clipping warnings. The final plate disables only its special floating-vertical-shell detector, and the slicer completed without that warning. All 228 body, 104 antenna and 210 cover depositing planes retained exterior/overhang wall coverage within a 0.5 mm raster comparison to the first slice. Their heights, extrusion bounds and sampled maximum bridge gaps also matched. Internal infill routing may differ.

[Printer file, G-code and source SHA-256 manifest](SHA256%20manifest.csv)
