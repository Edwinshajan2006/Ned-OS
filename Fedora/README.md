# NED-OS for Fedora

Current Fedora workstation configuration for Fedora Workstation with GNOME, Wayland and Fish.

## Fastfetch

Install the NED-OS Fastfetch configuration and logo:

```bash
mkdir -p ~/.config/fastfetch
cp Fedora/fastfetch/config.jsonc Fedora/fastfetch/ned-logo.txt ~/.config/fastfetch/
fastfetch
```

## Fish and Starship

The `terminal/` folder contains Fish configuration, helper functions and the Starship prompt.

Install the Fish configuration and functions:

```bash
mkdir -p ~/.config/fish/functions
cp Fedora/terminal/fish/config.fish ~/.config/fish/config.fish
cp Fedora/terminal/fish/functions/*.fish ~/.config/fish/functions/
cp Fedora/terminal/starship.toml ~/.config/starship.toml
```

The Fish helpers use `eza`, `bat`, `iproute` and `ss`. Install those tools before using the matching helpers. The `update` function uses Fedora's DNF package manager.

To activate the configuration, start a new Fish shell. Back up any existing Fish or Starship configuration before copying these files.

This is a configuration copy, not a system installer. It does not install packages or modify system settings.
