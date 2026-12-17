#!/usr/bin/env fish

set -l cyan (set_color cyan)
set -l green (set_color green)
set -l purple (set_color magenta)
set -l reset (set_color normal)
set -l cols (tput cols)
set -l rows (tput lines)
set -l top (math -s0 "$rows / 2 - 6")
if test $top -lt 0
    set top 0
end

function ned_center_line --argument-names line color
    set -l cols (tput cols)
    set -l len (string length -- "$line")
    set -l pad (math -s0 "$cols / 2 - $len / 2")
    if test $pad -lt 0
        set pad 0
    end
    printf "%*s%s%s%s\n" $pad "" $color "$line" (set_color normal)
end

clear
tput cup $top 0

ned_center_line "╔══════════════════════════════════════════╗" $purple
ned_center_line "║           N E D - O S  //  3.0         ║" $purple
ned_center_line "╚══════════════════════════════════════════╝" $purple

printf "\n"
ned_center_line "[BOOT] Initializing terminal environment..." $cyan

set -l bar_row (math "$top + 5")
for pct in 10 25 40 60 80 100
    set -l blocks (math -s0 "$pct / 5")
    set -l empty (math "20 - $blocks")
    set -l filled (string repeat -n $blocks "█")
    set -l blank (string repeat -n $empty "░")
    set -l progress "[$filled$blank] $pct%"
    set -l pad (math -s0 "$cols / 2 - 14")
    if test $pad -lt 0
        set pad 0
    end
    tput cup $bar_row 0
    printf "%*s%s%s%s" $pad "" $cyan "$progress" $reset
    sleep 0.12
end

tput cup (math "$bar_row + 1") 0
printf "\n"
ned_center_line "[ OK ] Fedora environment" $green
ned_center_line "[ OK ] Fish shell" $green
ned_center_line "[ OK ] NED-OS terminal" $green

printf "\n"
ned_center_line ">>> ACCESS GRANTED" $purple
sleep 0.9

# Clear the boot screen before showing the system dashboard.
clear
tput cup 0 0

# The existing Fish function also runs the GitHub contribution display.
fastfetch
