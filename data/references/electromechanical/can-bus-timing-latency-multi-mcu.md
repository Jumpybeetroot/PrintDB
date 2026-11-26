---
id: references/electromechanical/can-bus-timing-latency-multi-mcu
schema_version: 1
record_type: reference
domain: electromechanical
title: CAN Bus Timing & Latency for Multi-MCU Printers — Bit Timing, Bus Length, Termination, Frame Rate, Arbitration and Klipper/Kalico Clock Sync & Homing
summary: CAN bit segmentation and sample point, the propagation-delay budget that ties bus length to bit rate, 120 ohm termination, base-frame length with bit stuffing and the resulting frame rate at 1 Mbit/s, arbitration blocking latency, and how Klipper/Kalico carries its byte stream over CAN, synchronises MCU clocks and bounds homing/probing trigger latency across MCUs.
tags:
  - can-bus
  - canbus
  - bit-timing
  - termination
  - latency
  - arbitration
  - multi-mcu
  - clock-sync
  - homing
  - toolhead-board
  - kalico
verification: datasheet
used_by:
  - kalico
  - printsim
variables:
  - symbol: "f_{\\text{bit}}, t_{\\text{bit}}"
    unit: bit/s, s
    description: Nominal bit rate and bit time
  - symbol: "t_q, N_q, N_{\\text{TS1}}, N_{\\text{TS2}}"
    unit: s, count, count, count
    description: Time quantum, quanta per bit, quanta before the sample point (propagation plus phase segment 1) and after it (phase segment 2), excluding the one-quantum sync segment
  - symbol: "SP"
    unit: ratio
    description: Sample point as a fraction of the bit time
  - symbol: "L, t_{\\text{cable}}"
    unit: m, s/m
    description: Bus length between the two most distant nodes and one-way propagation delay per metre of cable
  - symbol: "t_{\\text{drv}}, t_{\\text{rcv}}, t_{\\text{ctrl}}"
    unit: s
    description: Transceiver driver delay, transceiver receiver delay and CAN controller delay
  - symbol: "n"
    unit: count
    description: Data bytes in a frame (0 to 8 for classic CAN)
  - symbol: "N_{\\text{frame}}"
    unit: bit
    description: Bits on the wire per frame including stuff bits and interframe space
  - symbol: "T_{\\text{trsync}}"
    unit: s
    description: Kalico trigger-synchronisation timeout during homing and probing
  - symbol: "v_h"
    unit: mm/s
    description: Homing or probing speed
constants:
  can_termination_resistor_ohm: 120
  can_terminated_bus_dc_resistance_ohm: 60
  iso11898_max_bus_length_1mbit_mm: 40000
  iso11898_max_stub_length_1mbit_mm: 300
  twisted_pair_propagation_delay_ns_per_m: 5
  can_transceiver_delay_min_s: 1.0e-7
  can_transceiver_delay_max_s: 2.5e-7
  can_controller_delay_min_s: 5.0e-8
  can_controller_delay_max_s: 7.5e-8
  can_base_frame_8byte_bits_unstuffed_count: 108
  can_base_frame_8byte_bits_max_stuffed_count: 132
  can_interframe_space_bits_count: 3
  kalico_canbus_frequency_default_hz: 1000000
  kalico_can_sample_point_target_pct: 87.5
  kalico_can_frame_time_typ_s: 0.00012
  kalico_recommended_txqueuelen_count: 128
  kalico_multi_mcu_trsync_timeout_default_s: 0.025
  kalico_single_mcu_trsync_timeout_default_s: 0.25
  kalico_homing_round_trip_max_s: 0.010
  kalico_clock_query_interval_s: 0.9839
