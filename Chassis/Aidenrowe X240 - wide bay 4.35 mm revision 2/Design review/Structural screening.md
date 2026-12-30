# Wind, bending and impact screening

This is a limited structural screen of the revised front-right printed arm. Fusion's Simulation workspace and study commands were present on the student installation. The chassis contains mesh bodies; no Fusion solid/contact study, solver result or cloud credit expenditure was represented as completed. The numerical results below were calculated independently on the actual exported arm shape. Fusion's component-interference tool for solid bodies is not an assembly stress solver.

## Loads and supports

The motor axis is 120.2 mm radially from the vehicle center. The test fixes the cross section 45 mm out from center as if the inner arm were held in a rigid fixture. A distributed load acts near the motor's bolt circle. The model omits actual screw tension, nut slip, body flexibility, local bearing, wire-cover retention, motor imbalance, motor torque and the battery saddle under impact. It does not give peak strain at the arm bolts or demonstrate assembly strength.

For a wind example, the projected side silhouette of the frame, nominal battery and simplified motors is about 0.0137 square metres. Rotating propellers and detailed airflow are omitted. With air density 1.225 kg/m³ and an assumed drag coefficient of 1.2, the drag equation gives about 1.0 N at 10 m/s and 2.3 N at 15 m/s. The lateral bench case applies 2.25 N at one motor perpendicular to the arm. This is a deliberately localized load case and does not reproduce the load distribution in controlled flight. [NASA drag equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/)

A second case applies 5 N vertically at that motor. For scale, a 0.69 kg vehicle in level hover needs about 1.7 N average thrust per motor. Five newtons is a bench comparison load, not a maximum propulsion or landing load.

## Elastic response

The local finite-element model uses eight-node hexahedral elements on three voxel grids (2.5, 2.0 and 1.6 mm). Layer planes follow the recommended seat-up arm print. The assumed effective moduli in the two bed directions are 2,000 MPa and the through-layer modulus is 1,000 MPa. Shear moduli are 700 MPa in-plane and 400 MPa across layers. Assumed Poisson couplings are 0.30 and 0.23. These are screening inputs, not tests on the user's polylactic acid filament. The model treats the print as a direction-dependent continuous material. It does not resolve extrusion paths, heat damage, individual walls, infill voids or layer debonding.

At 1.6 mm grid spacing the sideways case displaces the motor seat about 0.024 mm; the 99th percentile absolute principal strain away from the fixture/load is about 0.0088%. The 5 N vertical case gives about 0.080 mm and 0.023%. Strain means local fractional stretching or shortening. Mesh spacing changes both results; see all three grids. The percentile excludes the fixture and loading zone, where peaks depend strongly on boundary modeling. A second, tapered beam estimate uses cross sections every 0.5 mm with a 1.68 mm perimeter band and a reduced-stiffness core. For 5 N vertically the estimated tip movement is roughly 0.075–0.159 mm. Agreement in order of magnitude is useful for selecting a bench measurement, not a safety factor. [Finite-element results](<Arm finite-element results.csv>) · [Beam section calculations](<Arm load sections.csv>)

## Falling

For an assumed 0.69 kg drone dropped 0.5 m, gravitational potential energy is about 3.4 joules. If one motor strikes first and stopping travel is only 5 mm, that energy divided by travel gives about 680 N average stopping force; at 20 mm travel it gives about 170 N. A one-metre drop doubles the energy. The actual peak, how many arms share the impact and stopping distance are unknown. A static elastic model cannot predict the rebound, cracking, layer separation, fastener pull-through or battery retention. Extrapolating the 5 N numbers to hundreds of newtons is invalid. [Autodesk dynamic event simulation](https://help.autodesk.com/view/fusion360/ENU/?contextId=PRE-EVENT-SIM) · [Prusa material behavior](https://help.prusa3d.com/article/pla_2062)

Before flight, test a printed arm in the actual clamp under increasing, measured lateral and vertical forces. Record motor movement, twist, looseness and permanent set after unloading. Use an unpowered chassis and an inert mass matching the battery for controlled low-height impact tests. Record impact face, surface, height and damage to the guard, root, motor pad, battery stops and strap eyes. No live flight, crash or thermal qualification has been performed.
