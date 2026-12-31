# Software and firmware

The intended ground interface reads Xbox controller inputs on a computer and sends bounded commands through a compatible ExpressLRS transmitter. The user wants a Raspberry Pi as a portable host, connected to the Xbox controller by a USB data cable and mechanically mounted with it. The exact bridge hardware, operating-system support, command framing, watchdog behavior and measured timing are unresolved.

The flight controller will read its motion sensor and control the external motor controller. Processor pin assignments, firmware target, clock, motor timer resources and receiver serial interface require review before board layout.

## Existing code

[Guard geometry generator](../Chassis/X240%20removable%20guards%20R1/build_guards.py) is existing mechanical design code. Its outputs belong to the named guard revision. Read that revision's review before fabrication.

No working Xbox-to-transmitter bridge or flight firmware is claimed by this repository. The Mallowmask acquisition code is a related project with its own validation history.

When code is added, document the entry point, dependencies, supported hardware and firmware versions, wiring, run command and recorded tests. Measure command timing and verify the response to disconnected or stale input before using the bridge for flight.
