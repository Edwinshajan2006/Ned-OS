# Ptyxis Fullscreen Startup

NED-OS uses Ptyxis with Fish, Starship and Fastfetch.

To make the default Ptyxis launcher open a fullscreen window without editing the system desktop file, create a user-level override:

```fish
mkdir -p ~/.local/share/applications
sed \
    -e 's|^Exec=ptyxis$|Exec=ptyxis --fullscreen|' \
    -e 's|^Exec=ptyxis --new-window$|Exec=ptyxis --new-window --fullscreen|' \
    /usr/share/applications/org.gnome.Ptyxis.desktop \
    > ~/.local/share/applications/org.gnome.Ptyxis.desktop
update-desktop-database ~/.local/share/applications
```

The interactive Fish startup hook in `fish/conf.d/ned-startup.fish` runs the NED-OS boot animation. The animation is centred, displays the progress sequence and status checks, shows ACCESS GRANTED, clears the terminal, and then calls the existing `fastfetch` function.

Copy the boot script to `~/.config/fish/scripts/ned-boot.fish` and the startup hook to `~/.config/fish/conf.d/ned-startup.fish`. Keep the existing Fastfetch function so its GitHub contribution display remains available.

The launcher override affects the default Ptyxis application entry and new windows. Tabs and preferences retain their normal actions.
