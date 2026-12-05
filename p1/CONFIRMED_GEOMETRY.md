# Confirmed PCB envelope and spatial sensitivity (P1)

User confirmed outer/inner diameters: RX 100/70 mm, TX 50/35 mm. Physical RX is marked AMNVOLT Donut WB Antenna 10 kHz–180 MHz. The largest TX PCB near-field probe is the inner loop in the photos. Actual operating axial gap/orientation, centre offset, turn topology, impedance and electronics are not confirmed. No photos are included.

The initial simulation uses ideal concentric coplanar annuli with equally weighted circular filaments, unit total ampere-turn for each probe, and evaluates the dot product of the two magnetic H fields for a tiny isotropic target via reciprocity. It is not a measured PSF, full PCB model or a reconstruction of a connected solid. PCB shielding, feed paths, phase and current distributions can change the result.

Reproduce:
```bash
python p1/finite_loop.py --output results
python -m unittest discover -s tests
```

Predicted normalized signed sensitivity for the ideal coplanar case:
- z=5 mm: symmetric peaks at |x|≈15.5 mm, central sensitivity 73% of peak, sign reversal outside the main lobe.
- z=10 mm: peak sensitivity 56.5% of global maximum, broad near-flat central response.
- z=20 mm: peak sensitivity 22.4% of global maximum, broad central maximum.

These are model outputs only. Two maxima can come from one object; do not count peaks as separate objects. Preserve real and imaginary components, not only magnitude. First perform a single-sphere line scan at 10 kHz with measured coil geometry, initially ±60 mm with 5 mm steps (25 points, 3 repeats, blanks), extend until baseline; refine at 2 mm where necessary and repeat at multiple measured lift-offs. Do not infer resolution from scan step or the modeled peak locations. Compare with smaller RX probes if sensitivity is insufficient or spatial response too wide.

Reference: Biot–Savart loop axial field, https://www.intl-magnetics.org/loop-field .
