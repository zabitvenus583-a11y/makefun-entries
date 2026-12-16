import os
import sys
sys.setrecursionlimit(10000)

def bipartite_cover(adj, n):
    """Return exact min cover size if bipartite (Koenig), else None."""
    color = [-1] * n
    left = []
    for s in range(n):
        if color[s] != -1 or not adj[s]:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            if color[u] == 0:
                left.append(u)
            m = adj[u]
            while m:
                b = m & -m
                v = b.bit_length() - 1
                m ^= b
                if color[v] == -1:
                    color[v] = color[u] ^ 1
                    stack.append(v)
                elif color[v] == color[u]:
                    return None
    match_r = [-1] * n
    def aug(u, seen):
        m = adj[u]
        while m:
            b = m & -m
            v = b.bit_length() - 1
            m ^= b
            if seen[v]:
                continue
            seen[v] = True
            if match_r[v] == -1 or aug(match_r[v], seen):
                match_r[v] = u
                return True
        return False
    return sum(1 for u in left if aug(u, [False] * n))

def max_clique_size(adj, n):
    """Tomita MCQ branch-and-bound; adj = complement adjacency bitmasks."""
    best = [0]
    # greedy initial clique
    cand = (1 << n) - 1
    c = 0
    while cand:
        b = cand & -cand
        v = b.bit_length() - 1
        c += 1
        cand &= adj[v]
    best[0] = c

    def color_sort(P):
        # Greedy coloring; returns vertices and color bounds, ascending.
        verts = []
        bounds = []
        color = 0
        rest = P
        while rest:
            color += 1
            avail = rest
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                verts.append(v)
                bounds.append(color)
                rest ^= b
                avail &= ~b
                avail &= ~adj[v]
        return verts, bounds

    def expand(depth, P):
        verts, bounds = color_sort(P)
        for i in range(len(verts) - 1, -1, -1):
            if depth + bounds[i] <= best[0]:
                return
            v = verts[i]
            newP = P & adj[v]
            if newP:
                expand(depth + 1, newP)
            elif depth + 1 > best[0]:
                best[0] = depth + 1
            P &= ~(1 << v)
    expand(0, (1 << n) - 1)
    return best[0]

def branch_reduce(adj, full):
    """Exact min vertex cover by branch-and-reduce with matching bound."""
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def solve(mask):
        # Reductions: isolated vertices drop; degree-1 -> take neighbour.
        added = 0
        while True:
            # strip isolated
            m = mask
            changed = False
            while m:
                b = m & -m
                v = b.bit_length() - 1
                m ^= b
                deg_mask = adj[v] & mask
                if not deg_mask:
                    mask ^= b
                    changed = True
                elif deg_mask & (deg_mask - 1) == 0:
                    u = deg_mask.bit_length() - 1
                    added += 1
                    mask &= ~(1 << u)
                    mask &= ~b
                    changed = True
                    break
            if not mask:
                return added
            if not changed:
                break
        # Lower bound: greedy maximal matching.
        used = 0
        lb = 0
        m = mask
        maxv = -1
        maxdeg = -1
        while m:
            b = m & -m
            v = b.bit_length() - 1
            m ^= b
            nb = adj[v] & mask
            d = nb.bit_count()
            if d > maxdeg:
                maxdeg = d
                maxv = v
            if not (used >> v) & 1:
                cand = nb & ~used
                if cand:
                    u = (cand & -cand).bit_length() - 1
                    used |= (1 << v) | (1 << u)
                    lb += 1
        # Branch on max-degree vertex: take it, or take all neighbours.
        v = maxv
        take_v = 1 + solve(mask & ~(1 << v))
        if take_v == lb:
            return added + take_v
        neigh = adj[v] & mask
        take_n = neigh.bit_count() + solve(mask & ~neigh & ~(1 << v))
        return added + (take_v if take_v < take_n else take_n)

    return solve(full)

def min_cover(adj, n):
    verts = [v for v in range(n) if adj[v]]
    if not verts:
        return 0
    # Relabel to active vertices only.
    idx = {v: i for i, v in enumerate(verts)}
    k = len(verts)
    a = [0] * k
    edges = 0
    for v in verts:
        m = 0
        mm = adj[v]
        while mm:
            b = mm & -mm
            m |= 1 << idx[b.bit_length() - 1]
            mm ^= b
        a[idx[v]] = m
        edges += m.bit_count()
    edges //= 2
    bc = bipartite_cover(a, k)
    if bc is not None:
        return bc
    density = 2.0 * edges / (k * (k - 1)) if k > 1 else 0
    if density > 0.30:
        comp = [((1 << k) - 1) & ~a[v] & ~(1 << v) for v in range(k)]
        return k - max_clique_size(comp, k)
    return branch_reduce(a, (1 << k) - 1)

def main():
    name = os.listdir('/input')[0]
    data = list(map(int, open('/input/' + name, 'rb').read().split()))
    pos = 1
    out = []
    for _ in range(data[0]):
        n, m = data[pos], data[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u, v = data[pos], data[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(min_cover(adj, n)))
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')

main()
