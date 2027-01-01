# Custom flight-controller source snapshot

Imported unchanged from the existing local FlightController working project on December 31, 2026. This snapshot preserves the schematic, board, project settings and custom motion-sensor symbol for review on GitHub.

Open FlightController.kicad_pro in KiCad. The saved baseline schematic has 28 placed component symbols and zero wires. Earlier documentation incorrectly counted only its three principal symbols. The board has zero footprints and zero routed segments. Component choices and package mapping still need review.

The imported symbol table references the KiCad 10 standard symbol directory. The custom library file is included under Libraries. Check its registration in KiCad before placing new custom symbols. No library reset or schematic change was made during this import.

[Draft parts and per-pin passive counts](PARTS-DRAFT.md) preserve the prior planning list. Candidate values and placeholders require verification against the wired circuit. Component quantities are per proposed controller board.

| Imported file | SHA-256 |
| --- | --- |
| FlightController.kicad_pro | d36edfaff50a469d5bbab54bb8105adcfca8d280e240f25bbbb5b10ace3c6d9b |
| FlightController.kicad_sch | c92115cec92d14bb8633608598aa79f162405790c2bc9dac3ea7ca49ac3cdccf |
| FlightController.kicad_pcb | 7829957e7338e332a94dc7033609c47f00a6f41b9c34c8ad4c085579b7a6338f |
| sym-lib-table | 7acda68dcc5c5c2606650c83da143706479c26810d26b6a17760686d72668585 |
| Libraries/DroneFlight.kicad_sym | 7eda4fdf325294d3dfe878840d2ef59ba4981bf12cc9428fc527cc771fbd862c |


## Current LED draft revision

Open [led-indicators-r1/FlightController.kicad_pro](led-indicators-r1/FlightController.kicad_pro) for the December 31 eight-indicator addition. This new native revision preserves all 28 baseline components, adds D1–D4 green and D5–D8 red, and adds eight series resistors R5–R12. Existing baseline files and the separately open legacy project were preserved.

One 1 kΩ provisional resistor per branch; candidate footprints are `LED_SMD:LED_0805_2012Metric` and `Resistor_SMD:R_0603_1608Metric`. Exact LED part numbers and forward voltages are unresolved. The two bank-drive nets are deliberately not assigned to processor pins or a supply. Driver selection must account for the four-LED load; do not infer direct processor drive from a labeled net. Supply voltage, brightness, driver circuit, physical placement and visibility remain open. Board layout is unchanged.

The user's requested behavior is green for normal operation, red for an issue, with red when landed as a requested state. Firmware priority, startup/default behavior, arming, failsafe and sensor criteria will be defined later; an illuminated green bank alone cannot establish flight readiness.

KiCad 10.0.7 exported the updated schematic and native netlist. All eight series resistor/LED connections, two bank inputs and shared ground were checked. Existing component values, footprints and connectivity were preserved. Both baseline and revised electrical rules checks report 157 findings (139 unconnected-pin, five undriven-pin, 13 undriven-power), so the full design remains incomplete. No hardware test was performed. Local reports and preview are under `led-indicators-r1/reports/`.
