# P1 — Bench experiment with the existing Red Pitaya / coil rig

**Decision gate:** establish spatial sensitivity on real specimens before attempting 3D reconstruction. This is an experimental protocol and offline reduction utility, not a hardware driver. No live instrument has been accessed.

## 1. Record the rig

Record coil turns (existing reported TX 52 and RX 196; verify), inner/outer diameters, winding length, TX–RX separation, axes, specimen clearance, shunt resistance measured at the relevant frequencies, amplifier settings, ADC input range, sample rate, decimation and channel calibration. Retain the existing, already validated wiring. Check ground reference, voltage/current limits, clipping and phase calibration before energizing; do not assume a floating differential input.

Use a repeatable nonconductive positioning fixture. Keep TX/RX fixed; translate the piece at known positions relative to a fiducial. Maintain orientation and lift-off. Remove unnecessary nearby metal. Where possible include a reference metal sphere at the start and end to monitor drift.

## 2. First measurement: a one-dimensional line

Use one known sphere and air blanks. Start at 4 kHz (or nearest already validated frequency) and three repeats at 13 positions, step chosen after measuring effective probe width (initially no more than roughly quarter of the coil diameter). Expand travel beyond the target until the signal returns to baseline. Example placeholder dimensions: 2 mm step, 5 mm specimen clearance; adjust to your actual rig. Acquire blank and specimen for each pose, alternating safely or bracketing the run with blanks to check drift.

```bash
python p1/scan.py plan --output sphere_scan.csv --step-mm 2 --z-mm 5 --n 13 --freqs 4000 --repeats 3 --specimen sphere01
```

78 captures per specimen including blanks. Record simultaneous calibrated IN1 shunt voltage and IN2 RX voltage in individual CSV files with columns `time_s,shunt_v,rx_v` and names defined by the manifest. Use the existing acquisition software and ensure captures share the same clock and time axis. The offline fitter requires at least 5 full cycles and 16 samples per cycle; aim for more and validate residuals.

```bash
python p1/scan.py reduce --manifest sphere_scan.csv --waveforms recordings --shunt-ohm 1 --output sphere_response.csv
```

The 1 ohm example must be replaced by the measured effective shunt value. The reducer assumes a real, frequency-independent shunt and calibrated channel gain/phase; if this is invalid, correct the waveforms before processing or extend the model. The response is the complex RX voltage divided by TX current (ohms), with the matched empty baseline subtracted. It provides residuals and replicate repeatability; the contrast-to-repeat-SE field is not absolute instrument SNR.

## 3. Acceptance gate (proposed, not established specifications)

- Verify channel calibration and no clipping; measure repeatability and start/end drift.
- Show an identifiable spatial response that returns toward baseline away from the target.
- Target a peak contrast greater than five times repeatability standard error, and repeat scans with consistent profile. Assess systematic drift separately.
- Test two separated spheres and evaluate separation against measured single-sphere response; quote achieved spatial resolution rather than equating scan step with resolution.
- If the response is spatially flat or blurred, change coil geometry/lift-off or scan travel and repeat, rather than adding AI.

## 4. Expand only after passing

Scan a grid with `--grid` using a modest 5-frequency set (672, 1600, 4000, 10000, 18900 Hz; use actual validated frequencies). Start with a small grid and one known object, then compare same-material shapes of comparable volume and same-shape different materials. Repeat at two lift-offs and multiple orientations. Keep volume, material, orientation and specimen identity recorded. Existing 3D meshes are validation references, not inference inputs.

Next build the finite-coil, high-contrast nonlinear FEM model. Verify predicted measurements against independent reference objects and quantify sensitivity conditioning before claiming 3D mesh recovery.

## References

- Red Pitaya acquisition: https://redpitaya.readthedocs.io/en/latest/appsFeatures/remoteControl/command_list/commands-acq.html
- Sampling/decimation: https://redpitaya.readthedocs.io/en/latest/appsFeatures/examples/acquisition/acqRF-samp-and-dec.html
- Dingley & Soleimani, 2021: https://doi.org/10.3390/s21113671

Private real specimen waveforms and unpublished meshes should not be committed to this public repository.
