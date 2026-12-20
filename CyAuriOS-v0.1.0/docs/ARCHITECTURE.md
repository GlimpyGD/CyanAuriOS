# Architecture sketch

CyAuriOS is planned as an AOSP-derived Android ROM with original branding and selected
system overlays.

Planned layers:
1. AOSP platform base — upstream Android source and build system.
2. Device layer — device configuration, kernel, hardware abstraction, vendor interface.
3. CyAuriOS overlays — colors, strings, icons, default configuration, boot animation.
4. System components — carefully scoped SystemUI and Settings changes.
5. Distribution — target-specific image package only after successful validation.

The project does not currently contain AOSP source code or a device implementation.
