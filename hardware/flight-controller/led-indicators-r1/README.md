# Eight indicator draft, revision 1

Open `FlightController.kicad_pro` in KiCad 10. D1–D4 are green, D5–D8 red; R5–R12 are one 1 kΩ provisional resistor per LED. All eight series branches are wired. Two color-bank drive nets are unassigned; drivers, processor pins, exact LEDs and final current are pending. Do not fabricate this incomplete design.

Baseline has 28 components and zero wires. Revised file has 44 components. Existing native component fields and net membership are preserved. Native electrical checks show the same 157 findings as baseline. Board remains unchanged. Reports and the SVG/PNG preview are local in `reports/`; connectivity summary is retained with the source. Script `../tools/add_led_revision.py` reproduces an additive revision from the preserved parent baseline using installed KiCad Device symbols. Generated UUIDs vary on rebuild.

Firmware rules are deferred. User requested green for normal operation, red for issues and red while landed. Record any later state mapping explicitly.
