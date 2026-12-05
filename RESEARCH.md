# P0 feasibility report — 2026-12-05

## Question
Can multi-frequency complex induction measurements contain independently useful spatial and material information, before building a full solid-metal reconstruction solver?

## Model and experimental design
- 343 candidate sphere centres on a 7 × 7 × 7 grid (8 mm pitch).
- Five separated, identical-radius, nonmagnetic spheres (2 mm radius) per phantom. This is a sparse inclusion localization exercise, not surface reconstruction.
- Candidate conductivities (illustrative): brass 16, aluminium 35, copper 58 MS/m.
- Ideal co-located coaxial dipole TX/RX, 49 raster positions per face, 36 mm from the grid origin; air background.
- 30 logarithmic frequencies between 100 Hz and 100 kHz; single-frequency comparison uses index 15.
- Five trials per material per configuration; paired 0.25 mm RMS sub-grid perturbations, independent relative complex noise of 1% RMS per frequency. One fixed nominal topology and no real data.
- Nonnegative least squares for spatial weights and residual-based choice among known spectra. Fixed 0.35 occupancy threshold; no data-dependent tuning. Numerical rank counts singular values > 0.001 times the largest singular value.

The conducting sphere excitation factor for the +iωt convention is χ = -1.5 [1 - 3 coth(a)/a + 3/a²], with a = r sqrt(iωμ₀σ). The forward observation is V_RX/I_TX = -iωμ₀ V χ H_TX·H_RX, where both coil fields are per ampere. The dipole approximation is only appropriate for small separated inclusions compared with relevant distances; a continuous high-conductivity object requires a nonseparable eddy-current forward solver.

## Reproduced results (seed 42)
| View configuration | Positions | Frequencies | Spatial numerical rank | Mean voxel IoU | Classification |
|---|---:|---:|---:|---:|---:|
| 1 face | 49 | 30 | 49 | 0.000 | 15/15 |
| 3 faces | 147 | 30 | 127 | 0.364 | 15/15 |
| 6 faces | 294 | 1 | 218 | 0.440 | 15/15 |
| 6 faces | 294 | 30 | 218 | 0.627 | 15/15 |

All four experiments use the same nominal phantom and model family. These figures are not generalization estimates. The stronger multi-frequency result with 6 faces arises under a favorable independent relative-noise assumption; it is not an increase in spatial rank. Frequency-specific SNR, equal acquisition-time comparisons, different shapes and independent forward solvers must be considered next. Classification is artificially easy under the known-radius and calibrated-phase assumptions; it must not be compared to measured MPT classification performance.

## An explicit ambiguity
Copper at 2 mm radius and brass at 3.808 mm radius have the same σr². Their normalized spectra differ by only about 2.24e-16 in this model. The absolute scale differs with volume; if gain or effective amplitude is unknown, normalized spectra cannot distinguish these cases. Joint inference needs calibrated amplitudes, spatial diversity and realistic geometry priors.

## Hardware P1 acceptance checklist
1. Record actual TX/RX coil dimensions, turns, positions, orientations, impedance and usable frequencies; test existing geometry before deciding whether smaller coils or movement are required.
2. Measure reference excitation through a calibrated shunt and RX channel simultaneously. Calibrate gain, phase and background at each frequency/pose; check ADC headroom and amplifier/coil current limits.
3. Record CSV columns: specimen_id, pose_id, tx_x_m, tx_y_m, tx_z_m, tx_nx, tx_ny, tx_nz, rx_x_m, rx_y_m, rx_z_m, rx_nx, rx_ny, rx_nz, frequency_hz, tx_current_real_a, tx_current_imag_a, rx_voltage_real_v, rx_voltage_imag_v, background_v_per_a_real, background_v_per_a_imag, repeat_id.
4. Use calibrated spheres of multiple radii and materials, air blanks and repeated measurements; preserve raw waveforms and metadata separately. No claims regarding real hardware resolution before testing.
5. Compare candidate finite-loop models and FEM with independent references, assess Jacobian conditioning, and only then attempt connected solid phantom surface/volume reconstruction.

## Sources
- Dingley & Soleimani, Sensors 2021, DOI: 10.3390/s21113671.
- Ledger & Lionheart, Math Methods Appl Sci 2018, DOI: 10.1002/mma.4809.
- Hollaus et al., Physiol Meas 2004, DOI: 10.1088/0967-3334/25/1/023.
- Sphere dipole response: https://metodos-eletromagneticos.readthedocs.io/en/latest/content/fdem/inductive_sources/sphere/sphereFEM_dipole_response.html
- MPT-Calculator: https://github.com/MPT-Calculator/MPT-Calculator
- SimPEG: https://github.com/simpeg/simpeg — evaluate for air/metal contrast; not a turnkey metallic reconstruction solver.
