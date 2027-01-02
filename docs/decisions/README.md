# Design decisions

Record each decision with its date, status, reason, evidence and the test that could change it. Add a dated superseding entry when a choice changes.

| Date | Decision and status | Reason and evidence | Open verification |
| --- | --- | --- | --- |
| 2026-12-30 | Adapt Aidenrowe X240, current widened-bay revision 2 | Separate arms, canopy and battery saddle retain an existing designer's frame. [Current frame record](../../Chassis/Aidenrowe%20X240%20-%20wide%20bay%204.35%20mm%20revision%202/README.md) | Fit delivered components, inspect print quality and run structural/thermal checks |
| 2026-12-30 | Use PLA (polylactic acid) printed structure with metal fasteners | User's available material and makerspace access | Printed strength, creep, vibration and impact remain unverified |
| 2026-12-30 | Use #8-32 VEX structural hardware | User has this hardware. Current revision uses 4.35 mm design holes. Earlier 4.60 mm fit study is historical. | Actual clearance coupon, engagement and nut retention |
| 2026-12-31 | Keep both propeller four-packs and choose pink | User wants one complete spare set. Black variant was unavailable. | Inspect fit and damage after receipt |
| 2026-12-31 | Hold Pocket and loose cells, pursue Xbox/computer control | User wants to reuse the Xbox controller and later use a Raspberry Pi as a portable bridge | Separate transmitter interface, power, latency, arming and lost-input behavior |
| 2026-12-31 | Trial 1 mm plain glass-epoxy material | Rigid spacer candidate for comparison with direct motor mounting | Missing seller thermal data. Measure motor base and PLA temperatures under load. Hardware can conduct heat around a spacer. |
| 2026-12-31 | Hold custom board fabrication and loose component orders | Board schematic is unwired and routing incomplete | Review electrical rules, board layout, power, firmware and mechanical interface |
| 2026-12-31 | Check Samueli hardware before buying fasteners | User has makerspace access. Published equipment page gives no specific consumable inventory. | Confirm actual thread, length, stock and access terms |
| 2026-12-31 | Keep existing order without extra threshold purchases | User explicitly declined adding spares solely for shipping | Support review of conflicting banner and $20.68 shipping charge |

For each new decision, include the affected files or native design version, assumptions, alternatives considered and why the selected option fits the requirements. If an assumption fails, link the resulting change and tests.

## December 31 portable controller request

Plan a removable holder fastened with screws to combine the existing Xbox controller, Raspberry Pi and transmitter. Use wired USB between Xbox and Pi. Holder dimensions, attachment points and screw lengths wait for exact hardware selection and a grip/access trial. The Pi-to-transmitter electrical interface and portable power remain open. The antenna is a separate connected radio component.


## December 31 measured transmitter power evidence

Retain Ranger Nano for a low-power prototype using owned Anker Zolo A1684, with fixed 25–100 mW radio output and vibration disabled initially. Defer housing design and printing. Third-party module-only measurements at 7.4 V support an estimated 0.43 A at 5 V for the 100 mW setting, while 1 W implies about 0.89 A before any extra allowance. These are equal-power calculations, not USB measurements or maximum ratings. Pi 4 allows 1.2 A total to USB accessories. Controller and total bank current remain unmeasured. See [power review](../../hardware/ground-controller/README.md#december-31-quantitative-power-review-supersedes-earlier-power-source-status). A test exceeding the limit or producing voltage dips/reset events changes the transmitter power arrangement. Wall adapter remains on hold.

## January 1, 2027 frame print selection

For widened-bay revision 2, omit rear wire covers 02 and 03 from the active build and preserve their original files and numbers. Inspect wire routing and retention on both exposed rear arms. Keep 07 because the front guard also supports the canopy closure. Hold original rear canopy antenna adapter 10 until the hinge and fastener stack can be checked with and without the adapter. The optional front-right RP1 receiver antenna holder addresses a separate mounting point. Exclude all fit coupons and sizing gauges from the active print plan. Keep prior revisions archived. Guard job 15 makes one complete installed clamp jaw as an alternative to the four-jaw job 14.

Dhruva reports PETG (glycol-modified polyethylene terephthalate) as the material used on the printer, superseding the December 30 PLA material assumption for those physical parts. Current checked frame and guard toolpaths are for PLA (polylactic acid). Recheck actual toolpaths after slicing for the selected PETG. [Active numbered frame list](../../Portfolio/README.md#individual-frame-prints) · [Build log](../build-log/README.md)


## December 31 eight-indicator schematic draft

Added a new KiCad revision with four green and four red indicators, each with its own provisional 1 kΩ series resistor. Individual resistors prevent one diode's forward-voltage difference from controlling the whole parallel bank. Grouped color-bank drive, exact diodes and firmware rules remain open. User proposed red while landed and green during proper operation; final state priorities and fault criteria are deferred. Original native sources are preserved. No PCB layout or board purchase was performed.

## January 1, 2027 • compact video layout

Use the RunCam Split 4 V3 and separate analog transmitter as layout candidates, with high-resolution onboard recording and a lower-resolution laptop preview. Retain the assembled dimensions of all four arms, the canopy and bottom. A removable external mount is an acceptable alternative to crowding the reserved flight-controller area. Confirm protection, propeller clearance, connector and card travel, regulated power budget and receiving channel before treating the proposal as ready to fly. The USB capture path and laptop receiver are ground-side equipment.

## January 1, 2027 • two-piece ground-controller cradle

The second cradle study keeps the upright Raspberry Pi 4 Model B behind the Xbox controller. A removable front piece wraps around the controller and meets the rear Pi support. Two diagonal #8-32 screws secure the halves, and two locating pins guide alignment at the opposite corners. This leaves the Pi card slot accessible from below and lets the controller come out for service. The hole and nut-pocket dimensions depend on the actual fasteners and printer. Retain the earlier strap cradle for comparison. [Two-piece cradle study](../../hardware/ground-controller/Controller%20cradle%20study/Two-piece%20R2/)

## January 1, 2027 • hinged ground-controller cradle R3

Keep the door attached on the player’s right during controller removal. Two 3 mm stainless clevis pins hold that hinge, each secured with a split cotter through the pin tip. Both latch screws move to the left. Opening the door 120° gives the controller a removal path while the Raspberry Pi stays mounted. This is the current mechanical study. R2 remains available for comparison. [Hinge hardware](../../hardware/ground-controller/Controller%20cradle%20study/Hinged%20R3/Hinge%20hardware%20sources.md) · [Removal and reinsertion](../../hardware/ground-controller/Controller%20cradle%20study/Hinged%20R3/Independent%20motion%20check/Readme.md)

## January 1, 2027 • raised controller hinge R4

Move the right hinge and its retainer above the lower grip. Lift the rear support pads toward the center of the shell and connect the two upper hinge barrels with a single headed stainless pin. The pin is 1.181 in (30 mm) long and uses a removable split cotter. Raising this hardware clears space for the hand and changes how the controller comes out. Hand comfort, hinge flex and actual pin fit still require a physical assembly. [Revised hinge dimensions and sources](../../hardware/ground-controller/Controller%20cradle%20study/Raised%20hinge%20R4/Hinge%20hardware%20sources.md)
