"""Helpers for the IT Edition day generators of days 26-30 (name ends with _d26_30 by assignment: see it_help_d26_30).

- cand(pid): RU/EN text and note taken word for word from content/it/candidates_days7-30.json;
- mk(block, ...): fills the English columns of a short answer line, so Latin names need not be repeated:
      Ru | ru aliases | share [| En | en aliases]
  empty En -> En = Ru; empty en aliases (with En == Ru) -> the ASCII aliases of the Ru column;
  opt: pre=("np.", ...) adds aliases "<pre><canonical>" and ("()" call form) "<canonical>()" when call=True;
- Q(...): P() from it_gen_lib with texts from the candidates file.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from it_gen_lib import P, write_day  # noqa: E402,F401

_HERE = os.path.dirname(os.path.abspath(__file__))
_CAND = os.path.join(_HERE, "..", "..", "content", "it", "candidates_days7-30.json")
_D = json.load(open(_CAND, encoding="utf-8"))
_L = _D if isinstance(_D, list) else _D.get("candidates", _D)
_BY = {q["id"]: q for q in _L}


def cand(pid):
    q = _BY[pid]
    return q["text_ru"], q["note_ru"], q["text"], q["note"]


def mk(block, pre=(), call=False):
    out = []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = [x.strip() for x in line.split("|")]
        while len(p) < 5:
            p.append("")
        c = p[0]
        al = [a.strip() for a in p[1].split(",") if a.strip()]
        for pf in pre:
            al.append(pf + c.lower())
        if call:
            al.append(c.lower() + "()")
        if not p[3]:
            p[3] = c
            if not p[4]:
                p[4] = ", ".join(a for a in al if a.isascii())
        p[1] = ", ".join(al)
        out.append(" | ".join(p))
    return "\n".join(out)


def Q(pid, strip, en_strip, block, rows, hint, en_hint, golden, pre=(), call=False):
    t, n, et, en = cand(pid)
    return P(pid, t, n, et, en, strip, en_strip, mk(block, pre, call), rows, hint, en_hint, golden)
