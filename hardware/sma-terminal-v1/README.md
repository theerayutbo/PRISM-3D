# PRISM-3D SMA Terminal v1
Passive coil-to-coax breakout. No balun, transformer, matching network, or resistor.
## PCB order
Upload PRISM_SMA_Terminal_Gerbers.zip to a PCB fabricator as a 24 x 15 mm, 2-layer, FR4, 1.6 mm, 1 oz copper board. Standard soldermask, lead-free HASL or ENIG, plated through-holes. No impedance-control order is required for the intended 100 Hz–100 kHz experiments. No 50-ohm transmission line claim.
Order bare PCB, then solder J1 and J2 using exact BOM components. Confirm actual part dimensions against the footprints before purchase. J1 is vertical SMA female, J2 is 5 mm pitch.
## Electrical mapping
J1 center (pin 1) -> J2 pin 1 SIG.
J1 shell (four pin 2 pads) -> J2 pin 2 GND/coil return.
Remove enamel from both coil leads first. Before applying power, with the coil disconnected check continuity center-to-SIG and shell-to-GND, and no short SIG-GND. Then measure coil DC resistance and impedance vs frequency.
Use for low-voltage receive measurements or with a suitable external current limiting/measurement circuit on TX. Do not assume a low impedance coil can be connected directly to a generator output. Keep metal connector/board outside the imaging region; use short twisted leads and mechanically fixed cable. Recalibrate background with the actual geometry.
## Design status
KiCad 10.0.8 DRC: 0 violations, 0 unconnected pads. Actual assembled hardware not yet tested. PCB-level design only; no separate schematic or 3D component models supplied. preview.png shows the bare board. Gerbers + drill files are the manufacturing inputs. No component placement service files; hand assembly intended.
