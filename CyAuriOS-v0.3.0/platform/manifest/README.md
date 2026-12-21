# AOSP Manifest Bootstrap

The Android source tree is managed using Google's Repo tool.

For the Android 13 integration:

1. Select and verify an official Android 13 release tag.
2. Initialize Repo using the official AOSP manifest.
3. Synchronize the source on a compatible Linux build host.
4. Maintain CyAuriOS-specific manifest changes separately.

Example bootstrap command (run on a suitable Linux host):

repo init -u https://android.googlesource.com/platform/manifest -b <ANDROID_13_RELEASE_TAG>

Do not run a full source synchronization in Termux on the tablet.
