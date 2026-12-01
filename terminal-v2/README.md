# NED-OS Terminal Configuration

Terminal and shell configuration maintained by NED-OS.

## Current environment
- Terminal emulator: Ptyxis
- Shell: Fish
- Prompt: Starship
- Platform: Fedora Workstation

## Directory structure
- `fish/` - Fish shell configuration, functions and completions.
- `kitty/` - Legacy Kitty configuration, retained for reference.
- `starship.toml` - Starship prompt configuration.

## Notes
- Kitty is not the current terminal emulator.
- Fish universal-variable dumps (`fish_variables`) should not be committed.
- Keep machine-specific settings out of this repository.
- Review configuration changes before applying them to a workstation.