related_ids:
  - components/boards/btt-ebb36-v1-2
  - components/boards/btt-ebb42-v1-2
  - components/boards/btt-octopus-pro-v1-1-h723
  - components/boards/btt-kraken
  - components/sensors/cartographer-3d-v3
  - references/kinematics/klipper-step-generation-compression
  - references/electromechanical/bed-probe-sensor-physics
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
sources:
  - type: paper
    title: Corrigan, Controller Area Network Physical Layer Requirements, TI Application Report SLLA270 (January 2008)
    url: https://www.ti.com/lit/an/slla270/slla270.pdf
    accessed: "2026-11-26"
    notes: ISO 11898 figures of 1 Mbps at 40 m, 30 nodes, 0.3 m stubs, 120 ohm cable terminated with 120 ohm at both ends; Table 1 length versus rate (40 m/1 Mbps, 100 m/0.5, 200 m/0.25, 500 m/0.1, 1000 m/0.05); 5 ns/m twisted-pair delay; delay budget of controller 50-75 ns, transceiver 100-250 ns, cable 5 ns/m summed down and back (618 ns example with isolators over 10 m); four bit segments with the value sampled after PHASE_SEG1, sample point typically 75 %.
  - type: paper
    title: CAN bus (Wikipedia)
    url: https://en.wikipedia.org/wiki/CAN_bus
    accessed: "2026-11-26"
    notes: Base frame fields (SOF 1, identifier 11, RTR 1, IDE 1, r0 1, DLC 4, data 0-64, CRC 15, delimiters, ACK, EOF 7; interframe space 3); stuff bit after five equal bits; frame size 8n + 44 before stuffing and at most 132 bits for n = 8; dominant bit wins, lowest identifier has highest priority; bit divided into quanta over sync, propagation, phase 1 and phase 2 segments.
  - type: github
    title: Kalico docs/CANBUS.md
    url: https://github.com/KalicoCrew/kalico/blob/main/docs/CANBUS.md
    accessed: "2026-11-26"
    notes: Two 120 ohm terminators and about 60 ohm measured between CANH and CANL; host interface at bitrate 1000000 with txqueuelen 128; bridge-mode MCU is not on the bus but shares its bandwidth, and 1 Mbit/s may not suffice for SHAPER_CALIBRATE with XY steppers and accelerometer on one interface.
  - type: github
    title: Kalico docs/CANBUS_protocol.md (and docs/Protocol.md for the block size)
    url: https://github.com/KalicoCrew/kalico/blob/main/docs/CANBUS_protocol.md
    accessed: "2026-11-26"
    notes: CAN 2.0A frames only (8 data bytes, 11-bit id); ids canbus_nodeid*2+256 host to MCU and +1 MCU to host; admin ids 0x3f0/0x3f1; payload is an unaligned byte stream of MCU protocol message blocks, which Protocol.md limits to 64 bytes.
  - type: github
    title: Kalico docs/CANBUS_Troubleshooting.md
    url: https://github.com/KalicoCrew/kalico/blob/main/docs/CANBUS_Troubleshooting.md
    accessed: "2026-11-26"
    notes: A packet takes around 120 us at 1 Mbit/s and a 128-packet queue 15-20 ms to drain; up to 192 unacknowledged bytes (about 25 queue slots) per MCU; bytes_invalid indicates reordered messages from kernel or adapter firmware, not wiring; first MCU is assigned id 0x108; twisted CANH/CANL wiring.
  - type: github
    title: Kalico docs/Multi_MCU_Homing.md and [danger_options] in docs/Config_Reference.md
    url: https://github.com/KalicoCrew/kalico/blob/main/docs/Multi_MCU_Homing.md
    accessed: "2026-11-26"
    notes: Status messages exchanged and checked within 25 ms; overshoot up to speed times 0.025 s (0.250 mm at 10 mm/s), detected and accounted for; round-trip time must be consistently below 10 ms; "Communication timeout during homing"; multi_mcu_trsync_timeout default 0.025 s, single_mcu_trsync_timeout default 0.25 s.
  - type: github
    title: Kalico klippy/clocksync.py and klippy/mcu.py (MCU_trsync, TriggerDispatch)
    url: https://github.com/KalicoCrew/kalico/blob/main/klippy/clocksync.py
    accessed: "2026-11-26"
    notes: Clock queried every 0.9839 s; decayed linear regression (DECAY 1/30) of MCU clock against host send time; minimum half round-trip tracking; samples beyond 5 sigma and 500 us rejected; secondary MCUs frequency-adjusted to the primary with sync points at least 4 s ahead. mcu.py - trsync report interval 0.3 of the timeout, minimum extension 0.8 of the report interval.
  - type: github
    title: Kalico src/stm32/fdcan.c and src/stm32/can.c (compute_btr)
    url: https://github.com/KalicoCrew/kalico/blob/main/src/stm32/fdcan.c
    accessed: "2026-11-26"
    notes: Quanta per bit searched from 18 down to 10 for an exact divisor of clock ticks per bit; time_seg2 = qs/8, time_seg1 = qs - 1 - time_seg2, sjw = 2; comment gives the ideal sample point as 87.5 % of the bit time.
updated: "2026-11-26"
---

## Overview

A toolhead board on CAN replaces a wiring loom with a power pair and one twisted signal pair, but it puts a shared, half-duplex, 1 Mbit/s bus between the host and the MCU that reads the probe and drives the extruder. Three things follow from the physics of the bus: the bit rate limits its length, a frame takes a fixed minimum time on the wire, and a pending frame can be blocked by one already in progress. Klipper/Kalico is tolerant of that latency for motion because every step is scheduled in advance against a synchronised MCU clock; the exception is homing and probing, where a trigger on one MCU must stop steppers on another.

## Governing Equations

