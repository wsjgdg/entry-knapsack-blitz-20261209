import sys


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    if not data:
        return
    t = int(data[pos]); pos += 1
    out = []
    for _ in range(t):
        n = int(data[pos]); w = int(data[pos + 1]); pos += 2
        if n <= 0 or w <= 0:
            out.append("0")
            pos += 2 * max(n, 0)
            continue
        items = []
        for _ in range(n):
            items.append((int(data[pos]), int(data[pos + 1])))
            pos += 2
        dp = [0] * (w + 1)
        for wi, vi in items:
            if wi > w:
                continue
            for cap in range(w, wi - 1, -1):
                cand = dp[cap - wi] + vi
                if cand > dp[cap]:
                    dp[cap] = cand
        out.append(str(dp[w]))
    sys.stdout.write("\n".join(out) + "\n")


main()