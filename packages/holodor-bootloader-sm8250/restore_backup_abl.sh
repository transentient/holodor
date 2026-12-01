#!/bin/sh
for d in /sdcard /mnt/media_rw/* /storage/*; do [ -s "$d/holodor_abl/abl_a.img" ] && [ -s "$d/holodor_abl/abl_b.img" ] && for p in a b; do dd if="$d/holodor_abl/abl_$p.img" of=/dev/block/by-name/abl_$p bs=1M; done && break; done
for d in /sdcard /mnt/media_rw/* /storage/*; do [ -s "$d/rocknix_abl/abl_a.img" ] && [ -s "$d/rocknix_abl/abl_b.img" ] && for p in a b; do dd if="$d/rocknix_abl/abl_$p.img" of=/dev/block/by-name/abl_$p bs=1M; done && break; done
sync
