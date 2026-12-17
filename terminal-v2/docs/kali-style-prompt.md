# NED-OS Terminal Color Configuration

The NED-OS terminal uses a Kali-inspired color palette while retaining the NED-OS identity.

## Starship prompt

- Identity segment: pink background with navy bold text, displaying `user ㉿ os`.
- Directory segment: orange background with navy text.
- Git branch and status: cyan background with navy text.
- Clock: blue background with navy text.
- Prompt symbol: cyan on success and pink on error.

The prompt keeps the current directory, Git branch/status and clock dynamic.

## Fish syntax highlighting

| Setting | Color | Purpose |
|---|---|---|
| `fish_color_command` | `#27e7d7` | Commands |
| `fish_color_autosuggestion` | `#3465A4` | Autosuggestions |
| `fish_color_param` | `#5da9ff` | Parameters |
| `fish_color_error` | `#ff5c5c` | Invalid syntax and commands |

## Installation

Copy `starship.toml` to `~/.config/starship.toml` and `fish/conf.d/ned-colors.fish` to `~/.config/fish/conf.d/ned-colors.fish`.

Restart Fish or reload the configuration. Existing Fish functions, Fastfetch and GitHub contribution display are independent of these color settings.
