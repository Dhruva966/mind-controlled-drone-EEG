# Flight-controller board planning limit

For the widened Aidenrowe X240 frame and version 13 camera and guard study, reserve a centered box **1.614 × 1.535 × 0.236 in / 41 × 39 × 6 mm** for the flight controller including mounted components. Width runs across the drone. Length runs nose to tail. Components protruding past the board edges count toward this allowance. The chosen maximum for the custom printed circuit board outline is **41 mm across × 39 mm nose to tail** (1.614 × 1.535 in / 41 × 39 mm). Use the full rectangle centered on the stack. At full size, keep connector housings and component bodies inside its perimeter. Reserve separate space for mating plugs and cable bends. The 0.236 in / 6 mm height includes the board, components and solder on both faces. Check assembled balance using actual component masses and battery position.

| Feature | Design reference |
| --- | --- |
| Bottom and top of populated box above the deck | 0.512 and 0.748 in / 13 and 19 mm |
| Candidate board mounting plane | 0.630 in / 16 mm above the deck |
| Four stack mounting centers | Square on 1.201 in / 30.5 mm centers. Confirm holes, standoffs and retention against actual hardware. |
| Space below the box to modeled speed controller | 0.094 in / 2.379 mm before solder projections, fasteners and wiring |
| Right-side GCT USB4105-GF-A connector | Local top at 0.760 in / 19.310 mm. This location clears modeled plastic with the lid shut. |

The section check intersected the box against the exported frame, camera integration pieces and installed guards. The nominal box cleared these plastics. Expanding only its width with length fixed encounters the canopy around 2.087 in / 53.0 mm. Expanding only its length with width fixed encounters it around 2.265 in / 57.54 mm. These are independent contact limits with zero working clearance and exclude the electronics. Use the populated box for board planning.

The canopy covers the flight controller and the bottom plate shields it from below. Cable and frame openings leave it exposed to the environment. The modeled straight plug path for the service port was blocked with the canopy closed. With the battery and saddle removed, a 15° opening cleared the assumed center-right plug path. Verify the actual cable grip, insertion, removal and bend with the full harness installed.

Both the main and indicator-study KiCad board files still lack a populated layout or a finished outline. Recheck the populated export with connectors mated, harness, standoffs, fasteners and printed shell before fabrication.

[Original service-access study, plug clearance sweep and mount coordinates](../../Chassis/Aidenrowe%20X240%20-%20wide%20bay%204.35%20mm%20revision%202/Design%20review/Flight%20controller%20service%20access.md)
