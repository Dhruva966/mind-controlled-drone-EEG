# Raised hinge R4 independent fit review

The digital controller comes out in one straight slide. Fully remove the two player-left latch screws, leave the nuts, hinge pin, cotter and Raspberry Pi in place, open the door 120°, then slide the upright controller toward the player and 35° to the player's left. Reverse this motion to reinstall. Moving straight toward the player catches the open door after about 56.5 mm (2.22 in).

![Controller removal in plan view](One-move%20removal.png)

## What the screenshots show

The right-hand shoe in the rear-view screenshot is the player's left shoe. The old model cut the outside of that shoe flat to make room for a Pi connector. Its cut face ended at Y −5.10 mm (−0.201 in), while the opposite shoe reached Y +3.00 mm (+0.118 in). Both old shoes cleared the neutral digital shell, but their differing projections and small gaps are visible. The screenshots alone cannot establish shell penetration or finger comfort.

| Shoe measurement | Prior Hinged R3, Fusion v7 | Raised hinge R4 |
|---|---|---|
| Shoe center positions | X ±41 mm (±1.61 in), Z 47 mm (1.85 in) | X ±33 mm (±1.30 in), Z 71 mm (2.80 in) |
| Shell to back of shoe at center, measured along the rearward axis, player left / right | 4.07 / 12.88 mm (0.160 / 0.507 in) | 4.40 / 4.40 mm (0.173 / 0.173 in) |
| Shortest hard-surface gap anywhere in the shoe zones, player left / right | 0.65 / 0.47 mm (0.026 / 0.018 in) | 1.27 / 1.17 mm (0.050 / 0.046 in) |

R4 raises each shoe by 24 mm (0.945 in) and moves it inward by 8 mm (0.315 in). Its rounded shoe face measures 14 × 8 mm (0.551 × 0.315 in). Each center allows 1.80 mm (0.071 in) for a compliant pad, measured rearward, and the hard shoe adds 2.60 mm (0.102 in). The shortest gap is smaller because the shell slopes. An intermediate R4 brace intersected the reference shell. Moving the brace toward the inside edge of the shoe corrected that in the reviewed exports.

## Motion and hardware

| Check | Measured result |
|---|---|
| Door opening with the controller seated | 1,501 poses from 0° to 120°. Minimum door-to-controller distance 0.299 mm (0.0118 in), with a conservative between-sample lower bound of 0.277 mm (0.0109 in). |
| Door to stationary plastic | 0.300 mm (0.0118 in) minimum at the closed left latch. The previously tight upper hinge transition has 0.400 mm (0.0157 in) at the former pinch location during opening. |
| Door to hardware and electronics | Minimum to the pin inside the hinge 0.188 mm (0.0074 in), to the cotter 4.54 mm (0.179 in), and to the Pi 0.919 mm (0.0362 in). The between-sample lower bound for moving door to all stationary hardware and plastic is 0.135 mm (0.0053 in). |
| Controller withdrawal | 940 poses. Tested 70 mm (2.76 in) left and 100 mm (3.94 in) forward, total 122.1 mm (4.81 in), without lifting or tilting. Minimum 0.915 mm (0.0360 in) at the lower left latch area when seated. Between-sample lower bound 0.903 mm (0.0355 in). At the final position 47.25 mm (1.86 in) separates controller and fixture. |
| Fastener and tool access | Both #8-32 latch bores are 4.35 mm (0.171 in). A straight 12.7 mm (0.500 in) driver envelope clears the Pi by 2.49 mm (0.098 in) above and 5.13 mm (0.202 in) below. Regular hex nut models 8.73 mm (0.344 in) across flats fit their access direction. |
| Hinge service | With the cotter removed, the 3 × 30 mm (0.118 × 1.181 in) headed pin extracts upward 35 mm (1.38 in). Minimum modeled clearance during extraction is 0.11 mm (0.0043 in). A straight 1.0 mm (0.039 in) cotter-shank gauge enters the 1.1 mm (0.043 in) cross-hole. Real split legs need straightening before removal. |

The two printed halves have zero measured overlapping volume at rest. The modeled latch screws, nuts, hinge pin and cotter also have zero positive overlapping volume with each printed half at rest. The right-hand upper hardware remains closer to the hand than on the left. The cotter clears the neutral right bumper by 4.30 mm (0.169 in) and right trigger by 7.69 mm (0.303 in).

## Controls, plugs and the physical test

A centered 18 mm (0.709 in) button-access gauge clears the fork by 0.78 mm (0.031 in). A 20 mm (0.787 in) gauge grazes it. The controller's 16 mm (0.630 in) open USB (Universal Serial Bus) access window clears front and rear plastic by 7.14 and 8.79 mm (0.281 and 0.346 in). These checks use geometric gauges. Different plug grips, hands and cable bends need a trial.

The Pi memory-card exit gauge measures 14 × 3 × 22.5 mm (0.551 × 0.118 × 0.886 in) and clears the door and rear by 7.23 and 5.31 mm (0.285 and 0.209 in). A 30 mm (1.18 in) straight USB/network-plug approach clears the door and rear by 3.91 and 7.66 mm (0.154 and 0.302 in). A 10 × 6 mm (0.394 × 0.236 in) example micro-HDMI (High-Definition Multimedia Interface) plug approach clears the rear by 7.51 mm (0.296 in). The closest modeled bare-board-to-controller surface gap is 9.49 mm (0.374 in). Pi mounting seats intentionally touch the board.

These are nominal rigid-body checks against a 16-piece graphics reference scaled to 152.9 mm (6.02 in) wide. Its height differs from the general reference by 6.27 mm (0.247 in). Real grip geometry, pad compression, print variation and moving shoulder controls may consume the measured gaps. With the real controller, first check both unpadded hard shoes for rubbing, then add pads and close the latch gently. Fully operate both triggers and bumpers with fingers in a normal grip, insert the actual cable and card, and swing and withdraw the controller before tightening. Check the cotter ends for skin contact and check that pads retain the controller without flexing its case. The motion review provides no load, fatigue or drop rating.

[Exact reviewed files and transformations](Reviewed%20files%20and%20trajectory.json) · [Door sweep](Door%20rotation.csv) · [Withdrawal sweep](Controller%20withdrawal.csv)
