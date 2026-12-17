if status is-interactive
    and not set -q NED_FASTFETCH_MODE
    fish ~/.config/fish/scripts/ned-boot.fish
end
