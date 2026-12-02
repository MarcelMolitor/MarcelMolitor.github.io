# Tetherlume
Your phone. Your desktop.

**Tetherlume by MOLITOR — developed by [Marcel Molitor](https://marcelmolitor.github.io/).**

Free, open-source Windows launcher for scrcpy. Mirror and control one USB-connected Android device, switch off its physical screen, and record MP4 video.

**[Download Tetherlume for Windows (setup, Windows 10/11, 64-bit)](https://github.com/MarcelMolitor/MarcelMolitor.github.io/releases/download/tetherlume-windows-latest/Tetherlume-Setup.exe)** – includes scrcpy. [SHA-256 checksum](https://github.com/MarcelMolitor/MarcelMolitor.github.io/releases/download/tetherlume-windows-latest/SHA256.txt)

Windows SmartScreen may warn about unsigned or unfamiliar programs. Verify the source, signature status and checksum before installation; do not bypass warnings for an untrusted download.

`MOLITOR-Android-Desk.exe` in this folder is only the launcher and needs scrcpy; use the setup above.

No installation? Try [Tetherlume Web in your browser](https://marcelmolitor.github.io/tetherlume/web/).

[Instructions](https://marcelmolitor.github.io/android-desk/) · [Anleitung auf Deutsch](https://marcelmolitor.github.io/android-desk/de.html)

## Automatic USB connection / Automatische USB-Verbindung

- Enable **Auto-open USB device** (USB-Gerät automatisch öffnen) in the desktop app. Connect one Android device using a data cable, enable USB debugging and approve the computer on the phone.
- Optionally enable **Start with Windows** (Mit Windows starten) to open the desktop app at Windows sign-in for your user account. Both settings are off by default. Windows startup settings may override the sign-in entry.
- Disable either checkbox at any time. Uninstalling removes the sign-in entry. No Windows service or administrator access is required.
- The auto-open feature does not bypass Android authorization and does not automatically record video. Physical device and reconnect tests are still required.

## Notification area / Infobereich

Enable **Minimize to notification area** to hide the control center when minimizing. Click the Tetherlume icon to restore the window; right-click for Open or Exit. USB auto-open continues while hidden. Closing the main window still exits normally when no session is active. The option is off by default.

Windows sign-in startup uses a background launch argument: it starts in the notification area when that option is enabled, otherwise minimized on the taskbar. A second manual launch requests restoration of the existing window instead of starting another USB monitor. An existing startup entry is migrated when the app is opened.

USB auto-open now distinguishes an authorized device, no device, authorization pending, offline device, multiple devices and timeouts. Only two consecutive explicit no-device responses rearm auto-open after a session closes. The build's `--self-test-usb` check covers the USB status classifier and 19 private IPv4 endpoint validation cases (4 valid, 15 invalid). Real Android hardware testing remains necessary.

## USB video quality

Choose Performance (1024 px maximum dimension, 60 FPS cap, 4 Mbit/s), Balanced (native size, 60 FPS cap, 12 Mbit/s, default), High quality (native size, 60 FPS cap, 20 Mbit/s), or Economy (800 px maximum dimension, 30 FPS cap, 2 Mbit/s). Settings persist and apply to the next USB session, including recording. Actual resolution, frame rate and latency depend on the Android device and encoder. Wi-Fi sharing is unchanged.

## Optional USB audio

Enable **Forward phone audio** (Handyton übertragen) before opening the device to request scrcpy audio forwarding. This is off by default and persists across launches. Audio forwarding requires Android 11 or later; Android 11 requires the device to be unlocked at startup. Some apps may restrict capture. When recording with audio enabled, the MP4 may also contain forwarded audio. Audio is not guaranteed if the device or encoder does not support capture. Wi-Fi mode is unchanged.

## Native Wi-Fi control (experimental)

On Android 11 or later enable Wireless debugging in Developer options and pair the PC using the bundled ADB `adb pair IP:PAIRING_PORT` command and the phone's pairing code. Use the separate connection IP:port displayed on the main Wireless debugging screen, not the pairing port. Enter that private IPv4 address in Tetherlume and choose Connect Wi-Fi. Both devices must be on the same trusted local network. The desktop uses scrcpy TCP/IP connection mode and targets that endpoint for quick actions. Pairing is not bypassed; no automatic pairing, port scanning or internet connection is added. This feature requires real-device testing. Browser sharing and USB remain available.

## Preview builds / Vorschauversionen

The [Desktop preview workflow](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/workflows/tetherlume-desktop-preview.yml) compiles the native launcher on Windows, runs its self-tests and creates a ZIP artifact containing `Tetherlume-Preview.exe` and `SHA256.txt` only after successful checks. Artifacts expire after seven days. The public installer is not replaced.

The preview is an unsigned launcher, not a complete installer. Use a separate test directory with the matching scrcpy distribution. Verify the SHA-256 checksum in PowerShell before testing:

```powershell
Get-FileHash .\Tetherlume-Preview.exe -Algorithm SHA256
```

Compare the hash against the checksum file from the same trusted workflow run. A matching checksum confirms file integrity, not publisher identity or safety. Do not bypass Windows security warnings for an untrusted executable.

### Hardware acceptance checklist

- USB: one authorized device, then an unauthorized device and a cable disconnect.
- Auto-open: verify that manual session closure does not immediately reopen the device.
- Video: rotate the phone and change quality profiles between sessions.
- MP4: record a short clip, close the mirrored window normally and verify playback.
- Wi-Fi: use a paired private IPv4 debugging endpoint; verify that incorrect ports fail without connecting to unrelated devices.
- Tray and sign-in: confirm both options are opt-in and can be disabled again.
- Record Windows version, Android version, preview commit and pass/fail results. Do not include device serial numbers or pairing codes.

A passing native build is not a substitute for these hardware and installation checks.

## Build
Use Zig 0.13.0 in the android-desk directory:

```sh
zig rc /fo icon.res src/app.rc
zig cc -target x86_64-windows-gnu -Os -s -municode -Wl,--subsystem,windows src/main.c icon.res -lcomdlg32 -ladvapi32 -lshell32 -luser32 -lgdi32 -lwinhttp -o MOLITOR-Android-Desk.exe
```

The online setup downloads original scrcpy and verifies its pinned SHA-256 checksum. The launcher prefers its local scrcpy directory, then PATH. Setup 0.3 is a preview pending automated build and installation checks and physical USB/recording tests. Older binaries retain their former name and German interface. Existing URLs and internal IDs are retained for compatibility.

MIT license for Tetherlume; scrcpy and dependencies retain their own licenses. Independent software by Marcel Molitor. Android is a trademark of Google LLC. Voluntary support only.
