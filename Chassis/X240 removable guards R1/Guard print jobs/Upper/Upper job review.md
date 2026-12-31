# Upper propeller guard pilot

Print one upper guard per run. It fits any corner in the model. The back-left source mesh was turned upside down, placing the flat upper surface of the bumper directly against the textured plate. The four installed upper meshes agree within 0.000001 mm after rotating them into the same position.

The printer job is for a Bambu Lab P1S with a 0.4 mm nozzle, Generic PLA (polylactic acid), textured PEI (polyetherimide) plate, 220 °C nozzle, 55 °C bed, 0.20 mm layers, four perimeter walls and 25% gyroid infill. The estimate is **4 h 14 min 59 s and 34.29 g** including the removable brim and supports. It contains 171 layers.

## What changed after the first slice

Bambu Studio's automatic outer brim wrapped the main hoop but left the long outside edge of a support foot exposed. The supplied slicer source contains a sacrificial 0.20 mm thick flange shaped around both the actual first-slice support feet and the hoop. The native brim setting reads zero because the flange is included in the first-layer geometry. The hoop itself still starts directly on the plate. Normal snug supports rise from the flange toward the spokes and the upper jaw. Peel or trim the single-layer flange after printing. Support removal at the small post transitions and between the upper-jaw features needs physical confirmation.

## Export measurements

- The reconstructed first layer formed a single connected sheet. The fully covered band extending 15 mm around each of the original five support roots was measured using the exact exported nozzle paths, approximating each bead with its commanded line width. Along 561 outward probes around the 280-degree hoop, the continuous sheet extended at least 17.16 mm past the hoop edge. The first-layer material came within 34.43 mm of the closest plate edge.
- The expanded support feet and the hoop belong to the same extrusion sheet. Connected geometry predicts contact. Bed condition, flow, cooling and removal determine the physical result.
- The full model-height screen traced 772 bridge strokes at least 1 mm long. Each had a plausible attachment at both ends within the screen's 0.2 mm lateral tolerance. Of those, 550 found model material and 222 used support at one or both ends. This digital check does not measure physical support release, sag or clamping fit.
- Test one upper guard and one lower jaw on the already-printed back-left arm before repeating the upper job. The model's large outer arc prints in the plane of the bed. The posts extend across layers, so pushing the guard toward the blade by hand with power disconnected is an important physical test.
