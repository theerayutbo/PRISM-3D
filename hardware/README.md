# PRISM-3D SMA coil breakout hardware

Passive SMA-to-screw-terminal adapters for inductive coil prototype measurements. No balun, impedance-matching network or termination is built in.

| Design | Board | Top | Bottom | Package |
| --- | --- | --- | --- | --- |
| [SMA Terminal V1](sma-terminal-v1/) | 24 x 15 mm | Female SMA + 5 mm terminal | None | [PCBA](sma-terminal-v1/PRISM_SMA_Terminal_PCBA.zip) · [KiCad](sma-terminal-v1/PRISM_SMA_Terminal_KiCad.zip) |
| [SMA Compact V2](sma-compact-v2/) | 17 x 10 mm | Female SMA | 2.54 mm terminal | [PCBA](sma-compact-v2/PRISM_SMA_Compact_V2_PCBA.zip) |
| [SMA-M](sma-male/) | 17 x 10 mm | Male plug (standard SMA) | 2.54 mm terminal | [PCBA](sma-male/PRISM_SMA_Male_PCBA.zip) |
| [SMA-F](sma-female/) | 17 x 10 mm | Female jack (standard SMA) | 2.54 mm terminal | [PCBA](sma-female/PRISM_SMA_Female_PCBA.zip) |

Each variant includes its editable KiCad board, generator, footprint library table, Gerber/drill data, assembly BOM/CPL, DRC report and bare-board render(s). SMA-M includes the custom plug footprint. V1 has separate original bare-board and assembly packages.

**Status:** DRC verified, no physical build, electrical bench validation, assembly quote or factory engineering review yet. Confirm exact connector footprints, stock and bottom-side placement before authorizing manufacture. Small double-sided Compact assemblies require factory-approved panelization. The SMA-M part had low stock at the time of design; the sourcing guidance is in its README.

For RX, remove coil-wire enamel and use appropriate short pigtails when the wire is too fine for the screw terminal. Check continuity and isolation. For TX, use a suitable current-limiting and current-measurement circuit; the adapter is not a current driver. Keep metal connectors outside the imaging region and recalibrate background with the actual geometry.

## Receiver switching

[PRISM-MUX8](prism-mux8/) is the selected one-Red-Pitaya TDM architecture and offline scan plan; hardware PCB and live driver remain unvalidated.
