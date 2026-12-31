# Hardware and bill of materials

Status checked December 31, 2026. Amounts are US dollars. Ordered means a purchase confirmation exists. Received and physically verified will be recorded after inspection. Quantities refer to this drone unless described as shared Mallowmask equipment.

## Ordered flight hardware

| Part and supplier | Quantity | Each | Extended | Function | Confidence and next verification |
| --- | ---: | ---: | ---: | --- | --- |
| [Flash Hobby King 2207.5 2500Kv](https://www.racedayquads.com/products/flash-hobby-king-2207-5-2500kv-motor) | 4 | $19.49 | $77.96 | Propulsion motors, selected for a four-cell pack | Variant identified. Verify mounting pattern and screw engagement on actual motors. Motor/propeller current and temperature remain unmeasured. Crash damage can require replacement. |
| [Hummingbird 305 80A four-in-one ESC (electronic speed controller)](https://www.racedayquads.com/products/hummingbird-305-4in1-esc-80a-3-8s-am32-30x30-built-for-durability-reliability) | 1 | $69.99 | $69.99 | Powers four brushless motors | Electrical interface and delivered board revision require inspection. Advertised current rating alone does not establish sustained performance in this frame. |
| [RadioMaster RP1 V2 2.4 GHz ExpressLRS receiver](https://www.racedayquads.com/products/radiomaster-rp1-v2-2-4ghz-elrs-nano-receiver) | 1 | $24.99 | $24.99 | Receives ground control commands | Receiver identified. Ground transmitter/bridge selection, firmware binding and signal-loss tests remain open. |
| [Gaoneng GNB13004S120S four-cell 1300 milliamp-hour pack, XT60](https://www.racedayquads.com/products/gaoneng-gnb-14-8v-4s-1300mah-120c-lipo-battery-xt60) | 1 | $28.99 | $28.99 | Flight power, 14.8 V nominal and 16.8 V fully charged | Check condition, dimensions, balance and retention after receipt. Actual loaded voltage and runtime remain unmeasured. |
| [HQ Prop V1S 5 × 4.3 × 3, pink four-pack](https://www.racedayquads.com/products/hq-v1s-5x4-3x3-5-prop-choose-your-color?variant=47786368915) | 2 packs | $4.99 | $9.98 | Eight propellers, one operating set and one spare set | Exact selected model. Check hub fit and clearance. Propellers are replaceable crash items. |

The confirmed purchase totals $211.91 merchandise, $20.68 shipping and $21.71 estimated tax, for $254.30 paid. Delivery and any shipping refund remain pending. Private order numbers, addresses, payment information and confirmation screenshots stay outside this repository.

## Scheduled Amazon purchase

A one-time local task is scheduled for January 2, 2027. Purchase is authorized subject to checking for duplicates and delivery January 4 or later. Laptop access and any human verification can block execution.

| Item | Quantity | Last checked price | Status and purpose |
| --- | ---: | ---: | --- |
| [SkyRC B6neo balance charger, blue/red](https://www.amazon.com/dp/B0CCT2WGNS) | 1 | $42.99 | In cart. Charges/balances the four-cell flight battery. Check existing compatible wall adapter and battery connection before adding accessories. |
| [UXELY plain FR4 (flame-retardant grade 4) glass-epoxy sheet, 300 × 170 × 1 mm](https://www.amazon.com/dp/B08P5QNQ1T) | 1 | $8.40 | In cart. Trial rigid spacers/reinforcement. Seller thermal-conductivity data is missing. Heat protection under motor load remains unverified. |

Combined merchandise is $51.39 before tax. The last checked arrival estimate was January 2, which is earlier than the requested window.

## Available or check makerspace first

Dhruva authorizes use of the available Mallowmask parts without a separate-spares distinction.

| Item | Quantity basis | Use or verification |
| --- | --- | --- |
| Arduino Nano 33 BLE (Bluetooth Low Energy) | Available board | Bench motion-sensor and tilt experiments |
| Arduino Nano ESP32 | Available board | Communications prototype |
| ProtoCentral ADS1292R breakout, leads and recordings | Available kit | Ground-side eye-signal experiments. Flight-command reliability remains unverified. |
| Multimeter, bench supply, soldering equipment, breadboard, headers and signal wire | Shared tools/stock | Bench checks and assembly. Verify wire gauge and load suitability for power circuits. |
| #8-32 VEX structural screws, nuts and washers | User has access. Count and length open | Check UCLA stock and actual frame fit before purchasing. |
| Motor screws and propeller nuts | Inspect delivered kits first | Four motors have up to four M3 threaded mounting holes each. Measure required engagement. Structural #8-32 screws serve separate joints. |
| Stack fasteners and electrical insulating spacers | Mounting quantity/length pending board stack | Check UCLA makerspace first, then reconcile exact dimensions and stock. |

[Historical Hypnos inventory](https://github.com/gandhiaayush/hypnos/blob/main/hardware/review/PURCHASED-PARTS.md) is a source reference with historical dates. [Samueli Makerspace](https://samueli.ucla.edu/makerspace/) publishes equipment and free Engineering student access. Its page does not promise particular screw, nut, washer or material stock. All fastener purchases are on hold pending that check.

## Deferred and unresolved

| Item | Status | Release condition |
| --- | --- | --- |
| RadioMaster Pocket and its two 18650 cells | On hold, excluded from the flight-hardware order | User prefers Xbox controller through a computer |
| Separate ExpressLRS transmitter and computer bridge | Selection open | Verify electrical interface, firmware, power and stale-command handling together |
| Raspberry Pi 4 Model B and Xbox controller | User confirmed owned December 31 | Reuse both. Xbox connector, existing storage and supply remain unconfirmed. |
| Two battery straps and grip pad | On hold | Check existing stock, any included strap, slot width, wrap and buckle clearance |
| Motor thermal spacers | Test candidate | Measure temperatures, bolt fit, load and propeller clearance before selecting final thickness |
| 5 V regulator/power board | On hold | Load budget, input protection and thermal review. [Pololu D24V22F5](https://www.pololu.com/product/2858) remains a candidate. |
| Custom flight-controller board and components | Deferred | Finish schematic, firmware pin map, footprint review, board fit, manufacturing quote and assembly plan |

The custom board's full draft component list is in [Flight-controller parts](flight-controller/PARTS-DRAFT.md). Its quantities and candidate values require a wired schematic and manufacturer review before ordering.

## Portable Xbox controller assembly

The user wants a future screw-fastened holder that combines the Xbox controller, Raspberry Pi and transmitter into one portable assembly. Connect the Xbox controller by a USB data cable to a host port on the Pi. The Pi translates inputs and drives a separate ExpressLRS transmitter through a verified command interface. The antenna attaches to the transmitter. The drone carries the already-ordered receiver.

Additional ground-side items to select are the Pi, storage if required, USB data cable, transmitter/interface hardware, antenna if omitted from the module package, and power for both Pi and transmitter. The exact Xbox controller model and its connector are unverified. A USB connector on a transmitter can serve flashing or configuration only, so computer command support must be checked before purchase.

Holder design is deferred until the hardware is selected and measured. Check grip comfort, total mass, cable strain relief, trigger/button access, Pi cooling, antenna clearance and radio placement. Record the transmitter's supply requirements and retain the power cable mechanically.

[Pi 4 transmitter prototype parts and latency test](ground-controller/README.md) records the selected candidate and its limits.

## Owned cables and remaining Pi accessories

User confirmed both USB Type-A to Type-C and Type-A to Micro-USB cable types are owned. Check actual data operation and counts. A microSD card and suitable Pi power source are still needed. The Pi boot card should remain dedicated during use. A separate printer transfer card is convenient if one is missing. Purchases remain unsubmitted.
