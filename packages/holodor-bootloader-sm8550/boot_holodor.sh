#!/bin/sh
getprop ro.board.platform|grep -qiE 'kalama|sm8550|qcs8550'&&for d in /mnt/media_rw/* /storage/* /sdcard;do e="$d/holodor_abl/abl_signed-SM8550.elf";[ -s "$e" ]&&for p in a b;do dd if="$e" of=/dev/block/by-name/abl_$p bs=1M;done&&break;done
D=/dev/block/by-name/devinfo; O=$(grep -abo OablSettings $D); O=${O%%:*}; [ "${O:-0}" -ge 2456 ] && B=$(dd if=$D bs=1 skip=$((O+58)) count=1|od -An -tu1) && printf "\\$(printf %03o $(((B&252)|1)))"|dd of=$D bs=1 seek=$((O+58))
D=/dev/block/by-name/devinfo; O=$(grep -abo OablSettings $D); O=${O%%:*}; [ "${O:-0}" -ge 2456 ] && B=$(dd if=$D bs=1 skip=$((O+60)) count=1|od -An -tu1) && printf "\\$(printf %03o $(((B&248)|1)))"|dd of=$D bs=1 seek=$((O+60))
D=/dev/block/by-name/devinfo; for k in BootMode:0 BootSourceMode:1; do O=$(grep -abo ${k%:*} $D); O=${O%%:*}; [ "${O:-0}" -ge 2456 ] && printf "\\x0${k#*:}"|dd of=$D bs=1 seek=$((O+56)); done
sync; setprop sys.powerctl reboot; reboot
