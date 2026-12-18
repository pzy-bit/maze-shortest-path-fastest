import os


def solve(block):
    # block: bytes of one maze, rows joined by b"\n", no trailing newline.
    nl = block.find(b"\n")
    stride = (nl if nl >= 0 else len(block)) + 1
    # Pad with a wall row above and below; newlines act as walls sideways.
    g = bytearray(b"#" * stride + block + b"\n" + b"#" * stride)
    start = g.find(83)  # S
    goal = g.find(69)  # E
    g[start] = 97  # visited from start
    g[goal] = 98  # visited from goal
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    while front_a and front_b:
        # Expand the smaller frontier by one level.
        if len(front_a) <= len(front_b):
            dist_a += 1
            nxt = []
            append = nxt.append
            for pos in front_a:
                for nb in (pos - 1, pos + 1, pos - stride, pos + stride):
                    c = g[nb]
                    if c == 98:
                        return dist_a + dist_b
                    if c != 35 and c != 10 and c != 97:
                        g[nb] = 97
                        append(nb)
            front_a = nxt
        else:
            dist_b += 1
            nxt = []
            append = nxt.append
            for pos in front_b:
                for nb in (pos - 1, pos + 1, pos - stride, pos + stride):
                    c = g[nb]
                    if c == 97:
                        return dist_a + dist_b
                    if c != 35 and c != 10 and c != 98:
                        g[nb] = 98
                        append(nb)
            front_b = nxt
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answers = [str(solve(block)) for block in data.rstrip(b"\n").split(b"\n\n")]
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write("\n".join(answers) + "\n")


main()
