# NED-OS for Fedora

Personal Fedora workstation configuration for GNOME, Wayland, Fish and Hyprland.

## Before installing

Run commands from the root of the cloned NED-OS repository. Back up existing configuration files before replacing them.

These instructions copy configuration files only. They do not install packages or modify system-wide settings.

## Fastfetch

```bash
mkdir -p ~/.config/fastfetch
cp Fedora/fastfetch/config.jsonc Fedora/fastfetch/ned.txt ~/.config/fastfetch/
fastfetch
```

The configuration expects the logo at `~/.config/fastfetch/ned.txt`.

## Fish and Starship

```bash
mkdir -p ~/.config/fish/functions
cp Fedora/terminal/fish/config.fish ~/.config/fish/config.fish
cp Fedora/terminal/fish/functions/*.fish ~/.config/fish/functions/
cp Fedora/terminal/starship.toml ~/.config/starship.toml
```

The helpers use Eza, Bat, iproute and DNF. Install required dependencies separately. Start a new Fish shell to activate the configuration.

## GitHub contribution dashboard

```bash
mkdir -p ~/.local/bin ~/.config/fish/functions
cp Fedora/terminal/scripts/github-fastfetch.py ~/.local/bin/
cp Fedora/terminal/fish/functions/fastfetch.fish ~/.config/fish/functions/
```

Uses public GitHub contribution data. Requires Python and internet access; no GitHub token is needed.

## Hyprland and Waybar

The repository includes a separate Hyprland desktop configuration:

- `Hyprland/hyprland/hyprland.lua` - Hyprland configuration.
- `Hyprland/waybar/config.jsonc` - Waybar configuration.
- `Hyprland/waybar/style.css` - Waybar styling.
- `Hyprland/README.md` - features, keybindings and restore instructions.

See [Hyprland README](Hyprland/README.md) before installing.

## Important

- Back up existing configuration before copying files.
- Review scripts and configuration before running them.
- GNOME and Hyprland are separate desktop environments.
- No packages are installed automatically.
