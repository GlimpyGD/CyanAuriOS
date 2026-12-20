# CyAuriOS (CyanAuriOS)
Version: 0.1.0 — Starter project

CyAuriOS is a CyanogenMod/LineageOS-inspired Android ROM project targeting Android 16.
This ZIP is a **development starter**, not a complete Android source checkout, bootable
ROM, recovery image, or installer. It contains project scaffolding, branding assets,
documentation, and safe build-preparation templates.

## Important reality check
A complete Android 16 ROM needs the Android Open Source Project source tree, a supported
device tree, kernel sources, vendor blobs where legally/technically required, and a
compatible build environment. Virtual Master may not support replacing its guest OS
with a custom image. Do not flash images to your physical tablet.

## Project goals
- Cyan/blue CyAuriOS identity
- Android 16 / AOSP-based direction
- System UI and Settings customization
- Original boot animation and wallpapers
- Reproducible, documented development

## Current status
This starter is not yet buildable as an Android ROM. Device target and VM image-import
support are still unknown. No proprietary firmware or Google apps are included.

## Layout
- `branding/` — logos, colors, wallpaper assets, boot animation source frames
- `device/template/` — placeholder device configuration notes
- `docs/` — architecture, setup, safety, and roadmap
- `framework/` — customization design notes and starter overlays
- `scripts/` — validation and project helper scripts
- `vendor/README.md` — vendor integration policy
- `build/` — build environment notes and placeholder configuration

## First steps
1. Create/push this repository to `GlimpyGD/CyanAuriOS`.
2. Confirm Virtual Master's supported guest-image import formats.
3. Choose a supported Android device target before attempting an actual ROM build.
4. Obtain AOSP source using Google's official instructions on a suitable Linux build host.
5. Keep all experimental images inside the VM; never overwrite the tablet's host OS.

See `docs/ROADMAP.md` and `docs/DEVICE_TARGET.md`.
