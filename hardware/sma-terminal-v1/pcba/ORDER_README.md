# PRISM-3D SMA Terminal v1 — JLCPCB PCBA order inputs
Board unchanged from DRC-clean v1: 24 x 15 mm, FR-4, 2 layers, 1.6 mm, 1 oz. Select Economic PCBA, Top Side, quantity 5 or 10 (subject to ordering options).
1. Upload PRISM_SMA_Terminal_Gerbers.zip for the PCB.
2. Enable PCB Assembly and select Economic / top-side.
3. Upload BOM_JLCPCB.csv and CPL_JLCPCB.csv in the corresponding fields (unzip this outer PCBA pack first).
4. Check J1 = C3174425 (Amphenol 132134, vertical female SMA), J2 = C5188434 (MX126-5.0-02P-GN01-Cu-S-A, 5.00 mm terminal). Both are catalogued as wave-soldered through-hole parts. J1 exact stock was not confirmed; check both stock and exact physical footprint compatibility in the order before approval. Do not substitute a different connector without checking drill pattern.
5. Review placement on the preview: J1 center at 5.5 mm from left and 7.5 mm from top; J2 pin 1 at 15 mm and pin 2 at 20 mm from left, both 7.5 mm from top; connector wire access toward bottom edge (SIG/GND legend). J2 CPL uses the approximate F.Fab body bounding center (17.25 mm from left, 7.4 mm from top); JLC may adjust placement for the library model. Coordinate origin is the same as the absolute Gerber/Excellon outputs (not board-relative; Gerber Y inverted relative to KiCad). Confirm rotation, body position and pin alignment in review and require engineering confirmation if preview disagrees. No actual manufacturing quote, order or assembly review has been completed.
6. J2 pin 1 SIG -> J1 center, J2 pin 2 GND -> J1 shell. Test open/short and continuity before connection. Terminal is specified for 14–26 AWG, so use a short suitable 24–26 AWG pigtail joined to enamelled coil wire if the coil wire is thinner than specified. Keep exposed leads short, and keep metal board/connector outside the imaging field. TX requires a suitable current limiting and current measurement circuit.
Sources:
https://jlcpcb.com/partdetail/AmphenolICC-132134/C3174425
https://jlcpcb.com/partdetail/MAX-MX126_5_0_GN01_02P_Cu_SA/C5188434
https://jlcpcb.com/capabilities/pcb-assembly-capabilities
