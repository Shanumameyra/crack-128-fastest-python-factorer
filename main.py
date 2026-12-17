import os, sys
from math import gcd

# deterministic Miller-Rabin bases for n < 2^64
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    # deterministic pseudo-random start derived from n
    seed = (n * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
    while True:
        seed = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        y = seed % n
        seed = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        c = seed % (n - 1) + 1
        m = 256
        g = 1
        r = 1
        q = 1
        ys = y
        x = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        # unlucky polynomial: retry with next seed

SMALL = []
_sieve = bytearray(b"\x01") * 1000
for _i in range(2, 1000):
    if _sieve[_i]:
        SMALL.append(_i)
        step = _i
        start = _i * _i
        if start < 1000:
            _sieve[start:1000:step] = b"\x00" * ((999 - start) // step + 1)

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)

def solve_one(n):
    out = []
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
        if n == 1:
            break
    if n > 1:
        rest = []
        factor(n, rest)
        out.extend(rest)
        out.sort()
    return " ".join(map(str, out))

def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(indir) if f.endswith(".in")]
    except OSError:
        names = []
    if not names:
        return
    name = names[0]
    with open(os.path.join(indir, name), "rb") as fh:
        data = fh.read().split()
    if not data:
        return
    count = int(data[0])
    nums = [int(t) for t in data[1:1 + count]]
    cache = {}
    lines = []
    for n in nums:
        line = cache.get(n)
        if line is None:
            line = solve_one(n)
            cache[n] = line
        lines.append(line)
    text = "\n".join(lines) + "\n"
    outname = name[:-3] + ".out"
    try:
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, outname), "w") as fh:
            fh.write(text)
    except OSError:
        pass

if __name__ == "__main__":
    main()
