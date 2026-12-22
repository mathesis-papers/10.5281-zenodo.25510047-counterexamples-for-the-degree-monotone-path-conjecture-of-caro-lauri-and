from functools import lru_cache

@lru_cache(None)
def minimum(r, n, low=1):
    if r == 1:
        return n*n
    high = (n - r*(r-1)//2)//r
    return min(x*x + minimum(r-1, n-x, x+1) for x in range(low, high+1))

def test():
    count = 0
    for r in range(3, 17):
        for m in range(3, r):
            for s in range(3, r):
                sizes = [m+i-(i>=r-s) for i in range(r)]
                total = sum(sizes[-s:])
                if total%2 or 2*r-3*s-2*m+3 <= 0:
                    continue
                n = sum(sizes)
                vertices = [i for i in range(r-s,r) for _ in range(sizes[i])]
                half = total//2
                assert all(a!=b for a,b in zip(vertices[:half],vertices[half:]))
                assert n >= r*(r+3)//2
                gain2 = minimum(r,n)-sum(a*a for a in sizes)-total
                assert 2*gain2 == s*(2*r-3*s-2*m+3) and gain2%2 == 0
                count += 1
    print(count, 'parameter triples with 3 <= r <= 16 verified.')
test()
