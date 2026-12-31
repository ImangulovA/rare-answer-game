"""Helper for gen_it_day14..17: fills an empty English column of an answer line with the canonical name, and keeps
the first (leader) share fixed when the block sums to more than 0.93 (the other shares are scaled down), so the
leader stays above 0.158 (verify needs a step 1-3 answer).

Answer line: Ru | ru aliases | share | En | en aliases. If the En field is empty, it is set to Ru.
"""


def fill(block, cap=0.9):
    rows = []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = [x.strip() for x in line.split("|")]
        while len(p) < 5:
            p.append("")
        if not p[3]:
            p[3] = p[0]
        rows.append(p)
    tot = sum(float(r[2]) for r in rows if r[2])
    if tot > cap and rows[0][2]:
        lead = float(rows[0][2])
        f = (cap - lead) / (tot - lead)
        for r in rows[1:]:
            if r[2]:
                r[2] = f"{float(r[2]) * f:.3g}"
    return "\n".join(" | ".join(r) for r in rows)
