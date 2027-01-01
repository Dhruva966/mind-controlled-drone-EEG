# Raspberry Pi 4 and Xbox ground controller

The user owns a Raspberry Pi 4 Model B and Xbox controller. The holder task is deferred in Todoist. User confirmed USB Type-A to Type-C and Type-A to Micro-USB data cable types are owned. The exact Xbox connector and sufficient quantities still need checking. The user also owns an Anker Zolo A1684 power bank. Its wired 5 V / 3 A rating is verified; complete-system power testing is pending. A microSD card is needed.

## Selected prototype route

Xbox controller → USB data cable → Pi 4 → USB data cable → RadioMaster Ranger Nano 2.4 GHz ExpressLRS module → included T antenna → already-ordered RP1 V2 receiver → custom flight controller.

| Item | Quantity | Selection and status |
| --- | ---: | --- |
| Raspberry Pi 4 Model B | 1 | Owned |
| Xbox One controller | 1 | Owned; use the owned USB Type-A to Micro-B data cable |
| RadioMaster Ranger Nano 2.4 GHz ExpressLRS, FCC (Federal Communications Commission) variant | 1 | Prototype candidate. Buy module-only because receiver is already ordered. Manufacturer price checked $39.99 before shipping and tax. |
| T antenna | 1 | Included with module, verify delivered package |
| USB Type-A to Type-C data cable | 1 | Owned cable type. Pi host port to transmitter. Check length and data operation. |
| Xbox USB data cable | 1 | Both connector types reported owned. Choose Type-C or Micro-B after checking controller. Two Type-C cables are needed if controller uses Type-C. |
| Raspberry Pi 15W USB-C supply, US plug | On hold | Moved to Saved for Later; reuse the owned Anker for initial testing. |
| SanDisk High Endurance 32 GB SDSQQNR-032G-GN6IA | 1 needed | Selected candidate, $21.99 Amazon quote. Dedicated Pi boot card. Cart addition verified; no purchase submitted. |
| Anker Zolo A1684 power bank | 1 owned | Manufacturer specifies wired 5 V / 3 A. Combined load untested. Housing deferred in Todoist. |

