import os
from json import loads


def solve(data):
    # The input format is plain decimal integers separated by single spaces
    # and newlines, so it becomes a JSON array by swapping the separators;
    # the C JSON parser then converts every integer faster than int() calls.
    nums = loads(b"[" + data.replace(b" ", b",").replace(b"\n", b",").rstrip(b",") + b"]")
    n = nums[0]
    if n == 1:
        return "0"
    if nums[1] < n - 1:
        return "-1"
    it = iter(nums[2:])
    # Pack each edge into one integer, weight in the high bits and the two
    # endpoints (each below 50000, so 16 bits) below it: sorting plain
    # integers is much cheaper than sorting tuples.
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    sample = nums[4::291]
    if sample and max(sample) - min(sample) <= 16:
        weights = nums[4::3]
        lo = min(weights)
        hi = max(weights)
        if hi - lo <= 16:
            # Few distinct weights: bucket by weight instead of sorting.
            buckets = [[] for _ in range(hi - lo + 1)]
            for e in edges:
                buckets[(e >> 32) - lo].append(e)
            edges = [e for bucket in buckets for e in bucket]
        else:
            edges.sort()
    else:
        edges.sort()
    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += e >> 32
        taken += 1
        if taken == need:
            return str(total)
    return "-1"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write(solve(data) + "\n")


if __name__ == "__main__":
    main()
