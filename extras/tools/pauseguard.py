import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
"""Never deadlock a paused game (RePal v0.6.9, HclX/RePal#53).

A step sent while the game is paused never replies, and `resume` queues behind it forever.
`pal.py ... pause` writes PAUSED_FLAG. Importing this module wraps socket.create_connection:
when a tool connects to the game and the flag exists, a separate short connection sends
`resume` first and clears the flag. pal.py sets LAZY = True and resumes per command instead,
so look/shot/think can run while paused.
"""
import json, os, socket

PAUSED_FLAG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "paused.flag")
LAZY = False
_orig = socket.create_connection


def is_paused():
    return os.path.exists(PAUSED_FLAG)


def set_paused(on):
    if on:
        open(PAUSED_FLAG, "w").close()
    elif os.path.exists(PAUSED_FLAG):
        os.remove(PAUSED_FLAG)


def resume_now(addr=("127.0.0.1", 9999)):
    s = _orig(addr, timeout=15)
    f = s.makefile("r", encoding="utf-8")
    f.readline()  # hello
    s.sendall(b"resume\n")
    json.loads(f.readline())
    s.close()
    set_paused(False)


def _guarded(addr, *a, **kw):
    if not LAZY and tuple(addr)[1] == 9999 and is_paused():
        resume_now(tuple(addr))
    return _orig(addr, *a, **kw)


socket.create_connection = _guarded
