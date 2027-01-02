# Build log

## December 31, 2026

Purchased four Flash Hobby motors, one Hummingbird speed controller, one RadioMaster receiver, one four-cell pack and two pink propeller four-packs. Paid $254.30 including shipping and estimated tax. Receipt and delivery are pending. The user sent support the order confirmation to investigate the shipping charge.

Verified the Amazon cart contains one B6neo charger and one plain 1 mm glass-epoxy sheet. A January 2 local automation is set to attempt the authorized purchase after checking duplicates, delivery timing, prices and payment. Purchase confirmation is still pending.

Created the hardware register, decision log and software index using the saved Hypnos documentation as a structural reference. The live historical Hypnos file request returned 404 during this session. Imported an unchanged dated snapshot of the existing KiCad source for versioned review.

No physical motor temperature, thrust, crash or flight test result was collected in this session. Existing [mechanical review files](../../Chassis/Aidenrowe%20X240%20-%20wide%20bay%204.35%20mm%20revision%202/Design%20review/) describe digital checks and their limitations. [Portfolio](../../Portfolio/README.md) links pilot print files.

## Add a build session

Record date, objective, source revision, changes, test setup, raw evidence paths, observations, outcome and next unresolved check. Identify the actual assembled unit and any substituted parts. Preserve unsuccessful results so later revisions can explain what changed.

When parts arrive, record received quantities and variants, motor mounting dimensions, supplied screw lengths, board/harness pin labels, battery condition and fit. Link redacted measurement photos. Keep invoices, address labels and payment screenshots private.

## December 31 ground controller packaging

Recorded the user’s portable controller concept and deferred its mechanical design. Added Pi storage, USB data cable and portable power to the remaining selection list. No ground-side hardware purchase or holder geometry change was made.

## December 31 owned Pi and ground-link research

User confirmed Raspberry Pi 4 Model B and Xbox controller ownership. Updated the existing holder task and recorded a Ranger Nano direct-USB prototype candidate, exact power/cable gaps, source links and a latency measurement plan. No hardware was ordered or physically tested.

## December 31 storage and cable inventory

Recorded both cable types as user-owned and microSD storage and suitable Pi power as needed. Explained separate Pi boot storage and printer transfer use, and the need to verify laptop USB power under the shared peripheral load.

## December 31 accessory selection and payment check

Checked Hypnos power inventory and selected Pi storage, official wall supply and Ranger Nano listing candidates. Amazon verification blocked confirmation of the three additions. Expanded the January 2 ordering task with duplicate checks and the requested arrival window. Rechecked UCLA email and found the existing RaceDayQuads order confirmation with no subsequent decline/cancellation notice in that search. Merchant order acceptance is confirmed, while bank settlement was not inspected.

## December 31 Pi power supply cart confirmation

User completed Amazon verification. Added one official Pi supply and confirmed the cart summary increased from two items/$51.39 to three items/$66.84. A subsequent verification prompt blocked the remaining two additions. No Amazon purchase was submitted.


## December 31 Anker and quantitative radio power research

Verified Anker A1684 manual output of 5 V / 3 A. Found independent Ranger Nano module-only current measurements across six radio settings, distinguished 7.4 V measurements from calculated 5 V estimates, and compared corrected Ranger Micro and full-size Ranger samples. Excluded BetaFPV current comparisons because the author says those include the entire radio. Updated existing Todoist housing task to remain deferred and unscheduled. No hardware measurements, CAD edits, print preparation or new purchase occurred. Updated current power and cart status; complete-system verification is still open.

## December 31 printed frame material correction

Dhruva reports using PETG (polyethylene terephthalate glycol-modified) for the drone prints. Previously reported completed parts include the bottom, canopy and back-left arm. The exact filament product and the settings actually used on the printer are unconfirmed. The released frame jobs 01–12 and guard jobs 13–15 were sliced for PLA (polylactic acid). Their toolpath reviews apply to those PLA files. Hold those jobs for PETG use until the appropriate filament profile is selected, the jobs are resliced and the resulting paths are reviewed. No material or mechanical test was performed.

## January 1, 2027 frame print list

