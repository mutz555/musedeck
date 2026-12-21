#!/bin/bash
# Watchdog muse2api (Altare). Restart kalau proses mati.
# PENTING: jangan pakai `pgrep -f "uvicorn app:app ..."` — pola itu ikut match
# command shell/SSH mana pun yang memuat string tersebut, sehingga watchdog
# mengira service masih hidup padahal sudah mati. Instead: cek argv proses.
cd /root/muse2api || exit 0

PIDFILE=/root/muse2api/server.pid

is_running() {
  # Car proses yang argv-nya persis: <python> -m uvicorn app:app --host 127.0.0.1 --port 18610
  python3 - <<'PY'
import os, sys

want_prefix = ("app:app",)
for entry in os.listdir("/proc"):
    if not entry.isdigit():
        continue
    try:
        with open(f"/proc/{entry}/cmdline", "rb") as fh:
            argv = fh.read().split(b"\0")
    except OSError:
        continue
    argv = [a.decode("utf-8", "replace") for a in argv if a]
    if len(argv) < 6:
        continue
    exe = os.path.basename(argv[0])
    if not exe.startswith("python"):
        continue
    if argv[1] != "-m" or argv[2] != "uvicorn" or argv[3] != "app:app":
        continue
    if "--port" not in argv:
        continue
    try:
        port = argv[argv.index("--port") + 1]
    except IndexError:
        continue
    if port != "18610":
        continue
    print(entry)
    sys.exit(0)
sys.exit(1)
PY
}

if is_running >/dev/null 2>&1; then
  exit 0
fi

rm -f "$PIDFILE"
set -a; . /root/muse2api/.env; set +a
setsid /root/muse2api/venv/bin/python -m uvicorn app:app --host 127.0.0.1 --port 18610 >> /root/muse2api/server.log 2>&1 < /dev/null &
echo $! > "$PIDFILE"
