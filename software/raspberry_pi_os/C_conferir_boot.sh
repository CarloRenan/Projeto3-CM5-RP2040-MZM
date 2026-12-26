#!/bin/sh
# Apenas leitura. Execute no CM5 depois da partida a frio.
printf '\nVersão do Linux e linha de comando\n'
uname -r
cat /proc/cmdline
if command -v vcgencmd >/dev/null; then
    vcgencmd bootloader_version
    vcgencmd bootloader_config | grep -E '^(DISABLE_HDMI|HDMI_DELAY|BOOT_UART)=' || :
fi
for d in /sys/class/drm/card*-HDMI-A-*; do
    [ -r "$d/status" ] || continue
    printf '\n%s\n' "$d"
    cat "$d/status"
    [ ! -r "$d/enabled" ] || cat "$d/enabled"
    [ ! -r "$d/modes" ] || cat "$d/modes"
    [ ! -r "$d/edid" ] || wc -c < "$d/edid"
done
if command -v kmsprint >/dev/null; then kmsprint; fi
printf '\nRegistro do kernel deste boot\n'
journalctl -b -k --no-pager | grep -Ei 'fbcon|drm|vc4|hdmi|edid|console.*enabled' || :
