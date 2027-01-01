# Drone parts list

The 5-inch quad has three jobs that belong in different places. The flight-controller board reads motion and sends commands. The four-in-one ESC (electronic speed controller) delivers motor power. The power board will supply regulated 5 volts to the flight electronics. Start with a flight-controller board that powers up on the bench and reports a tilt.

The saved schematic already contains **U2** (STM32F405RGTx), **U1** (ICM-42688-P), and **J1** (generic USB-C (Universal Serial Bus Type-C) receptacle). The saved baseline actually contains 28 component symbols, including support parts, and zero wires; the earlier three-symbol count was incomplete. The quantities below are per flight-controller board. Designators for the parts you add can come from KiCad annotation. Passive values and footprints are specified below. Choose the exact passive ordering codes when preparing the assembly order.

## 1. Custom flight-controller schematic

### Processor and sensor support parts

| Part or function | Qty | Part number or value | KiCad symbol or footprint | Status and purpose |
|---|---:|---|---|---|
| Flight processor, U2 | 1 | STMicroelectronics **STM32F405RGT6** | `MCU_ST_STM32F4:STM32F405RGTx` → `Package_QFP:LQFP-64_10x10mm_P0.5mm` | **Placed.** Runs the control software. |
| Motion sensor, U1 | 1 | TDK InvenSense **ICM-42688-P** | `DroneFlight:ICM-42688-P` → `Package_LGA:LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y` | **Placed.** Measures rotation and acceleration. |
| Processor digital bypass | 4 | **100 nF**, X7R ceramic | `Device:C` → `Capacitor_SMD:C_0603_1608Metric` | **Place.** One at each digital power pin, 19, 32, 48, and 64. |
| Processor digital bulk capacitor | 1 | **10 µF**, X7R, 16 volts suggested | `Device:C` → `Capacitor_SMD:C_0805_2012Metric` | **Place.** Helps keep the digital power rail steady. Select an ordering code that retains at least 4.7 µF at operating voltage. |
| Processor analog supply bypass | 1 each | **100 nF + 1 µF**, X7R | `Device:C` → `Capacitor_SMD:C_0603_1608Metric` | **Place.** Both from the analog supply to analog ground at the chip. An optional analog supply filter can be reviewed during layout. |
| Processor backup-supply and reset bypass | 2 | **100 nF**, X7R | `Device:C` → `Capacitor_SMD:C_0603_1608Metric` | **Place.** One at the backup supply, one at reset. Tie the processor's `VBAT` backup-supply pin to its 3.3-volt rail for this design. The four-cell pack is a separate circuit. |
| Processor internal-regulator capacitors | 2 | **2.2 µF**, low-resistance X7R ceramic | `Device:C` → `Capacitor_SMD:C_0805_2012Metric` | **Place.** One each from `VCAP_1` and `VCAP_2` to ground. Check the manufacturer's series-resistance requirement when selecting the part. |
| Sensor supply bypass | 1 each | **100 nF + 2.2 µF**, X7R, ±10% | `Device:C` → 0603 and 0805 respectively | **Place.** Both at the sensor core-supply pin 8. |
| Sensor logic-supply bypass | 1 | **10 nF**, X7R, ±10% | `Device:C` → `Capacitor_SMD:C_0603_1608Metric` | **Place.** At the sensor logic-supply pin 5. Connect sensor pin 7 to ground as specified by TDK. |
| Boot default resistors | 2 | **10 kΩ**, 1%, one per boot input | `Device:R` → `Resistor_SMD:R_0603_1608Metric` | **Place as a draft.** Pull `BOOT0` and `BOOT1` low, keeping the latter pin's other functions in mind. Reserve one optional jumper or button to raise `BOOT0` for bootloader entry. |

The processor support rows give **seven 100 nF capacitors** across digital power, analog power, backup supply, and reset. The sensor adds one more. The 2.2 µF total is **three**, including the two internal-regulator capacitors.

ST STM32F405/407 datasheet, 64-pin diagram and internal regulator (manufacturer reference, see source links below) · ST AN4488, sections 2.2 and 4.5 (manufacturer reference, see source links below) · TDK ICM-42688-P datasheet, sections 4.1–4.3 (manufacturer reference, see source links below)

### Power, programming, and external connections

