import os
from math import gcd, prod

# Sieve small primes; their product lets one C-level gcd strip small factors.
_lim = 1000
_sieve = bytearray(b'\x01') * (_lim + 1)
_sieve[0:2] = b'\x00\x00'
for _i in range(2, int(_lim ** .5) + 1):
    if _sieve[_i]:
        _sieve[_i * _i::_i] = b'\x00' * len(_sieve[_i * _i::_i])
PRIMES = [i for i in range(_lim + 1) if _sieve[i]]
PRIMORIAL = prod(PRIMES)

# Deterministic Miller-Rabin bases for n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard(n):
    """Brent's rho with batched gcd; deterministic polynomial sequence."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)

def solve_one(x):
    out = []
    g = gcd(x, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if g == 1 or x == 1:
                break
            if g % p == 0:
                g //= p
                while x % p == 0:
                    out.append(p)
                    x //= p
    if x > 1:
        factor(x, out)
    out.sort()
    return ' '.join(map(str, out))

def main():
    name = os.listdir('/input')[0]
    data = list(map(int, open('/input/' + name, 'rb').read().split()))
    cache = {}
    lines = []
    for x in data[1:1 + data[0]]:
        r = cache.get(x)
        if r is None:
            r = cache[x] = solve_one(x)
        lines.append(r)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write('\n'.join(lines) + '\n')

main()
