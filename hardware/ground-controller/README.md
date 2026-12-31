# Raspberry Pi 4 and Xbox ground controller

The user owns a Raspberry Pi 4 Model B and Xbox controller. The holder task is deferred in Todoist. User confirmed USB Type-A to Type-C and Type-A to Micro-USB data cable types are owned. The exact Xbox connector and sufficient quantities still need checking. A microSD card and power supply are needed.

## Selected prototype route

Xbox controller → USB data cable → Pi 4 → USB data cable → RadioMaster Ranger Nano 2.4 GHz ExpressLRS module → included T antenna → already-ordered RP1 V2 receiver → custom flight controller.

| Item | Quantity | Selection and status |
| --- | ---: | --- |
| Raspberry Pi 4 Model B | 1 | Owned |
| Xbox controller | 1 | Owned, connector to confirm |
| RadioMaster Ranger Nano 2.4 GHz ExpressLRS, FCC (Federal Communications Commission) variant | 1 | Prototype candidate. Buy module-only because receiver is already ordered. Manufacturer price checked $39.99 before shipping and tax. |
| T antenna | 1 | Included with module, verify delivered package |
| USB Type-A to Type-C data cable | 1 | Owned cable type. Pi host port to transmitter. Check length and data operation. |
| Xbox USB data cable | 1 | Both connector types reported owned. Choose Type-C or Micro-B after checking controller. Two Type-C cables are needed if controller uses Type-C. |
| Raspberry Pi 15W USB-C supply, US plug | 1 needed | Official output 5.1 V, 3 A. Bench power candidate. Shared USB load must be tested. |
| SanDisk High Endurance 32 GB SDSQQNR-032G-GN6IA | 1 needed | Selected candidate, $21.99 Amazon quote. Dedicated Pi boot card. Cart addition unconfirmed. |
| Portable power and mounting hardware | Selection pending | Check Pi, controller and transmitter draw together, then size battery and holder |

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
