# Source: https://github.com/hitori6541/lib
# File: data_structure/interval_set.py
# Split rule: https://github.com/tatyam-prime/SortedSet/blob/main/SortedSet.py
# Original license: The Unlicense - https://github.com/tatyam-prime/SortedSet/blob/main/LICENSE

from bisect import bisect_left, bisect_right
from typing import Optional

class IntervalSet:
    """Integer intervals [l, r). No global rebuild.
    len = interval count, cnt = covered length. Updates return signed length change.
    get/lt/le/gt/ge return the interval containing the matching integer or None.
    """
    a: list[list[int]]
    size: int
    cnt: int

    def __init__(self):
        self.a = []
        self.size = 0
        self.cnt = 0

    def __len__(self):
        return self.size

    def __iter__(self):
        for a in self.a:
            for i in range(0, len(a), 2):
                yield a[i], a[i+1]

    def __str__(self):
        return str(list(self))

    def __repr__(self):
        return str(self)

    def _bucket(self, x):
        # First bucket ending at or beyond x, falling back to the last.
        lo, hi = 0, len(self.a) - 1
        while lo < hi:
            mid = (lo + hi) >> 1
            if self.a[mid][-1] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def _update(self, l, r, add):
        if l >= r:
            return 0
        buckets = self.a
        if not buckets:
            if not add:
                return 0
            buckets.append([l, r])
            self.size = 1
            self.cnt = r - l
            return self.cnt

        p = self._bucket(l)
        a = buckets[p]
        q = p if r <= a[-1] else self._bucket(r)
        b = buckets[q]
        i = bisect_left(a, l)
        j = bisect_right(b, r)
        # Round outwards to whole pairs, including touching intervals.
        new: list[int] = []
        if add:
            new = [a[i-1] if i & 1 else l, b[j] if j & 1 else r]
        else:
            if i & 1:
                new.extend([a[i-1], l])
            if j & 1:
                new.extend([r, b[j]])
        i -= i & 1
        j += j & 1
        delta = len(new)
        diff = 0
        for k in range(0, delta, 2):
            diff += new[k+1] - new[k]
        for h in range(p, q+1):
            t = buckets[h]
            lo = i if h == p else 0
            hi = j if h == q else len(t)
            delta -= hi - lo
            for k in range(lo, hi, 2):
                diff -= t[k+1] - t[k]

        if p == q:
            a[i:j] = new
        else:
            a = a[:i] + new + b[j:]
            buckets[p:q+1] = [a]
        if not a:
            del buckets[p]
        elif len(a) > 24 * len(buckets):
            mid = (len(a) >> 1) & ~1
            buckets[p:p+1] = [a[:mid], a[mid:]]
        self.size += delta // 2
        self.cnt += diff
        return diff

    def add_range(self, l0, r0):
        return self._update(l0, r0, True)

    def del_range(self, l0, r0):
        return self._update(l0, r0, False)

    def add_point(self, x):
        return self._update(x, x+1, True)

    def del_point(self, x):
        return self._update(x, x+1, False)

    def get(self, x) -> Optional[tuple[int, int]]:
        """Return the interval [l, r) where l <= x < r, or None if x is uncovered."""
        if self.a:
            a = self.a[self._bucket(x)]
            i = bisect_right(a, x)
            if i & 1:
                return a[i-1], a[i]
        return None

    def contains(self, x):
        """Return True if x is covered."""
        return self.get(x) is not None

    def __contains__(self, x):
        """Return True if x is covered."""
        return self.contains(x)

    def mex(self, x=0):
        """Return the smallest uncovered integer >= x."""
        seg = self.get(x)
        return x if seg is None else seg[1]

    def cover(self, l0, r0):
        """Return True if [l0, r0) is nonempty and fully covered."""
        seg = self.get(l0)
        return l0 < r0 and seg is not None and r0 <= seg[1]

    def cross(self, l0, r0):
        """Return True if [l0, r0) contains any covered integer."""
        seg = self.ge(l0)
        return l0 < r0 and seg is not None and seg[0] < r0

    def _prev(self, x, strict) -> Optional[tuple[int, int]]:
        """Return lt(x) if strict, otherwise le(x)."""
        if self.a:
            p = self._bucket(x)
            a = self.a[p]
            i = bisect_left(a, x) if strict else bisect_right(a, x)
            if i:
                k = (i-1) & ~1
                return a[k], a[k+1]
            if p:
                b = self.a[p-1]
                return b[-2], b[-1]
        return None

    def lt(self, x) -> Optional[tuple[int, int]]:
        """Return the interval [l, r) containing the largest covered integer < x, or None."""
        return self._prev(x, True)

    def le(self, x) -> Optional[tuple[int, int]]:
        """Return the interval [l, r) containing the largest covered integer <= x, or None."""
        return self._prev(x, False)

    def ge(self, x) -> Optional[tuple[int, int]]:
        """Return the interval [l, r) containing the smallest covered integer >= x, or None."""
        if self.a:
            p = self._bucket(x)
            a = self.a[p]
            i = bisect_right(a, x) & ~1
            if i < len(a):
                return a[i], a[i+1]
            if p+1 < len(self.a):
                b = self.a[p+1]
                return b[0], b[1]
        return None

    def gt(self, x) -> Optional[tuple[int, int]]:
        """Return the interval [l, r) containing the smallest covered integer > x, or None."""
        if not self.a or x >= self.a[-1][-1]:
            return None
        return self.ge(x+1)
