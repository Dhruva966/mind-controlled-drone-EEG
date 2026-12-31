# Bridge anchoring and support-removal access

The physical inspection priorities below apply to the first print. A previous extrusion under an endpoint gives it a possible anchor. Only a physical print can show that the strand bonded, the roof held its shape and all support broke away cleanly.

| Job | Part | Bridge strokes screened | Both endpoints on model or earlier same-layer material | Both endpoints evidenced, with at least one on support | One end unresolved | Straight approach with 2 mm / 4 mm probe |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 | Back_Left_Arm | 903 | 754 | 148 | 1 | 99.9% / 98.9% |
| 2 | Back_Right_Arm | 1021 | 882 | 137 | 2 | 99.9% / 97.7% |
| 3 | ESC_Wire_Protector_reversed | 0 | 0 | 0 | 0 | 100.0% / 97.3% |
| 4 | Front_Left_Arm | 1011 | 935 | 72 | 4 | 99.8% / 97.4% |
| 5 | Battery_saddle | 386 | 337 | 49 | 0 | 99.7% / 98.8% |
| 6 | Camera_protector_5_degree_noches | 591 | 522 | 68 | 1 | 99.7% / 98.9% |
| 7 | Front_Right_Arm | 956 | 879 | 77 | 0 | 99.9% / 98.0% |
| 8 | Canopy | 1010 | 785 | 224 | 1 | 100.0% / 99.6% |
| 9 | bottom | 370 | 370 | 0 | 0 | 100.0% / 96.2% |
| 10 | Drone_Body | 1019 | 972 | 40 | 7 | 97.8% / 91.5% |
| 11 | antenna_adaptor | 172 | 167 | 5 | 0 | 96.2% / 85.8% |
| 12 | ESC_or_Wire_Protector | 0 | 0 | 0 | 0 | 100.0% / 96.4% |

7,439 bridge strokes at least 1 mm long were screened. 16 had one end without a detected underlying or earlier lateral anchor. 0 screened strokes had both ends unresolved. The files for the two wire protectors contain overhang paths but no slicer-tagged bridge strokes of this length. The [endpoint exceptions](Bridge%20endpoint%20exceptions.csv) include print coordinates and height in millimetres. Stroke length in that file is deposited length, not the unsupported span.

Every file was decoded in deposition order. Circular moves were tessellated to 0.01 mm chord tolerance. Consecutive bridge extrusions were split at turns exceeding 55 degrees, then the first and last 0.8 mm of each stroke were tested. The check searched projected model deposition up to 0.25 mm below, prior same-layer material and support up to 0.45 mm below. A 0.20 mm raster allowance accommodates bead position. Supports can sit across a designed breakaway gap. Endpoint evidence is geometric, not proof of bonding. Untagged overhangs and very short connector strokes are outside this count.

For support cleanup, the actual deposited support paths were sampled into 0.8 mm occupied voxels. The finished solid was reconstructed from cross-sections in print coordinates. The table gives the fraction of occupied support voxels that the tip of a 2 or 4 mm diameter probe could approach from an exterior face in at least one of six straight directions after the print is off the bed. A voxel-sized uncertainty was allowed at the tip. A narrow flexible tool or angled entry may reach more sites. The test omits the tool handle, gripping or fracture force, obstruction by other support pieces and the size of fragments that must come back out. It does not establish that any whole support is removable intact.

**Physical inspection priorities.** The main body has blind pockets around electronics and fastening features; inspect them from both ends before installing electronics. The small passages in the antenna adapter and the recessed seats in the bottom plate limit a 4 mm tool. On each arm, inspect the motor recess, shaft opening and the underside of the raised tip. On the canopy and camera guard, remove support through the openings and inspect the inside corners. Check the strap passages in the battery saddle and both wire protectors for retained slivers.

The [file fingerprint list](Bridge%20audit%20file%20hashes.csv) identifies the twelve exact standalone jobs screened. The four arm jobs use the motor drawing revision with a 16 mm pitch circle. Physical motor fit and screw depth remain separate from this slicing review.

## Closer inspection of the 16 flagged endpoints

A second check used the programmed width of each bead and distances to the individual extrusion paths. Nine flagged tips overlap an earlier bead in projection. These include every main-body flag and the tips at 10.2 mm print height on the front-left and rear-right arms. Five of the seven body tips rely on a neighboring bead in the same layer; bonding at these contacts needs physical confirmation. The body's longest flagged strand is 13.86 mm long. Its suspect end meets a previously extruded neighbor, with projected lower-support contact 0.32 mm inward from that end. [Distances and coordinates for all 16 tips](Bridge%20endpoint%20detail.csv)

Seven tips have a projected gap. The rear-right arm has the only flagged **start**. At 14.0 mm print height, the nozzle starts a 2.09 mm strand roughly 0.12 mm beyond the closest lower bead edge after accounting for both bead widths. The strand travels about 0.92 mm before gaining lower-bead overlap. An independent 45-degree bridge-angle re-slice produced the identical unsupported start as the retained 90-degree setting. Inspect that short strand for curling or sag. The camera guard at 3.2 mm has a free **end** that projects about 2.08 mm along its path beyond lower overlap. A neighboring bead is only about 0.05 mm away edge to edge. The other five tips on the rear-left arm, front-left arm and canopy continue into a turn; those ends extend about 1.44–1.84 mm along their paths beyond lower overlap. Check the turns for drooping or loose threads. Rotation or an angle change has not been shown to improve these regions.

Distances use the commanded extrusion width and circular-end footprints, with a 0.04 mm search increment along each strand. The file fingerprints identify the four final arm jobs with the removable motor-center half-lip. All measurements describe programmed toolpaths. Extrusion width, bonding, breakaway behavior and load capacity still need physical checks.

Rear-right arm support threshold comparison. All 1,021 bridge strokes were rechecked on each complete 45-degree and 50-degree support-threshold export. Both produced the same 0.118 mm start gap and 0.92 mm distance to lower contact at 14.0 mm print height. Neither added a newly unresolved endpoint. The 45-degree variant added lower support to the already side-supported end at 10.2 mm. Keep the 35-degree Back_Right_Arm.gcode.3mf as a pilot. Its estimate is 6 hours 3 minutes 35 seconds, compared with 6 hours 5 minutes 30 seconds and 6 hours 6 minutes 11 seconds for 45 and 50 degrees.
