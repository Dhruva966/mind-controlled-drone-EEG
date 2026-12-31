# Removable guard print jobs — independent toolpath review

The three numbered packages pass the digital toolpath review below for the Bambu Lab P1S, 0.4 mm nozzle, textured plate and polylactic acid (PLA). **Start with one upper and one jaw for a physical trial.** A guard contacts moving-blade surroundings in use. The printed clearances, clamp grip under load, support removal and bridge quality still need physical checks.

| Exact package | Digital finding | Time including startup | Filament including waste | Closest deposited part, support or brim to bed edge |
|---|---|---:|---:|---:|
| 13 - Upper propeller guard x1.gcode.3mf | 171 layers. The hoop and supports have one continuous sacrificial sheet, at least 17.89 mm wide beyond the original exposed footprint. | 4 h 14 min 59 s | 34.29 g | 34.43 mm |
| 14 - Lower clamp jaws x4.gcode.3mf | 52 layers, four identical parts in the same orientation. Each of the eight contact feet joins a wide brim, with separate brims between jaws. | 2 h 31 min 27 s | 15.13 g | 26.30 mm |
| 15 - Lower clamp jaw x1.gcode.3mf | 52 layers. Both contact feet join the brim. Prefer this file for the first fit trial. | 43 min 14 s | 3.85 g | 81.30 mm |

## What changed in the upper file

The first candidate had a broad brim around the hoop, but almost no brim along the exposed edge of the support under the clamp. The initial preview marks the gap in pink. The corrected export has a modeled 0.20 mm thick sacrificial flange, so the slicer labels the flange paths as model material. It forms a single sheet on the first layer. No raft is used. The hoop remains directly on the build plate. Support under the crossbars starts on top of the sheet.

Registering the earlier hoop and support footprint against the corrected deposited paths gave a 17.89 mm minimum connected extension at the outer boundary using a 0.10 mm raster. All of the 15 mm exterior band was covered within a 0.25 mm bead-screen tolerance. Every modeled or support path in layer two was within 0.15 mm of deposited first-layer material. That tolerance accounts for rasterization and line spacing. At this resolution there was one significant sheet and no extra floating ring. Let the plate cool before separating the flange. The splits and open underside provide access to remove supports. Trimming around spoke junctions and clamp ears may be needed. Remove any material remaining in the wire passage and between mating surfaces before the unpowered fit test.

- [Original missing coverage](Upper%20guard/First%20layer.png)
- [Corrected hoop and support feet](Revised%20upper%20guard/Actual%20flange%20coverage.png)
- [Close-up of the attached flange](Revised%20upper%20guard/Attached%20rim%20detail.png)
- [First model deposition detected above support](Revised%20upper%20guard/Bridge%20or%20first%20supported%20layer.png)

## Upper layers and assembly surfaces

All three files use 0.20 mm layers. On the corrected upper, the first detected model paths over support are at 7.20 mm and run at 10–11 mm/s. Support has three top interface layers and a 0.20 mm vertical release gap. Bridge paths farther up run at up to 25 mm/s. The largest projected unsupported bridge interval was 3.31 mm at 21.80 mm, with backing at both ends of that segment. The top/bottom of a support contact can still leave a rough patch. Inspect thin posts, spoke junctions and the clamp channel for peeling or damage after removing support.

The jaws print on the two split faces and need no supports. The full first-layer paths showed zero uncovered region in the 15 mm exterior band at the same 0.25 mm tolerance. Outward measurements across the exposed jaw sides were about 19.4–19.5 mm. At 7.40 mm height, a bridge spans the saddle opening. The screen found **12.51 mm** of free span, supported at both ends, deposited at 15 mm/s. A sagging strand here can interfere with the arm despite nominal digital clearance. Inspect the first jaw's inner surface before making the other three.

- [Single jaw first layer](Jaw%20x1/First%20layer.png) · [Brim contact detail](Jaw%20x1/Brim%20seam%20detail.png) · [Actual bridge](Jaw%20x1/Bridge%20or%20first%20supported%20layer.png)
- [Four jaws first layer](Jaw%20x4/First%20layer.png) · [Brim contact detail](Jaw%20x4/Brim%20seam%20detail.png) · [Actual bridge](Jaw%20x4/Bridge%20or%20first%20supported%20layer.png)

## Scope of the checks

For each complete archive, the review checked archive integrity, the embedded G-code checksum and the final file's SHA-256 fingerprint. Every object's positive-extrusion move on every declared layer was decoded, including arcs. All layers had deposition, monotonically increasing height and matching deposition heights. The programmed part, support and brim lines stay within the 256 × 256 mm bed and clear the excluded corner from (0,0) to (18,28) mm. Each file commands the 55 °C bed, includes the 220 °C nozzle setting and switches heat off at the end. Priming, wiping, homing and conditional machine macros are outside the deposited-model fit check. Per-layer moves by feature and speed bounds are in each folder's `All layers.json`. File hashes and support-contact layer readings are in `Checks.json`.

The bridge screen compares paths with material from the preceding 0.45 mm of height, sampled at about 0.33 mm with a one-cell contact allowance. Its reported intervals describe this digital projection. Firmware, compressed beads, flexible support, extrusion variation and actual peel force can change the printed result. No printer was started and no removable card was written during this review.
