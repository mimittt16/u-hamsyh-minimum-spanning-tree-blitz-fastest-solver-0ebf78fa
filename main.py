import os

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
with open(os.path.join(in_dir, name), "rb") as f:
    data = f.read()

# Peek at "n m" first: trivial cases skip parsing the whole graph.
head = data[:24].split()
n = int(head[0])
m = int(head[1])
if n == 1:
    ans = 0
elif m < n - 1:
    ans = -1
else:
    a = list(map(int, data.split()))
    # Pack each edge into one int (w < 2^62, u/v < 50000 < 2^16):
    # sorting plain ints beats sorting tuples.
    edges = [(w << 32) | (u << 16) | v
             for w, u, v in zip(a[4::3], a[2::3], a[3::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    used = 0
    need = n - 1
    for k in edges:
        ru = (k >> 16) & 65535
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = k & 65535
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += k >> 32
            used += 1
            if used == need:
                break
    ans = total if used == need else -1

out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open(os.path.join(out_dir, out_name), "w") as f:
    f.write(str(ans) + "\n")
