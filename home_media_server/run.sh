#!/bin/sh
set -eu

echo "[Home Media Server] Preparing ReadyMedia configuration..."

# /data is mounted at runtime (owned by root): create the folders now, not at build time
mkdir -p /data/db /data/log /run/minidlna
chown -R minidlna:minidlna /data/db /data/log /run/minidlna

python3 /generate_config.py /data/options.json /run/minidlna/minidlna.conf

echo "[Home Media Server] Starting ReadyMedia as unprivileged user 'minidlna'."
exec su-exec minidlna:minidlna minidlnad -S \
  -P /run/minidlna/minidlna.pid \
  -f /run/minidlna/minidlna.conf
