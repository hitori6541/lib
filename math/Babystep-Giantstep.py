# Source: https://github.com/hitori6541/lib
# File: math\Babystep-Giantstep.py
# Submit: https://atcoder.jp/contests/abc270/submissions/81624782
# Bonus: https://maspypy.com/%e3%83%a2%e3%83%8e%e3%82%a4%e3%83%89%e4%bd%9c%e7%94%a8%e3%81%ab%e9%96%a2%e3%81%99%e3%82%8b%e9%9b%a2%e6%95%a3%e5%af%be%e6%95%b0%e5%95%8f%e9%a1%8c

from math import gcd, isqrt
def discrete_log(c, a, b, m):
    """
    c*a^x = b (mod m) を満たす最小の非負整数 x を返す。
    解なしなら -1。
    m >= 1
    時間・空間計算量: O(sqrt(m))
    """
    a %= m
    b %= m
    c %= m
    t = 0

    # 前処理: c * a^y = b (mod m), x = t + y
    # gcd(a,m)=1 になるまで次数下げ
    while True:
        if c == b:
            return t
        g = gcd(a, m)
        if g == 1:
            break
        if b % g != 0:
            return -1
        m //= g
        b //= g
        c = c * (a // g) % m
        t += 1

    k = isqrt(m - 1) + 1
    """
    - 前処理
    x = t + y
    c * a^y = b (mod m)
    gcd(a,m) = 1

    - BSGS
    c * a^(p*k) = b * a^q
    x = t + pk-q
    """

    # Baby-step: b * a^q -> q
    baby = {}
    v = b
    for q in range(k):
        baby[v] = q
        v = v * a % m

    # Giant-step: c * a^(p*k)
    step = pow(a, k, m)
    v = c
    for p in range(1, k + 1):
        v = v * step % m
        if v in baby:
            return t + p * k - baby[v]

    return -1