"""Helper for gen_it_day12/13: lets answer lines omit the En column (then En = Ru canonical)
and the En aliases (then En aliases = the Latin-script Ru aliases). Line: Ru | ru aliases | share | En | en aliases."""
import re


def fill(block):
    out = []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = [x.strip() for x in line.split("|")]
        while len(p) < 5:
            p.append("")
        if not p[3]:
            p[3] = p[0]
        if not p[4]:
            lat = [a.strip() for a in p[1].split(",") if a.strip() and re.fullmatch(r"[\x00-\x7f]+", a.strip())]
            p[4] = ", ".join(lat)
        out.append(" | ".join(p))
    return "\n".join(out)
