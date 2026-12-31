# First support contact and removal

Height is the nozzle’s print height at the first native support strand. For a strand printed above the bed, the check counted each distinct support-foot region with material vertically in contact below some part of its footprint. Portions of a foot can cross a void. Counts do not establish that every square millimetre is supported or that the support will release easily. Nominal bead geometry was evaluated before release.

| Part | Slicer feature carrying adhesion | Height of first native support (mm) | Foot regions in contact / total | First-layer band (mm) | Clearance to front purge strip (mm) |
|---|---|---:|---:|---:|---:|
| Back Left Arm | Print-only flange | 0.40 | 11/11 | 17.99 | 64.83 |
| Back Right Arm | Print-only flange | 0.40 | 9/9 | 17.97 | 64.83 |
| Front Left Arm | Print-only flange | 0.40 | 8/8 | 17.99 | 63.83 |
| Front Right Arm | Print-only flange | 0.40 | 8/8 | 17.95 | 63.83 |
| Camera protector 5 degree noches | Print-only flange | 0.40 | 1/1 | 19.35 | 66.50 |
| Canopy | Print-only flange | 0.40 | 4/4 | 19.23 | 72.33 |
| Drone Body | Print-only flange | 0.40 | 3/3 | 17.61 | 81.00 |
| bottom | Print-only flange | 1.60 | 2/2 | 19.78 | 59.50 |
| Battery saddle | Print-only flange | 0.40 | 4/4 | 19.28 | 61.17 |
| ESC Wire Protector reversed | Outer-only brim | 0.20 | 3/3 | 17.89 | 86.00 |
| ESC or Wire Protector | Outer-only brim | 0.20 | 3/3 | 17.92 | 86.67 |
| antenna adaptor | Outer-only brim | 0.20 | 1/1 | 17.84 | 87.33 |

The first layer is 0.20 mm high. The nominal first-layer line width is 0.50 mm. Bambu Studio varies individual path widths to fill narrow features. The travel path and the separate front purge stroke are outside the measured footprint. The nominal gap above removable support is 0.20 mm. Lateral separation on higher layers is 0.35 mm. The synchronized flange jobs use a 0.01 mm bottom support distance, with actual bearing contact checked from the deposited path heights. The bottom plate’s earliest native supports begin at 1.60 mm on already-built material.

A tip on the rear-right arm begins before receiving lower support at print height 14.0 mm. Inspect this strand for curling. On the camera guard, inspect the free strand end at 3.2 mm. See [Bridge and support removal](Bridge%20and%20support%20removal.md) for the additional identified tips and the limits of simulated tool access.

For the rear-right arm, support under bridges was enabled. Testing overhang thresholds of 35, 45 and 50 degrees reproduced the same free start. The 35-degree version was retained and its filename marks the 14 mm pilot inspection.
