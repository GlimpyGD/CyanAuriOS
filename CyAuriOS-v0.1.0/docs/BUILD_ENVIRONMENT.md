# Build environment

Termux is suitable for Git, project editing, scripts, and lightweight checks. It is not
a practical environment for a full AOSP Android 16 build on a typical tablet.

AOSP builds normally require a supported 64-bit Linux host, substantial RAM, fast storage,
and hundreds of GB of free disk space. Use Google's current official AOSP build
instructions for exact requirements and dependencies.

This repository deliberately does not download the full AOSP tree or pretend to build
a ROM. Build-host setup will be added after a real device target is selected.
