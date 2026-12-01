# GIMP protocol development

This repository contains the GIMP protocol proposal and memory-transport experiments.
Read README.md and HANDOFF.md. Preserve the user's existing edits.

- GIMP is a protocol, not a separately installable runtime mod. Current specification
  is protocolversion2; v1 is already released by third-party authors. Preserve published v1 reference archives; update active native examples to the
  actual v2 layout when requested. Keep original v1 test observations labelled. The discovery
  tag remains GIMP. Keep moddataversion independent of protocolversion.
- Do not add a companion UUID module, shared writable registry or hard dependency
  between providers and consumers. Use native discoverable endpoints.
- Dynamic telemetry must not be stored as changing FName tags.
- Keep experiments under experiments/ and local fixtures/diagnostics under ignored
  investigation/. Do not distribute the experiments as production mods.
- Distinguish the validated in-memory JSON mechanism from direct custom struct
  sharing, and main-menu tests from gameplay/save-load lifecycle validation.
- HMI integration remains paused until the user requests it. Do not modify its
  gameplay functionality, saves or profiles as part of protocol documentation work.
- Do not launch/restart/deploy games, commit, push or tag unless requested.
- Never commit credentials, private keys, raw crash dumps or ordinary release ZIPs.
  User explicitly requested downloadable reference-test archives on GitHub: only
  the small, versioned archives under reference/ may be committed for that purpose.
  Keep matching packaging outputs under workspace Distribution/GIMP as well.
- Generated artwork is separate; preserve assets unless explicitly requested otherwise.

Checkout location is the user-requested workspace GIMP/ path. Do not move it.

## Main README changelog

For future changes, ask the user whether they want an entry added to the main
README changelog. Add an entry only after the user explicitly approves it.
Start each entry with the date (YYYY-MM-DD) followed by the version in parentheses
or `(No Version Change)` when the version stays the same.

## HMI mod data page updates

Update `mod-data-repository/hud-and-map-improvements.md` when publishing a new GIMP data contract.

- Add one summary line to the introductory changelog, newest first. Keep the Source links in the introduction.
- Put the newest version section first. Use the heading
  `Moddataversion MAJOR.MINOR.PATCH [HMI Version MAJOR.MINOR.PATCH-BUILD - MAJOR.MINOR.PATCH-BUILD]`
  with the verified first and last HMI builds covered. Use the actual integer for historical versions that published an integer.
- Include two subsections per version, **Provider identification** and **Offered values**.
- Include a **Breaking Change** column in the offered values table. Leave it empty for compatible rows. For changes that trigger a major data-version bump, start the cell with **Yes** and summarize the reason, such as a changed type, changed bounds, renamed field, or moved path.
- Keep removed fields and former paths in the new version's table with their old paths struck through. Mark each **Yes** and explain what happened, such as **Yes — removed** or **Yes — renamed to `new.path`**. List the replacement at its current path.