| Part or function | Qty | Part number or value | KiCad symbol or footprint | Status and purpose |
|---|---:|---|---|---|
| Processor 3.3-volt regulator | 1 | Diodes Incorporated **AP2112K-3.3TRG1** | `Regulator_Linear:AP2112K-3.3` → `Package_TO_SOT_SMD:SOT-23-5` | **Candidate.** Drops the regulated 5-volt input to 3.3 volts for the processor. Confirm load and heat before ordering. |
| Dedicated sensor 3.3-volt regulator | 1 | Texas Instruments **TPS7A2033PDBVR** | `Regulator_Linear:TPS7A20xxxDBV` → `Package_TO_SOT_SMD:SOT-23-5` | **Candidate.** Feed from 5 volts and keep its 3.3-volt output on a separate named net from the processor rail. Quiet power helps keep noise out of motion measurements. |
| Regulator input/output capacitors | 4 | **4.7 µF**, X7R, 16 volts suggested | `Device:C` → `Capacitor_SMD:C_0805_2012Metric` | **Candidate.** One input and one output capacitor per regulator, in addition to chip-level bypassing. Verify each regulator's effective minimum after voltage derating. |
| USB-C (Universal Serial Bus Type-C) receptacle, J1 | 1 | Global Connector Technology **USB4105-GF-A** | Existing `Connector:USB_C_Receptacle_USB2.0_16P` → candidate `Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal` | **Symbol placed.** Confirm port height, board-edge placement, clearance, and the vendor drawing before assigning the footprint. |
| USB-C (Universal Serial Bus Type-C) pull-downs | 2 | **5.1 kΩ**, 1% | `Device:R` → `Resistor_SMD:R_0603_1608Metric` | **Place.** One from each configuration-channel pin to ground for a fixed 5-volt sink. Keep the two configuration-channel pins separate. |
| Data-line electrostatic protection | 1 | STMicroelectronics **USBLC6-2SC6** | `Power_Protection:USBLC6-2SC6` → `Package_TO_SOT_SMD:SOT-23-6` | **Candidate.** Place close to J1. Check the bus-power sensing and shield treatment against the device reference before wiring. |
| Serial Wire Debug connector | 1 | 10-pin, 1.27 mm reference header | `Connector:Conn_ARM_JTAG_SWD_10` → candidate `Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical` | **Place symbol.** Match the physical header and cable to the debugger. Bring out clock, data, reset, ground, and target voltage reference. |
| Processor clock | 1 crystal, 2 capacitor positions | **8 MHz** planning candidate. Crystal ordering code and load capacitor values open. | `Device:Crystal_GND24` for a four-pad candidate, plus `Device:C` | **Place placeholders.** Confirm firmware clock frequency and the crystal's load specification before choosing the footprint or capacitor values. |
| External regulated power inlet | 1 | **5 volts + ground** | `Connector_Generic:Conn_01x02`; plug and footprint open | **Place symbol.** Decide how this input and computer power are selected or isolated before joining the rails. Keep the four-cell battery off this inlet. |
| Receiver connection | 1 | **5 volts, ground, transmit, receive** | `Connector_Generic:Conn_01x04`; plug and footprint open | **Place symbol.** Choose one processor serial port. Match signal names and the wiring order to the actual receiver harness. |
| Motor-controller connection | 1 | **Four motor commands and ground**, optional telemetry or sensing lines | Generic connector e.g. `Connector_Generic:Conn_01x08` as a placeholder; pin count, plug, and footprint open | **Place placeholder.** Match the actual Hummingbird harness. Check which pin, if any, carries raw battery voltage before defining the interface. |
| Probe pads | 5 | **5-volt input, processor 3.3 volts, sensor 3.3 volts, ground, reset** | `Connector:TestPoint` → `TestPoint:TestPoint_Pad_D1.0mm` | **Place.** These pads make it easy to check power during the first bench test. |

**Resolve before layout or ordering.** Map the motion sensor's four-wire SPI (Serial Peripheral Interface) bus and interrupt, reserve one receiver serial port, and assign the four DShot (Digital Shot) motor outputs together on one processor port with timer and DMA (Direct Memory Access) resources verified in the firmware. Confirm the separate input power sources, battery voltage sensing divider and protection if fitted, exact harness, and mounting holes. The motor controller's 30.5 × 30.5 mm pattern is a mechanical reference. The flight-controller outline, hole clearance, and USB-C (Universal Serial Bus Type-C) position still need the frame. An external sensor clock, buzzer, status light, data logging, and an eye-command interface can be considered after the first bench bring-up.

[Diodes Incorporated AP2112 datasheet](https://www.diodes.com/assets/Datasheets/AP2112.pdf) · [Texas Instruments TPS7A2033PDBVR](https://www.ti.com/product/TPS7A20/part-details/TPS7A2033PDBVR) · [Connector drawing](https://gct.co/files/drawings/usb4105.pdf) · [ST electrostatic protection datasheet](https://www.st.com/resource/en/datasheet/usblc6-2.pdf) · [ST USB hardware guidance](https://www.st.com/resource/en/application_note/an4879-introduction-to-usb-hardware-and-pcb-guidelines-using-stm32-mcus-stmicroelectronics.pdf) · [ST Type-C guidance](https://www.st.com/resource/en/application_note/an5225-introduction-to-usb-typec-power-delivery-for-stm32-mcus-and-mpus-stmicroelectronics.pdf) · [Betaflight board design guide](https://betaflight.com/docs/development/manufacturer/manufacturer-design-guidelines)



Manufacturer references include [ST STM32F405](https://www.st.com/resource/en/datasheet/stm32f405rg.pdf), [ST hardware guidance AN4488](https://www.st.com/resource/en/application_note/an4488-getting-started-with-stm32f4xxxx-mcu-hardware-development-stmicroelectronics.pdf), and [TDK ICM-42688-P](https://invensense.tdk.com/products/motion-tracking/6-axis/icm-42688-p/).


## December 31 status indicator addition

Native draft: [LED revision](led-indicators-r1/FlightController.kicad_pro).

| References | Quantity | Selection | Footprint | Status |
| --- | ---: | --- | --- | --- |
| D1–D4 | 4 | Green light-emitting diode, exact ordering code open | `LED_SMD:LED_0805_2012Metric` candidate | Placed in draft; confirm forward voltage and night visibility |
| D5–D8 | 4 | Red light-emitting diode, exact ordering code open | Same 0805 candidate | Placed in draft; confirm forward voltage and night visibility |
| R5–R12 | 8 | 1 kΩ, one per diode, provisional | `Resistor_SMD:R_0603_1608Metric` | Series branches wired; final value depends on supply, driver drop and selected diode |
| Bank drivers and processor assignment | Open | Two color banks planned | Unassigned | Must verify output current and voltage; not connected to processor yet |

Calculation only, not a selected LED specification: at a hypothetical 3.3 V drive, 2.0 V forward drop and negligible driver drop, (3.3 - 2.0) / 1000 = 1.3 mA per branch, 5.2 mA per bank, 10.4 mA with both banks on. Exact red and green forward drops differ and must come from their datasheets. Firmware state thresholds and the requested red-when-landed behavior are deferred. Do not order board components from this draft yet.
