# NED-OS Utility Scripts

This directory contains small shell utilities used by the NED-OS desktop setup. The scripts are independent entry points; they are not a system installer.

> **Platform note:** Several scripts in this directory target an XFCE/X11 session. They are not interchangeable with the current Fedora GNOME/Wayland setup. Check the requirements below before running them.

## Script reference

| Script | Purpose | Main requirement |
|---|---|---|
| `battery-status.sh` | Prints the battery percentage and charging state for `BAT0`. | Linux power-supply sysfs |
| `volume-status.sh` | Prints the default audio sink volume or muted state. | PipeWire `wpctl` |
| `wifi-status.sh` | Prints the signal strength of the active Wi-Fi connection. | NetworkManager `nmcli` |
| `ned-wifi-status.sh` | Displays Wi-Fi radio, interface, connection state, network and signal. | NetworkManager `nmcli` |
| `ned-wifi-on.sh` | Enables the NetworkManager Wi-Fi radio. | NetworkManager `nmcli` |
| `ned-wifi-off.sh` | Disables the NetworkManager Wi-Fi radio. | NetworkManager `nmcli` |
| `ned-wallpaper.sh` | Sets or prints the configured NED-OS wallpaper path. | XFCE `xfconf-query`; optional `xfdesktop` |
| `ned-os-start.sh` | Starts the legacy XFCE desktop components and records startup output. | XFCE/X11, Plank, Eww, Conky, `wmctrl`, `xprop` |
| `workspace.sh` | Switches to workspace indexes 0–3. | X11 `wmctrl` |
| `workspace-hotkeys.sh` | Maps arguments 1–4 to workspace indexes 0–3. | X11 `wmctrl` |

## Usage

Run a script from the repository root, for example:

```bash
bash scripts/battery-status.sh
bash scripts/volume-status.sh
bash scripts/wifi-status.sh
bash scripts/ned-wifi-status.sh
```

Enable or disable Wi-Fi:

```bash
bash scripts/ned-wifi-on.sh
bash scripts/ned-wifi-off.sh
```

Set the wallpaper or print the wallpaper path:

```bash
bash scripts/ned-wallpaper.sh set
bash scripts/ned-wallpaper.sh path
```

Switch workspaces (X11 sessions only):

```bash
bash scripts/workspace.sh 0
bash scripts/workspace-hotkeys.sh 1
```

## Dependencies and limitations

- Install dependencies using your distribution's package manager; these scripts do not install packages.
- Wi-Fi scripts require NetworkManager and `nmcli`.
- Volume status requires PipeWire's `wpctl`.
- Workspace switching and the legacy startup script use X11 utilities and should not be expected to work in a native Wayland session.
- `ned-wallpaper.sh` uses XFCE settings and is intended for XFCE, not GNOME.
- `battery-status.sh` currently reads `/sys/class/power_supply/BAT0`; systems with a different battery device name may report `BAT --`.
- Review each script before adding it to autostart or binding it to a keyboard shortcut.

## Safety

The Wi-Fi scripts change the radio state. The wallpaper script changes desktop settings. The startup script launches desktop processes and writes its log to `~/NED-OS/ned-os-start.log`. Run only the scripts relevant to your desktop environment.
