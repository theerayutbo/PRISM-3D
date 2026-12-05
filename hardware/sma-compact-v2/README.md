# PRISM-3D SMA Compact v2
Single board: 17 x 10 mm, FR4, 2-layer, 1.6 mm, 1 oz. Board area is 170 mm² versus 360 mm² for V1 (52.8% reduction). Top side: vertical SMA female Amphenol 132134 (C3174425). Bottom side: screw terminal Ningbo Xinlaiya XY308-2.54-2P, 2.54 mm pitch (C557685). Both through-hole, no balun/transformer. Physical body areas staggered, not placed directly opposite one another, so solder joints can be accessed from the other face.
## Manufacturing
Gerbers.zip = single-board fabrication files. BOM_JLCPCB.csv and CPL_JLCPCB.csv = single-board assembly inputs. Upload them separately; do not upload the outer zip as Gerber. For a bare PCB, order normally. For assembled parts on both faces, select Standard PCBA, double sided. JLCPCB publishes a minimum 70 x 70 mm for Standard assembled board/panel; ask the factory to panelize before approving. Example 5 columns x 7 rows = 85 x 70 mm before edge rails/gaps; use factory-reviewed mouse-bite panelization or other factory-approved solution. Confirm panel quantity, depanelization, both-side hand/wave-solder sequence, stock, exact footprints and assembly feasibility with JLCPCB engineering. Do not assume a single 17x10 mm board is accepted for Standard assembly. If few pieces are required, bare PCB and manual soldering may be cheaper. No order or quote has been placed.
## Placement review
Coordinates use the original absolute Gerber coordinate origin (board top-left x=100 mm, y=-100 mm). SMA center at (4.5,5) in mm from top-left, mounted front. Terminal pins from top view at (11.2,5) SIG and (13.74,5) GND, mounted back, wire entry faces the board's y=0 edge. Bottom-side body centroid from footprint bounding box: (12.47,4.85). CPL rotation follows KiCad output; check preview and have engineer confirm bottom-side orientation and pin placement before approval. No actual assembly review completed.
## Test
J1 center to J2 pin 1 (SIG); J1 shell to J2 pin 2 (GND). Confirm continuity and open between SIG/GND before connecting coil. Connector terminals are specified for 18–26 AWG; fine enamelled wire requires a short compatible pigtail (e.g. 24–26 AWG). Keep metallic board and cable outside sensitive imaging area. Use low-voltage RX; TX must have external current limiting/measurement suitable for actual coil impedance.
## Verification
KiCad 10.0.8 DRC: 0 violations and 0 unconnected pads. Bare PCB front/rear renders provided. Not built or physically tested; no component 3D models or separate schematic supplied.
Sources:
https://jlcpcb.com/partdetail/AmphenolICC-132134/C3174425
https://jlcpcb.com/partdetail/Ningbo_Xinlaiya_elec-XY308_2_542P/C557685
https://jlcpcb.com/capabilities/pcb-assembly-capabilities
https://jlcpcb.com/help/article/panelizing-your-pcb-for-assembly
