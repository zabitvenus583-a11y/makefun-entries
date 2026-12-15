import os

def main():
    name = os.listdir('/input')[0]
    a = list(map(int, open('/input/' + name, 'rb').read().split()))
    n, m = a[0], a[1]
    if n == 1:
        ans = 0
    else:
        # Pack each edge into one int (w,u,v); sorting ints beats tuples.
        edges = sorted((a[i + 2] << 32) | (a[i] << 16) | a[i + 1]
                       for i in range(2, 2 + 3 * m, 3))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            # find with path halving
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += e >> 32
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write(str(ans) + '\n')

main()
