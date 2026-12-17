"""Block the engine's `goto` command for every tool that imports this module.

Why (老邢, 2026-12-16): `goto` pathfinds with map knowledge the player can't see
(--obs fair), so it walks to places a blind player couldn't reach and can't walk back
from. S74 ended on the s161 north ledge that way, which led S75 to load a save
without approval. A "max 3 steps" rule was broken several times, so the command is
now refused here instead of being left to discipline.

Walk with direction steps instead: `ne 3`, `sw 1`, ... (nav.py turns its path into
those). `talk <id>` still walks the last few cells to an NPC by itself.
"""
import socket

MSG = "goto is disabled (老邢, 2026-12-16): use direction steps like 'ne 3'; see nogoto.py"


def _check(data):
    try:
        text = bytes(data).decode("utf-8", "replace")
    except Exception:
        return
    for line in text.splitlines():
        if line.strip().split(" ", 1)[0].lower() == "goto":
            raise RuntimeError(MSG + f" (blocked: {line.strip()!r})")


_send, _sendall = socket.socket.send, socket.socket.sendall


def _guard_send(self, data, *a):
    _check(data)
    return _send(self, data, *a)


def _guard_sendall(self, data, *a):
    _check(data)
    return _sendall(self, data, *a)


socket.socket.send = _guard_send
socket.socket.sendall = _guard_sendall
