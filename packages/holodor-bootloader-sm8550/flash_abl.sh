#!/bin/sh
grep -aqE 'openabl-menu|ROCKNIX' /dev/block/by-name/abl_a || { mkdir -p /sdcard/holodor_abl; for p in a b; do [ -s /sdcard/holodor_abl/abl_$p.img ] || dd if=/dev/block/by-name/abl_$p of=/sdcard/holodor_abl/abl_$p.img bs=1M; done; }
for d in /mnt/media_rw/*/holodor_abl /storage/*/holodor_abl; do [ -d "$d" ] && [ ! -s "$d/abl_a.img" ] && [ -s /sdcard/holodor_abl/abl_a.img ] && cp /sdcard/holodor_abl/abl_*.img "$d/"; done
for d in /mnt/media_rw/*/holodor_abl /storage/*/holodor_abl; do [ -d "$d" ] && mkdir -p /sdcard/holodor_abl && cp -f "$d"/*.elf "$d"/*.sh "$d"/*.apk /sdcard/holodor_abl/; done
rm -f /data/local/tmp/abl.elf; for d in /mnt/media_rw/* /storage/* /sdcard; do e="$d/holodor_abl/abl_signed-SM8550.elf"; [ -s "$e" ] && [ "$(wc -c < "$e")" -gt 200000 ] && cp "$e" /data/local/tmp/abl.elf && break; done
getprop ro.board.platform | grep -qiE 'kalama|sm8550|qcs8550' && [ -s /data/local/tmp/abl.elf ] && for p in a b; do dd if=/data/local/tmp/abl.elf of=/dev/block/by-name/abl_$p bs=1M; done; rm -f /data/local/tmp/abl.elf
D=/dev/block/by-name/devinfo; O=$(grep -abo OablSettings $D); O=${O%%:*}; [ "${O:-0}" -ge 2456 ] && B=$(dd if=$D bs=1 skip=$((O+58)) count=1|od -An -tu1) && printf "\\$(printf %03o $(((B&252)|1)))"|dd of=$D bs=1 seek=$((O+58))
D=/dev/block/by-name/devinfo; O=$(grep -abo OablSettings $D); O=${O%%:*}; [ "${O:-0}" -ge 2456 ] && B=$(dd if=$D bs=1 skip=$((O+60)) count=1|od -An -tu1) && printf "\\$(printf %03o $(((B&248)|1)))"|dd of=$D bs=1 seek=$((O+60))
D=/dev/block/by-name/devinfo; for k in BootMode:0 BootSourceMode:1; do O=$(grep -abo ${k%:*} $D); O=${O%%:*}; [ "${O:-0}" -ge 2456 ] && printf "\\x0${k#*:}"|dd of=$D bs=1 seek=$((O+56)); done
for d in /mnt/media_rw/* /storage/* /sdcard; do a="$d/holodor_abl/BootHolodor.apk"; [ -s "$a" ] && cp "$a" /data/local/tmp/bh.apk && chmod 644 /data/local/tmp/bh.apk && break; done
[ -s /data/local/tmp/bh.apk ] && { pm install -r /data/local/tmp/bh.apk || { pm uninstall org.holodor.boot; pm install /data/local/tmp/bh.apk; }; rm -f /data/local/tmp/bh.apk; }
sync
