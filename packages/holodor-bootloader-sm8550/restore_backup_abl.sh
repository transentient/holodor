#!/bin/sh
rm -f /data/local/tmp/rabl
for d in /sdcard /mnt/media_rw/* /storage/*; do p="$d/holodor_abl"; [ -s "$p/abl_a.img" ] && [ -s "$p/abl_b.img" ] && ! grep -aqE 'openabl-menu|ROCKNIX' "$p/abl_a.img" && ln -s "$p" /data/local/tmp/rabl && break; done
for d in /sdcard /mnt/media_rw/* /storage/*; do [ -e /data/local/tmp/rabl ] && break; p="$d/rocknix_abl"; [ -s "$p/abl_a.img" -a -s "$p/abl_b.img" ] && ln -s "$p" /data/local/tmp/rabl && break; done
d=/data/local/tmp/rabl; [ -s "$d/abl_a.img" ] && ! grep -aqE 'openabl-menu|ROCKNIX' "$d/abl_a.img" && [ "$(wc -c < "$d/abl_a.img")" -gt 65536 ] && for p in a b; do dd if="$d/abl_$p.img" of=/dev/block/by-name/abl_$p bs=1M; done; rm -f "$d"
sync