### 1. Bit Timing
Each bit is divided into $N_q$ time quanta: one sync quantum, $N_{\text{TS1}}$ quanta of propagation and phase segment 1, and $N_{\text{TS2}}$ quanta of phase segment 2. The bus level is sampled at the end of segment 1:
$$
t_{\text{bit}} = \frac{1}{f_{\text{bit}}} = N_q\,t_q, \qquad N_q = 1 + N_{\text{TS1}} + N_{\text{TS2}}, \qquad SP = \frac{1 + N_{\text{TS1}}}{N_q}
$$
Receivers resynchronise on edges by lengthening segment 1 or shortening segment 2 by up to the sync jump width. Kalico's STM32 drivers choose the largest $N_q$ from 18 down to 10 that divides the clock ticks per bit exactly, then set $N_{\text{TS2}} = \lfloor N_q/8 \rfloor$ and a jump width of 2 quanta, aiming at $SP = 87.5\,\%$.

### 2. Bus Length versus Bit Rate
Arbitration and the ACK slot require every node to see every other node's bit before it samples, so the round trip between the two most distant nodes must fit inside the bit before the sample point (budget form of the cited application report, without isolators):
$$
t_{\text{loop}} = 2\,(t_{\text{drv}} + t_{\text{rcv}}) + t_{\text{ctrl}} + 2\,L\,t_{\text{cable}} \;<\; SP \cdot t_{\text{bit}}
$$
ISO 11898 rates 1 Mbit/s at 40 m. For buses over 100 m the conservative rule is
$$
f_{\text{bit}}\,[\text{Mbit/s}] \times L\,[\text{m}] \le 50
$$

### 3. Termination and Stubs
The line is a 120 Ω twisted pair terminated with 120 Ω at each end, so the DC resistance between CANH and CANL of an unpowered bus is
$$
R_{\text{bus}} = \frac{120\ \Omega}{2} = 60\ \Omega
$$
An unterminated stub should be shorter than one third of the critical length at which its round-trip delay equals the driver transition time $t_t$:
$$
L_{\text{stub}} \le \frac{1}{3}\,\frac{t_t}{2\,t_{\text{cable}}}
$$

### 4. Frame Length and Frame Rate
A base-format (11-bit identifier) data frame with $n$ data bytes has $8n + 44$ bits. Stuff bits (one after every five equal bits, over the 34 control and CRC bits plus data) and the 3-bit interframe space give
$$
8n + 47 \;\le\; N_{\text{frame}} \;\le\; 8n + 47 + \left\lfloor \frac{34 + 8n - 1}{4} \right\rfloor, \qquad t_{\text{frame}} = \frac{N_{\text{frame}}}{f_{\text{bit}}}
$$
The saturated frame rate is $f_{\text{bit}}/N_{\text{frame}}$ and bus load is the fraction of time frames occupy, $\sum_i r_i\,t_{\text{frame},i}$ for frame rates $r_i$.

### 5. Arbitration Latency
Arbitration is bitwise on the identifier: a dominant (0) bit overrides a recessive (1) bit, so the lowest identifier wins and the loser retries after the frame. A frame in progress is never pre-empted, so the wait before a queued frame of a given priority starts is bounded by (derivation)
$$
t_{\text{wait}} \le t_{\text{frame,max}} + \sum_{\text{higher priority}} N_k\,t_{\text{frame},k}
$$
where $N_k$ is the number of higher-priority frames queued in the meantime. Queueing inside each transmitter adds to this: the Kalico documentation's concern is the host transmit queue, which can hold many more frame-times than one lost arbitration.

### 6. Klipper/Kalico over CAN
Kalico uses only base-format frames with up to 8 data bytes. Host-to-MCU traffic uses identifier $2\,\text{nodeid} + 256$ and the reply direction $2\,\text{nodeid} + 257$; the frame payloads are concatenated into the ordinary MCU byte stream, whose message blocks are at most 64 bytes. A block therefore spans up to 8 frames, and the host keeps at most 192 bytes (24 frames) unacknowledged per MCU.

Clock synchronisation does not depend on frame latency being small, only on its minimum being stable: the host queries each MCU clock every 0.9839 s, fits clock against host send time with an exponentially decayed linear regression, rejects outliers, and offsets by the smallest half round-trip observed. Secondary MCUs are given an adjusted frequency so their clock maps onto the primary MCU's print time.

### 7. Multi-MCU Homing and Probing
When the endstop or probe is on a different MCU from the steppers, each MCU must receive periodic status from the others or it stops with a communication timeout. The steppers can therefore keep moving for at most $T_{\text{trsync}}$ after the trigger:
$$
\Delta x_{\text{overshoot}} \le v_h\,T_{\text{trsync}}, \qquad T_{\text{trsync}} = 25\ \text{ms (default, multi-MCU)}
$$
Status reports are scheduled every $0.3\,T_{\text{trsync}}$. The overshoot is measured and removed from the reported position; it is a mechanical travel allowance, not a position error.

