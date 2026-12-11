"""Minimum spanning tree solver (Kruskal + union-find, exact integers).

Reads the single graph in /input/<id>.in and writes the exact MST total
weight, or -1 when the graph is not connected, to /output/<id>.out.
Python 3.13, standard library only.
"""

import os

# In the grader's containers these mounts are /input and /output; on the
# process driver the same directories are handed over through these
# variables, so read them from the environment with the same fallback.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    if m == 0:
        return -1
    edges = []
    append = edges.append
    # Each edge line is u, v, w. Loops can never join a spanning tree.
    for i in range(2, 2 + 3 * m, 3):
        u = nums[i]
        v = nums[i + 1]
        if u != v:
            append((nums[i + 2], u, v))
    edges.sort()
    parent = list(range(n))
    par = parent
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find with path halving, inlined for speed.
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    name = names[0]
    case = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
