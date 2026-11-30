# Fedora terminal configuration

- `fish/config.fish` initializes Starship.
- `fish/functions/` contains optional Fish helper functions.
- `starship.toml` defines the NED-OS prompt.

Copy these files into the matching paths under `~/.config/`. Back up existing files first.

The helpers assume the relevant commands are installed. In particular, `ll`, `la` and `ls` use Eza; `cat` uses Bat; and `update` uses DNF.

No packages are installed and no existing user configuration is overwritten automatically by this repository.
