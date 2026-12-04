#!/bin/sh
# mute.sh: mute every RePal audio stream (老邢, 2026-12-04: a GUI game making noise in the middle of the night is creepy).
# RePal has no mute flag; its stream shows up in PipeWire as "PipeWire ALSA [repal]". Run right after launching a GUI game.
# stream-restore usually remembers the mute for the next launch too, but run it every time anyway.
pactl list sink-inputs | awk '/^Sink Input #/{id=substr($3,2)} /application.name = "PipeWire ALSA \[repal\]"/{print id}' |
while read id; do pactl set-sink-input-mute "$id" 1 && echo "muted repal stream $id"; done
