# Device and VM target selection

A custom ROM is device-specific. Before a build can be booted, identify:
- Guest Android version and architecture
- Virtual device model / board name
- Boot image format and partition layout
- Kernel and device-tree compatibility
- Whether Virtual Master supports importing a custom system image (GSI or vendor image)

Do not assume that a generic Android `.img` can replace the guest system. Ask the VM
developer or inspect the app's documented import options. Do not unlock, root, or modify
the physical tablet as part of this project.

## Current unknowns
- Virtual Master import support: not confirmed
- Guest device codename: not confirmed
- Guest architecture: not confirmed
- Partition scheme: not confirmed
