# Individual Bambu Lab P1S jobs

**Current build selection.** Omit 02 and 03 (rear wire covers), keep 07 for canopy closure, and hold 10 while its rear hinge role is checked. The files below are archived PLA pilot slices. Current material is user-reported PETG (glycol-modified polyethylene terephthalate). [Active print list and material status](../../../Portfolio/README.md#individual-frame-prints)

Each file in MicroSD prints one named part on a 256 × 256 mm textured polyetherimide (PEI) plate, with a 0.4 mm nozzle and generic polylactic acid (PLA). The four arm names specify the manufacturer drawing’s 16 mm motor bolt circle. Keep each file as a printer-ready .gcode.3mf archive. If you reslice, recheck the new paths.

| Part | Adhesion | Minimum exterior band (mm) | Bed edge (mm) | Slicer estimate | PLA (g) |
|---|---|---:|---:|---:|---:|
| Back Left Arm | Integrated flange | 18.0 | 25.7 | 6h 2m 3s | 39.5 |
| Back Right Arm | Integrated flange | 18.0 | 26.0 | 6h 3m 35s | 39.6 |
| Front Left Arm | Integrated flange | 18.0 | 25.2 | 5h 50m 39s | 38.1 |
| Front Right Arm | Integrated flange | 17.9 | 25.3 | 5h 50m 5s | 38.1 |
| Camera protector 5 degree noches | Integrated flange | 19.4 | 77.5 | 3h 23m 23s | 21.6 |
| Canopy | Integrated flange | 19.2 | 51.2 | 8h 19m 27s | 54.0 |
| Drone Body | Integrated flange | 17.6 | 50.8 | 4h 59m 10s | 31.6 |
| bottom | Integrated flange | 19.8 | 70.5 | 2h 49m 38s | 17.9 |
| Battery saddle | Integrated flange | 19.3 | 67.8 | 1h 18m 48s | 8.1 |
| ESC Wire Protector reversed | Native brim | 17.9 | 97.0 | 49m 37s | 4.3 |
| ESC or Wire Protector | Native brim | 17.9 | 97.7 | 49m 30s | 4.3 |
| antenna adaptor | Native brim | 17.8 | 92.8 | 59m 29s | 5.4 |

**Rear-right arm pilot:** At 14.0 mm print height, watch for curling where one bridge starts about 0.92 mm before reaching lower-layer overlap. The camera guard has a free bridge end at 3.2 mm. Inspect these features and the other flagged tips in [Bridge and support removal](Review/Bridge%20and%20support%20removal.md).

## What the first layer does

The three smaller jobs use Bambu Studio’s native outer brim. Their nominal first-layer bead envelopes connect all brim strands and bed-contact support islands to the part. The two wire covers connect 44 of 44 and 47 of 47 brim paths, respectively, and each connects three of three support islands. The antenna adaptor connects 42 of 42 brim paths and its one support island.

The other jobs use a 0.20 mm peel-away flange. The original part touches the plate, and the added material extends outward from its footprint. Slice sections at 0.001, 0.10 and 0.19 mm check that the original footprint remains present. Sections at 0.201, 0.30, 1, 2 and 10 mm check that the print-only addition ends after layer one. The arm jobs include a small first-layer shelf under support on one end of the central motor opening. The other half is open so you can work the shelf free after the print. Inspect the entire shaft opening and each screw passage before inserting hardware.

## How to use the evidence

Review/First layers shows the deposited first layer. Review/Seam closeups shows the full extension and a magnified view where it meets the part at two opposite exposed tips. The traced pink edge is the original section 0.10 mm above the bed. The exterior-band measurement uses nominal extrusion widths and a 0.167 mm raster. It estimates the shortest distance from the external printed part/support perimeter to the outer first-layer boundary. Internal openings are excluded from that metric. The separate connectivity check traces actual nominal beads from the main bed-contact island. Physical line width and adhesion will depend on the printer.

The nozzle is set to 220 °C and the textured bed to 55 °C. Model, brim, bridge and support deposition stays at or below 20 mm/s. Travel, firmware preparation and the front startup purge use their own commands. The archive and its embedded G-code were checked using the checksums recorded in Review/Job manifest.csv.

Watch the first layer on the printer. The neighboring lines at the corners should join into a single sheet. Stop if a corner lifts or a support foot begins dragging. Let the plate cool before releasing the part. Peel the brim or flange toward the edge in short sections, remove the supports and inspect the arm’s central shaft opening, bolt seats and bores. The bridge and support-removal report lists features still requiring physical inspection.
