# PCB-loop bench configuration (proposed P1 variant)

- RX: Telituny mini SW PCB loop, Amazon UK ASIN B0F3J34GJ6. Advertised receive band 9.9 kHz–181 MHz, SMA.
- TX: largest circular PCB H-field probe in the six-probe Yosoo Health Gear near-field EMC set, ASIN B0CSS8PYJN, SMA female.
- The listings and photographs establish the product identities but do not reliably establish effective loop diameters, number of turns, impedance, TX power handling, phase response or the actual bench arrangement. Do not assign the winding turns from the previous coil rig to these PCB probes without verification.
- The RX advertised band is not a calibrated induction sensitivity specification. Below 9.9 kHz, characterize the response rather than assuming usable sensitivity. Initial frequencies: 10, 15 and 18.9 kHz (inside the nominal RX band and approximately within the previous calibration band; rerun calibration for this rig). Test additional frequencies only after characterization.
- The near-field probe is sold for receiving/sensing, not specified for transmission. Before using it to excite a sample, verify passive topology, input impedance, power/current limits and Red Pitaya output load; start with a small monitored excitation on an appropriate current-limited fixture. Do not connect an uncharacterized low-impedance loop directly to the generator.
- Use the existing synchronized acquisition chain, calibrated current measurement and blank subtraction. For localization, a broad TX with a smaller RX may be preferable; the kit offers smaller probes that can be evaluated in receive mode. Compare configurations at matched SNR and lift-off.
- Measure TX and RX inner/outer loop diameters, actual TX/RX centre coordinates and normals, separation, and specimen lift-off. Photograph with ruler/caliper.
- Start with a one-dimensional reference sphere scan (13 positions, 3 replicates including matched blanks, 1 frequency; expand travel until the response returns to baseline). Select spatial step after measuring the effective response width. No resolution claim until a two-target separation test.
- Replace the P0 point-dipole kernel with finite loop integration only once geometry and electrical calibration are available. PCB return path/shielding may require a more detailed coil model.

Sources supplied by project owner: https://amzn.eu/d/0guVW5lB and https://amzn.eu/d/0dmtMUrV. Product specifications are merchant claims, not lab measurements.