## Assumptions & Valid Domain

- Classic CAN (CAN 2.0A) only. CAN FD's faster data phase and 64-byte payload are not used by Kalico and are not covered.
- The delay figures in §2 are the application report's typical ranges; an actual transceiver's loop delay comes from its datasheet. Isolators add their own delay to each direction.
- The 5 ns/m, 40 m and 0.3 m figures are for 120 Ω twisted pair. Printer umbilicals are a few metres at most, so bus length is not the constraint; termination, twist and connector integrity are.
- §4 gives wire time only. The USB-to-CAN adapter, Linux queueing and MCU interrupt latency add to the end-to-end round trip and are what the 10 ms homing requirement is about.
- A Klipper "USB to CAN bridge" MCU is not itself on the bus but shares its bandwidth; the Kalico documentation warns that 1 Mbit/s may not carry a `SHAPER_CALIBRATE` run with both XY steppers and the accelerometer on one interface.
- Kalico-specific values (`[danger_options]` timeouts, source constants) were read from Kalico; mainline Klipper was not checked for this reference.

## Simulation Notes (`printsim` / `kalico`)

- Motion timing is unaffected by CAN latency as long as commands arrive before their scheduled clock; latency matters for closed-loop exchanges: homing, probing, and any host-side feedback loop.
- Budget probing travel as $v_h \times 25\ \text{ms}$ beyond the trigger point and check it against probe over-travel and nozzle-to-bed clearance. Lower `multi_mcu_trsync_timeout` shrinks the allowance but raises the chance of a "Communication timeout during homing" on a busy bus.
- Keep `txqueuelen` at 128: the queue drains in about 15–20 ms, and a much deeper queue lets stale data delay retransmits.
- An incrementing `bytes_invalid` counter indicates reordered frames from adapter firmware or kernel drivers, not a wiring fault.
- Host-to-MCU identifiers are even and each node's reply identifier is one higher, so a command to a node wins arbitration against that node's own replies, and lower node ids outrank higher ones.

## Worked Example

`components/boards/btt-ebb36-v1-2` toolhead board on a 1 Mbit/s bus hosted by `components/boards/btt-octopus-pro-v1-1-h723` in bridge mode, with the probe on the toolhead MCU and the Z steppers on the mainboard.

- Bit timing for an assumed 48 MHz CAN clock: 48 clocks per bit, $N_q = 16$, prescaler 3, $N_{\text{TS2}} = 2$, $N_{\text{TS1}} = 13$, $SP = 14/16 = 87.5\,\%$, $t_q = 62.5\ \text{ns}$, jump width 125 ns. With 40 MHz the same algorithm gives $N_q = 10$, $SP = 90\,\%$.
- Delay budget for an assumed 2 m umbilical with 100 ns driver, 100 ns receiver and 50 ns controller delay: $2 \times 200 + 50 + 2 \times 2 \times 5 = 470\ \text{ns}$ against $0.875 \times 1000 = 875\ \text{ns}$. The same figures reach 875 ns at $L = (875 - 450)/10 = 42.5\ \text{m}$, consistent with the 40 m rating.
- Full 8-byte frame: $64 + 44 = 108$ bits unstuffed plus 3 interframe bits = 111 µs, up to $132 + 3 = 135$ µs fully stuffed; Kalico's "around 120 µs" lies between. Saturated rate 7407–9009 frames/s, i.e. 59–72 kB/s of payload.
- A 64-byte message block takes 8 frames, 0.89–1.08 ms; the 192-byte window is 24 frames, 2.7–3.2 ms; a full 128-frame transmit queue drains in 14.2–17.3 ms, in line with the documented 15–20 ms.
- Worst-case blocking of a newly queued frame by one frame already on the wire: 135 µs.
- First assigned node: identifiers $2 \times 4 + 256 = \text{0x108}$ (commands) and 0x109 (replies); the next node uses 0x10a/0x10b.
- Probing at 5 mm/s allows up to $5 \times 0.025 = 0.125\ \text{mm}$ of travel after the trigger, 10 mm/s allows 0.25 mm and 25 mm/s 0.625 mm. Status reports go out every $0.3 \times 25 = 7.5\ \text{ms}$, the same order as the documented requirement that the round trip stay under 10 ms.
- Stub limit for a 50 ns transition time: critical length $50/(2 \times 5) = 5\ \text{m}$, stub $\le 1.67\ \text{m}$; ISO 11898's recommendation at 1 Mbit/s is 0.3 m.