Removed rear wire covers 02 and 03 from the active list and retained their archived files. Kept front guard 07 for canopy closure. Original rear canopy adapter 10 is on hold until its hinge role can be verified. The optional front-right receiver antenna holder is separate. [Current numbered list](../../Portfolio/README.md#individual-frame-prints)


## December 31 eight indicators and Amazon checkout handoff

Built `hardware/flight-controller/led-indicators-r1` as a native KiCad revision. Added D1–D8 and R5–R12, verified all eight series connections through the native netlist, and inspected the SVG-derived preview. KiCad electrical rules findings remain 157 with unchanged type counts from baseline. Corrected earlier documentation: baseline contains 28 placed symbols, not three. Bank drivers, pins, LED ordering codes and firmware behavior are still open.

Amazon verification succeeded and Nano listing B0DYTXQHHH was added once; cart confirmed four items/$119.37 and checkout showed $131.60 including tax/free shipping. User then requested manual payment for only Nano and microSD, deferring charger and sheet. Browser manual control blocked the checkout split/address correction; tab later disappeared from the task. Purchase not confirmed. Controller research found secondary reports of a 5 V / 480 mA nameplate rating; exact owned revision and actual draw unverified. Budget 500 mA provisionally, not as a measured consumption figure.


## December 31 Amazon order verified after manual checkout

Reopened Amazon cart read-only and found only deferred charger/sheet remaining. Checked order history before any additions and confirmed the user had ordered Nano and microSD for $74.94. Recorded arrival estimates January 7 and January 5–7. Updated the existing January 2 automation to buy only the deferred charger and sheet, with duplicate and delivery-window checks. No purchase was submitted by the assistant. Earlier checkout-pending status is superseded by this verification.

## January 1, 2027 • frame print status

Dhruva reports the canopy, bottom and all four arms have been printed. Treat these six shapes as fixed in camera integration. A protected external camera/recorder mount is acceptable if it provides card access. Physical fit, wire routes and clamp/impact performance still need tests. The permitted changes to the unprinted parts do not establish that a regenerated printer file has been reviewed.

## January 1, 2027 • ground-controller clamp study R2

Saved the two-piece Raspberry Pi 4 Model B controller mount in Fusion version 5. The upright board moved 19 mm closer to the controller. The final front and rear meshes had no overlapping solid volume with each other or the reference controller. The narrowest measured hard gaps to the controller were 0.299 mm at the front and 0.466 mm behind it. The reference board and bracket cleared after the rear braces were trimmed. The four small metal hardware meshes illustrate assembly and are excluded from the two plastic print parts. The actual controller, fastener sizes, cable access and hand comfort still need checking. This is a preserved work-in-progress milestone while the third revision is developed. [Assembly, measurements and limits](../../hardware/ground-controller/Controller%20cradle%20study/Two-piece%20R2/Design%20and%20assembly.md)

## January 1, 2027 • hinged ground-controller cradle R3

Checked the hinged front door, rear support, metal hardware and reference controller through opening, tilted withdrawal and reinsertion. The smallest sampled gaps were 0.0074 in (0.188 mm) during door opening and 0.0183 in (0.466 mm) during withdrawal. The final service pose left 2.51 in (63.65 mm) between the controller and fixture. Hand comfort, printed hinge play, real controller shape, cable access and behavior under load still need a bench assembly. The metal parts shown in the folder are hardware references. [Motion checks, results and files](../../hardware/ground-controller/Controller%20cradle%20study/Hinged%20R3/Independent%20motion%20check/Readme.md)

## January 1, 2027 • raised controller hinge R4

The raised hinge and smaller rear pads clear the lower grips. The reference controller can now slide out toward the player and left without tilting. With the two left latches released and the door open 120°, the motion review measured at least 0.036 in (0.915 mm) clearance at the sampled withdrawal positions. Closer hinge barrels increase the forces they must carry for a given bending moment. Verify the printed hinge and its attachments under load, seat the actual controller, and check the hand position before relying on this revision. [Rear grip comparison](../../hardware/ground-controller/Controller%20cradle%20study/Raised%20hinge%20R4/Rear%20grip%20comparison.png) · [Rear support cross-sections](../../hardware/ground-controller/Controller%20cradle%20study/Raised%20hinge%20R4/Rear%20support%20sections.png)
