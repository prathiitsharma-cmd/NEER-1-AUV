# NEER-1: design changes and modelling simplifications

## Changes from the frozen design, and why

Each change was forced by a vendor interface, by an interference that existed in the frozen spec, or by a failed check. Thruster positions, axes, handedness and thrust allocation are unchanged.

| # | Frozen spec | Now | Reason |
|---|---|---|---|
| D1 | T200s screwed through the motor-base end; corner hangers + knuckles; sponson decks with 3-spoke hubs | Mounted on the vendor **duct pad** (4× M3 + M6). Vectored units hang pad-up under 10 mm HDPE corner arms. Vertical units bolt to 16 mm HDPE webs on the side plates. **Decks deleted.** | The T200 has no mounting holes on its motor end (vendor STEP + product page). With pad mounting the decks carry no load, and the spec's foam-rod wing nuts at X ±40 sat inside them. |
| D2 | 2" acrylic tube cut to 60 mm | Same, with the cut end re-machined to the vendor locking profile. Vent plug added to the pod. | All 2" tubes are locking tubes. The 100 mm stock tube would hit the hull. |
| D3 | Thermal bridge to the end-cap inner face | 6061 castellated ring (11 cable notches + lug) in the rear-flange bore; bent 6061 bridge from the heat spreader | The cap's inner face is covered by penetrator nuts and tails |
| D4 | Flight controller unspecified | Holybro Pixhawk 6C Mini (official STEP) | — |
| D5 | 12 + 6 penetrator ring map | Vendor 18-hole pattern: centre + 6 @ r19.45 (through, nut) + 11 @ r37.6 (tapped) | Real BR-102993-003 cap |
| 6 | Pods "slide out aft through Ø90 holes" | Bulkhead pod holes have two 26 mm keyways to R49. Turn the pod 90° to withdraw it. | 3" vendor end caps have ears to Ø95 |
| 7 | DVL + down-cam at X 172; keel to X 215 | X 180; keel to X 222 | Down-cam clamp bolts would cut into the starboard pod cap |
| 8 | Bulkhead/side-plate joints bolted into 10 mm HDPE edges | 6061 25×25×3 angles, through-bolts + nylocs | No threads in HDPE plate edges (edge distance < d) |
| 9 | 6 × 200 g ballast (38×15×42 = 191 g actually) at X 20/60/100 | **4** plates 38×15×44 (200 g) at X 38/78. 2 plates kept as a trim kit. | Real fastener and hardware mass: without the change, net buoyancy was +0.43 kg (< 0.5 bonus). Final: +0.90 kg fresh / +0.83 kg pool |
| 10 | Foam X ±(97..195), saddle R59 | X ±(106..205); middle block bridges the strap gaps above Z 112 (+0.33 L); saddle R60.5; finger pockets behind the handles; bolt reliefs | Fishplate bolts; dome-ring ears R59.18; usable handles; buoyancy margin |
| 11 | Side plate wing to X 205; upper window Z 45–103; ballast slot X 0–112 | Wing to 212; window Z 50–98; slot X 0–100 | Land for light-clamp and web screws; ≥2d edge distances |
| 12 | Foam rods at X ±40, ±150 | X ±20, ±150 | Wing nuts clear the thruster webs |
| 13 | "Vectored thrust plane within 2 mm of CG" | **10 mm below CG** (CG Z −13.8) | Consequence of #9. Surge pitch moment ≈1.1 N·m is cancelled by vertical-thruster feed-forward (8.6 N·m pitch authority) |
| 14 | Liners unspecified EPDM | Closed-cell neoprene 2.0 mm (hull, pods); 1.5 mm (down-cam) | Contact pressure ≈ 0.07 MPa, far below the acrylic craze threshold |

## Allowed simplifications (brief §2)

- Internal geometry of sealed vendor parts as supplied by the vendor STEP. The battery STEP is the vendor's envelope; the Jetson dev kit is the NVIDIA-published 100 × 79 × 21 envelope with ESTIMATED internals, because its STEP is behind NVIDIA's login.
- Cables are swept tubes along the harness routes; internal looms are not modelled (0.15 kg allowance in the mass report).
- Threads are not modelled on own-designed fasteners (ISO head/shank geometry only).
- The WetLink M10-6.5 vendor file is a surface model. It is shown as supplied, and its 8.5 mm sibling stands in for the boolean clash check.
