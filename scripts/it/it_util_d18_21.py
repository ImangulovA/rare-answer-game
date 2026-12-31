"""Helper for gen_it_day18..21: set the leader share and scale all other shares of an answer block."""


def tune(block, leader, factor):
    out = []
    first = True
    for line in block.strip("\n").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            out.append(line)
            continue
        p = line.split("|")
        sh = float(p[2])
        p[2] = " %s " % (leader if first else float("%.3g" % (sh * factor)))
        first = False
        out.append("|".join(p))
    return "\n".join(out)