[RadioMaster module](https://radiomasterrc.com/products/ranger-nano-2-4ghz-elrs-module) specifies the included antenna and 6–16.8 V external XT30 supply input. [Official Pi supply](https://www.raspberrypi.com/products/type-c-power-supply/) specifies 5.1 V and 3 A.

## Interface evidence and limits

[ELRS Joystick Control](https://github.com/kaack/elrs-joystick-control) is an experimental open-source gamepad-to-CRSF (Crossfire serial protocol) application with Raspberry Pi build support. Review and test the chosen version before using it. [SimuRC direct USB documentation](https://hsimracing.com/simurc-pro/tx-direct-usb/) reports Ranger Nano command input through its USB serial connection after changing module configuration. Its host application is Windows software. The documentation supports the module interface, while the proposed Pi software integration remains untested.

The USB route changes serial pin assignment and disables the backpack function. Record original configuration and verify exact hardware revision and firmware before changing it. Direct USB compatibility is community-reported. A successful link and correct channel values need verification with the delivered module. The USB route avoids directly connecting the Pi's pins to the module's bidirectional handset interface.

USB power at high radio output can be insufficient. Begin with low output and measure supply voltage/current and resets. An additional transmitter supply may be needed. Verify power isolation before connecting simultaneous supplies.

## Latency

Define the endpoint before measuring. Controller movement to receiver output differs from receiver output to a new motor command. Motor acceleration and aircraft motion add physical delay.

A 250 Hz radio rate gives a 4 ms packet interval by calculation, 1000 / 250. That interval alone is not the complete link delay. A 26-byte serial frame at 115200 bits per second with ten bits per byte takes about 2.26 ms. This is an illustrative packet length and serial configuration, to be checked in implementation. Controller sampling, software scheduling, radio airtime and receiver delivery add delay.

An initial engineering target of roughly 10–30 ms to receiver output is an assumption for a healthy wired prototype, not a measured result or upper bound. Linux scheduling and dropped radio packets can create longer outliers.

Measure physical input to receiver output using a common-timebase logic analyzer or oscilloscope, with an electrical controller trigger or instrumented input reference. Software timestamps at event receipt omit controller scanning delay. Record the median, 95th/99th percentiles, maximum and missed updates under load. Repeat with loss of controller, stopped bridge process, radio interruption and weak power. Verify stale commands cause the intended response. Keep propellers removed for this validation.

[ExpressLRS packet-rate information](https://www.expresslrs.org/info/signal-health/) explains rate and reception quality. [Community Pi 4/Ranger Nano example](https://thedevanaproject.com/2025/01/27/how-to-send-rc-commands-with-a-raspberry-pi-and-elrs-transmitter-module/) is supplementary prototype evidence.

## Later enclosure

Print a removable Xbox/Pi attachment after component selection. Check grip, buttons/triggers, USB ports, cable bends, mass, Pi cooling, transmitter cooling and antenna clearance. The task was updated with the owned Pi 4 model.

## Storage and laptop power

The Pi card stores the operating system and application data. Keep a separate printer card for convenient transport. Bambu P1S supports FAT32 (File Allocation Table 32) and recommends Class 10/U1 or faster. Other printers have their own capacity, filesystem and file-format limits. [Bambu guidance](https://wiki.bambulab.com/en/general/micro-sd-faq) and [Pi storage guidance](https://www.raspberrypi.com/documentation/computers/getting-started.html).

A laptop can host the bridge directly if its software supports the operating system. If using it only to power the Pi, verify that its port supplies the required 5 V current with the controller and transmitter attached. A laptop USB connection alone does not establish that power budget. The official Pi supply is the bench reference. Portable battery power remains to be selected after measurements.

December 31 procurement update. Official black US supply quoted $15.45 and Ranger Nano Amazon listing quoted $45.99. Exact transmitter FCC/US variant and USB power behavior require verification. All three additions to the existing Amazon cart are pending human verification. January 2 ordering task now covers all five accessories. Portable operation remains a goal; the selected official wall adapter alone does not provide untethered power.


## December 31 quantitative power review (supersedes earlier power-source status)

The owned Anker Zolo A1684 supplies 5 V / 3 A through USB-C, or 15 W at that voltage, per [manual page 3](https://salesforce-knowledge-download.s3.us-west-2.amazonaws.com/000021256/en_US/000021256.pdf). Do not use its advertised higher-voltage 30 W rating as the Pi's available power. Keep wireless phone charging off in the prototype. Official wall supply is on hold. SanDisk card is verified in the cart; transmitter cart addition remains unconfirmed. Existing housing task is deferred without a date; do not design or print it yet.

[Pi hardware documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) specifies 1.2 A total for USB peripherals on Pi 4. The Pi itself shares the bank's total 3 A input allowance but does not consume that peripheral-only 1.2 A allowance.

[Oscar Liang's Ranger review, Output Power Testing](https://oscarliang.com/radiomaster-ranger-micro-nano-expresslrs-module/) reports the following module-only Nano measurements at 7.4 V. These are one review sample, not manufacturer maximum ratings, USB measurements or measurements of our hardware.

| Radio setting (mW) | Measured input at 7.4 V (A) | Calculated input (W) | Equal-power estimate at 5 V (A) | Planning estimate with 25% added allowance (A) |
| ---: | ---: | ---: | ---: | ---: |
| 25 | 0.22 | 1.628 | 0.326 | 0.407 |
| 50 | 0.25 | 1.850 | 0.370 | 0.463 |
| 100 | 0.29 | 2.146 | 0.429 | 0.537 |
| 250 | 0.44 | 3.256 | 0.651 | 0.814 |
| 500 | 0.53 | 3.922 | 0.784 | 0.981 |
| 1000 | 0.60 | 4.440 | 0.888 | 1.110 |

Calculations: P = 7.4 * measured I; estimated USB I = P / 5. The 25% addition is an arbitrary engineering planning allowance, not measured regulator efficiency, a statistical confidence interval or a guaranteed upper bound. Different power paths, firmware, packet rates, fan states, temperature and startup peaks can change USB draw. At 100 mW, that planning estimate leaves 1.2 - 0.537 = 0.663 A for the controller and any other USB devices; at 1 W it leaves only 0.090 A. Controller demand remains unmeasured. Total bank load must also be measured.

For comparison, the same review's corrected production Ranger Micro sample measured 0.27 A at the 100 mW setting and 0.44 A at 1 W, versus full-size Ranger 0.30 A and 0.60 A (all at 7.4 V). Do not use the initial Micro sample, identified as anomalous by the reviewer. BetaFPV review current figures include the entire radio handset according to the author's comment and are excluded from module-only comparisons.

Decision: retain Nano as prototype candidate; start at fixed 25–100 mW, vibration disabled. Do not allow automatic power increases above the validated setting. Numerical evidence supports a low-power trial; high-power Pi USB operation is not approved. No defensible probability of success or manufacturer absolute maximum input current was found. The manufacturer [Nano manual](https://cdn.shopify.com/s/files/1/0609/8324/7079/files/Ranger_Nano.pdf?v=1736846376) specifies 6–16.8 V for XT30; this does not authorize applying higher voltage to USB.

Verify on the actual setup with antenna attached and propellers removed: measure USB current for controller and transmitter individually and combined, bank input current and voltage at Pi under startup, radio, fan and controller loads, low-voltage flags and USB resets, and correct receiver channel delivery. Validate at reduced bank charge too. Sustained readings alone do not establish startup/transient margin. Any separate transmitter supply requires power-path/backfeed review first.


## December 31 purchase and controller-current follow-up

Amazon history confirms user-placed Nano and microSD order, $74.94 total. Nano estimated January 7, card January 5–7. Exclude both from the January 2 purchase task; only charger and sheet remain deferred in the cart. Wall supply remains on hold. Exact Nano regional firmware still open.

Xbox One with Micro-USB confirmed by user. Secondary [nameplate report](https://www.overclock.net/threads/xbox-one-controller-battery-life-rabbit-hole.1665169/) states 5 V / 480 mA; this is not an independent operating-current measurement or verification of the user's exact hardware revision. Use 500 mA provisionally for the controller's USB allocation, with no headset or battery charging and vibration initially disabled. Combined with Nano's equal-power 100 mW estimate plus arbitrary 25% allowance, 0.500 + 0.537 = 1.037 A, leaving 0.163 A below Pi's 1.2 A accessory limit. At 250 mW, 0.500 + 0.814 = 1.314 A, exceeding that allowance. These are planning calculations; controller peak draw, USB power-path behavior and total bank load still need measurement.
