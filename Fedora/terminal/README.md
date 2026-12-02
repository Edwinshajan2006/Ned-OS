# Fedora terminal configuration

- `fish/config.fish` initializes Starship.
- `fish/functions/` contains Fish helper functions, including Fastfetch integration.
- `scripts/github-fastfetch.py` displays GitHub contribution statistics.
- `starship.toml` defines the NED-OS prompt.

The GitHub dashboard uses public contribution data and Python standard library. It requires internet access but no GitHub token.

Copy files into their matching locations under `~/.config/` and `~/.local/bin/`. Back up existing files first.

The helpers use Eza, Bat, iproute and DNF. No packages are installed automatically.
