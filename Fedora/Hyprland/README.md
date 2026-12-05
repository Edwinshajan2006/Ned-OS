# NED-OS | Hyprland Desktop

Personal Hyprland desktop configuration for NED-OS on Fedora Linux.

## Structure

- `hyprland/hyprland.lua` - Hyprland configuration
- `waybar/config.jsonc` - Status bar modules
- `waybar/style.css` - Status bar styling
- `SETUP-COMMANDS.txt` - Installation command history

## Components

| Component | Purpose |
|---|---|
| Hyprland | Wayland compositor |
| Waybar | Status bar |
| Wofi | Application launcher |
| Ptyxis | Terminal |
| Nautilus | File manager |
| pavucontrol | Audio control |

## Features

- Cyan active window borders
- Rounded corners, shadows and blur
- Window animations
- Dwindle tiling layout
- Workspace navigation
- Three-finger workspace gestures
- Waybar autostart
- Audio and brightness shortcuts

## Keybindings

| Shortcut | Action |
|---|---|
| Super + Q | Terminal |
| Super + C | Close window |
| Super + E | File manager |
| Super + R | Application launcher |
| Super + V | Toggle floating |
| Super + M | Exit Hyprland |
| Super + P | Pseudo mode |
| Super + J | Toggle split |
| Super + Arrow | Change focus |
| Super + 1-0 | Switch workspace |
| Super + Shift + 1-0 | Move window |
| Super + S | Special workspace |

## Dependencies

- brightnessctl
- playerctl

## Restore

```bash
mkdir -p ~/.config/hypr ~/.config/waybar

cp Fedora/Hyprland/hyprland/hyprland.lua ~/.config/hypr/
cp Fedora/Hyprland/waybar/config.jsonc ~/.config/waybar/
cp Fedora/Hyprland/waybar/style.css ~/.config/waybar/

```

## Platform

Fedora Linux with Hyprland Lua configuration.
