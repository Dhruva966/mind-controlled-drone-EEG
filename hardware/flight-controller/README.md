# Custom flight-controller source snapshot

Imported unchanged from the existing local FlightController working project on December 31, 2026. This snapshot preserves the schematic, board, project settings and custom motion-sensor symbol for review on GitHub.

Open FlightController.kicad_pro in KiCad. The saved schematic has three placed component symbols and zero wires. The board has zero footprints and zero routed segments. Component choices and package mapping still need review.

The imported symbol table references the KiCad 10 standard symbol directory. The custom library file is included under Libraries. Check its registration in KiCad before placing new custom symbols. No library reset or schematic change was made during this import.

[Draft parts and per-pin passive counts](PARTS-DRAFT.md) preserve the prior planning list. Candidate values and placeholders require verification against the wired circuit. Component quantities are per proposed controller board.

| Imported file | SHA-256 |
| --- | --- |
| FlightController.kicad_pro | d36edfaff50a469d5bbab54bb8105adcfca8d280e240f25bbbb5b10ace3c6d9b |
| FlightController.kicad_sch | c92115cec92d14bb8633608598aa79f162405790c2bc9dac3ea7ca49ac3cdccf |
| FlightController.kicad_pcb | 7829957e7338e332a94dc7033609c47f00a6f41b9c34c8ad4c085579b7a6338f |
| sym-lib-table | 7acda68dcc5c5c2606650c83da143706479c26810d26b6a17760686d72668585 |
| Libraries/DroneFlight.kicad_sym | 7eda4fdf325294d3dfe878840d2ef59ba4981bf12cc9428fc527cc771fbd862c |
