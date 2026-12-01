#!/bin/sh
grep -aq openabl-menu /dev/block/by-name/abl_a || { mkdir -p /sdcard/holodor_abl; for p in a b; do dd if=/dev/block/by-name/abl_$p of=/sdcard/holodor_abl/abl_$p.img bs=1M; done; }
for d in /mnt/media_rw/*/holodor_abl /storage/*/holodor_abl; do [ -d "$d" ] && [ ! -s "$d/abl_a.img" ] && cp /sdcard/holodor_abl/abl_*.img "$d/"; done
sync
