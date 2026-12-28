#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys
from pathlib import Path

OPTIONS_FILE = sys.argv[1]
CONFIG_FILE = sys.argv[2]

def fail(message):
    print(f"[Home Media Server] ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)

try:
    with open(OPTIONS_FILE, "r", encoding="utf-8") as handle:
        options = json.load(handle)
except Exception as exc:
    fail(f"Cannot read app options: {exc}")

friendly = str(options.get("friendly_name", "Home Media Server")).strip()
friendly = re.sub(r"[^A-Za-z0-9 ._()-]", "", friendly)[:64].strip()
if not friendly:
    friendly = "Home Media Server"

interface = str(options.get("network_interface", "auto")).strip()
if interface.lower() == "auto":
    result = subprocess.run(
        ["ip", "-o", "route", "show", "default"],
        check=False, capture_output=True, text=True
    )
    match = re.search(r"\bdev\s+(\S+)", result.stdout)
    if not match:
        fail("Cannot detect the LAN interface. Set network_interface manually (for example eth0).")
    interface = match.group(1)

if not re.fullmatch(r"[A-Za-z0-9_.:-]{1,32}", interface):
    fail("Invalid network_interface. Use an interface name such as eth0 or end0.")
if not Path("/sys/class/net", interface).exists():
    fail(f"Network interface '{interface}' does not exist in host network namespace.")

raw_dirs = str(options.get("media_dirs", "/media/tv"))
requested_dirs = [entry.strip() for entry in raw_dirs.split(";") if entry.strip()]
if not requested_dirs:
    fail("media_dirs is empty. Set at least one folder under /media.")

media_dirs = []
for entry in requested_dirs:
    if not entry.startswith("/media/"):
        fail(f"Refusing media path outside /media: {entry}")
    if ".." in Path(entry).parts:
        fail(f"Parent-directory traversal is not allowed: {entry}")
    resolved = os.path.realpath(entry)
    if not resolved.startswith("/media/"):
        fail(f"Resolved path escapes /media: {entry}")
    if not os.path.isdir(resolved):
        fail(f"Media directory does not exist or is not mounted: {entry}")
    if resolved not in media_dirs:
        media_dirs.append(resolved)

inotify = "yes" if bool(options.get("inotify", True)) else "no"
strict_dlna = "yes" if bool(options.get("strict_dlna", False)) else "no"

try:
    notify_interval = int(options.get("notify_interval", 900))
except (TypeError, ValueError):
    fail("notify_interval must be an integer.")
if not 60 <= notify_interval <= 86400:
    fail("notify_interval must be between 60 and 86400 seconds.")

lines = [
    "port=8200",
    f"network_interface={interface}",
    f"friendly_name={friendly}",
    "db_dir=/data/db",
    "log_dir=/data/log",
]
for media_dir in media_dirs:
    lines.append(f"media_dir=PV,{media_dir}")
lines.extend([
    f"inotify={inotify}",
    f"strict_dlna={strict_dlna}",
    f"notify_interval={notify_interval}",
    "wide_links=no",
    "root_container=.",
    "serial=2026122801",
    "model_number=1",
])

Path(CONFIG_FILE).write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"[Home Media Server] DLNA interface: {interface}")
print("[Home Media Server] Published folders:")
for media_dir in media_dirs:
    print(f"  - {media_dir}")
