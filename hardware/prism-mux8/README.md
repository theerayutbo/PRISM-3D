# PRISM-MUX8 — TDM receiver architecture (design specification)
**Selected architecture:** Time-division multiplexing with one STEMlab 125-14 and a stationary specimen; six RX channels are measured sequentially, not simultaneously. No fabricated PCB, live instrument code, or hardware validation yet.

## Signal routing
- RX1–RX6 → six single-ended inputs of an 8:1 analog multiplexer → optional characterized buffer → RP IN1.
- RP IN2 ← calibrated TX-current shunt/reference through its suitable measurement interface (simultaneous with selected RX).
- RP OUT1 → suitable external current-limited TX driver and TX selection, for 1TX initial test or 3 mutually independent excitation states later. TX switching is separate from the receiver MUX; **do not use the RX analog multiplexer as a TX power switch.**
- GPIO address A0/A1/A2 and enable EN control selection. Hold EN inactive at startup, disable before changing address, and verify settling before acquisition.
- Use three independent excitation directions for a full symmetric dipole MPT at a fixed pose; 6 RX in one TX state alone cannot identify all six tensor entries.

## Candidate circuit (not a PCB fabrication specification)
Analog Devices ADG1408 (TSSOP-16) is a candidate; 8 single-ended channels, documented break-before-make switching, dual ±5 V operation and 3 V-compatible logic. Validate actual input voltage swing, power sequencing, GPIO thresholds, ground/common-mode, source impedance and ADC input loading. Use a suitably regulated dual supply with local decoupling, and appropriate shared-ground RX connections only. Floating/balanced coils need differential front ends. Keep switches, connectors, ground copper and wires outside the sensitive volume. Use short fixed cable routing and a low-noise buffer if loading/settling tests require it.
ADG1408 on-resistance, capacitance, leakage, channel isolation, off-channel pickup and gain/phase can affect weak RX measurements. Select buffer and filtering only after measuring actual coil impedance, primary pickup, noise and headroom. No direct connection to a high-power TX.

| Input | Address A2 A1 A0 | Role |
| --- | --- | --- |
| S1 | 000 | RX1 |
| S2 | 001 | RX2 |
| S3 | 010 | RX3 |
| S4 | 011 | RX4 |
| S5 | 100 | RX5 |
| S6 | 101 | RX6 |
| S7 | 110 | Reserved calibration reference |
| S8 | 111 | Reserved diagnostic input |
Reserved inputs require deliberate safe termination/configuration; do not leave measurement inputs floating and assume zero.

## Acquisition workflow
At each frequency: select TX state safely, allow TX/current settling, disable MUX, set address, enable, settle, record simultaneous RX and shunt waveforms, store state/frequency/pose/repeat. Use calibrated complex V_RX/I_TX, subtract matched blank per TX/RX/frequency/pose. Correct channel-specific gain/phase and verify no clipping. The single ADC pair eliminates inter-board phase offset but not MUX and analog-chain errors. Never switch TX while energized without a suitable rated switch/driver. Record blank and sample with fixed geometry and verify drift.

Default 5-frequency pilot: 672, 1600, 4000, 10000, 18900 Hz; for 1TX × 6RX × 5 frequencies × 2 repeats × 2 blank/sample = 120 captures. For 3TX with 30 frequencies: 540 unique complex measurements per pose before blank and repeat; these are not all independent. The offline planner writes a manifest with addresses and ordered capture identities; no instrument connection or output is performed.

```bash
python -m p1.tdm --output mux8_pilot.csv --tx X --repeats 2
python -m p1.tdm --output mux8_mpt.csv --tx X Y Z --count 30 --repeats 3
```

## Gate before PCB design
1. Split a known common reference to each input safely using a proper test fixture, compare complex gain, repeatability and phase to direct RP input across frequencies.
2. Measure open/short diagnostic states and off-channel crosstalk with one active source, including primary-field pickup.
3. Measure coil impedance, switch loading, buffer headroom, settling vs frequency and required dwell after address change. Verify amplitude and phase limits against the actual MPT error budget.
4. Calibrate sphere response, blank subtraction and repeated measurements with sample fixed. Confirm TX field vectors / RX sensitivity and six-column MPT design matrix rank/condition number before interpreting inversion.
5. Only then finalize the schematic/PCB, coil positions and the acquisition driver. No production claims.

References:
- https://www.analog.com/en/products/adg1408.html
- https://redpitaya.readthedocs.io/en/latest/developerGuide/hardware/ORIG_GEN/125-14/top.html
- https://www.osti.gov/servlets/purl/919370
