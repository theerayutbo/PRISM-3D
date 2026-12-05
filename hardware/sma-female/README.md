# PRISM-3D SMA Female Compact V2 — PCBA
17 x 10 mm, 2-layer FR4, 1.6 mm, 1 oz. Standard SMA (not RP-SMA). SMA on top, XY308-2.54-2P screw terminal on bottom. No transformer or termination. The connector bodies are staggered to leave solder-joint access on opposite faces.
## Ordering — JLCPCB
Unzip the assembly package; upload PRISM_SMA_Female_Gerbers.zip as PCB design, then BOM_JLCPCB.csv and CPL_JLCPCB.csv to the assembly fields. Select Standard PCBA, double sided. A single 17 x 10 mm board is below the factory's 70 x 70 mm Standard minimum; request factory panelization and engineering review. Example 5 columns x 7 rows = 85 x 70 mm before rails/gaps; factory should determine suitable mouse-bite or other panel scheme, quantity and hand/wave solder process. For small test runs ask for a custom assembly quote before authorizing. Actual quote/order not placed. BOM codes are exact parts, do not substitute without checking footprint. Check part stock, mechanical size and double-sided through-hole sequence. Ask the factory to verify component placement/rotation from preview, especially terminal on bottom. CPL uses absolute Gerber convention (origin top-left board x=100,y=-100), terminal centroid by F.Fab body bounds, orientation 0 per KiCad.
## Placement and use
Terminal pin 1 at (11.2,5) relative to top-left board; pin 2 at (13.74,5). SMA center connects to SIG; shell connects to GND/coil return. Check continuity and no short before connecting. The terminal is rated for 18–26 AWG wire; add a suitable short pigtail for fine enamelled wire. Keep connector metal out of the imaging region. TX requires appropriate external current limiting/current reference; no 50 ohm load or matching is built in. No hardware tests yet. SMA nut clearance and assembly process should be verified.
## Verification
KiCad 10.0.8 DRC: no errors, no warnings, no unconnected pads. Front/rear renders show bare PCB. Gerber, drill files, BOM, CPL and editable PCB included; not physically assembled; no component 3D model or standalone schematic.
## Female connector
Amphenol 132134 (C3174425), standard straight female jack with female center socket and external thread, mounted on top. SMA center is (4.5,5) from front top-left. Exact stock not confirmed; verify before ordering.
https://jlcpcb.com/partdetail/AmphenolICC-132134/C3174425
https://jlcpcb.com/partdetail/Ningbo_Xinlaiya_elec-XY308_2_542P/C557685
https://jlcpcb.com/capabilities/pcb-assembly-capabilities
https://jlcpcb.com/help/article/panelizing-your-pcb-for-assembly
