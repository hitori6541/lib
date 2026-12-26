# Source: https://github.com/hitori6541/lib
# File: data_structure/bit_set.py
# submit: https://atcoder.jp/contests/abc147/submissions/73870031

class BitSet:
    """Integer set on [lo, hi]. Binary set operators require identical bounds.
    Shifts and merge clip to the destination. Neighbor queries return None on a miss.
    """
    def __init__(self, lo: int, hi: int):
        assert lo <= hi
        self.lo = lo
        self.hi = hi
        self.mask = (1 << (hi - lo + 1)) - 1
        self.bits = 0

    def copy(self) -> "BitSet":
        res = BitSet.__new__(BitSet)
        res.lo, res.hi = self.lo, self.hi
        res.mask, res.bits = self.mask, self.bits
        return res

    def add(self, v: int) -> None:
        if self.lo <= v <= self.hi:
            self.bits |= 1 << (v - self.lo)

    def discard(self, v: int) -> None:
        if self.lo <= v <= self.hi:
            self.bits &= ~(1 << (v - self.lo))

    def contains(self, v: int) -> bool:
        return self.lo <= v <= self.hi and (self.bits >> (v - self.lo)) & 1 == 1

    def __contains__(self, v: int) -> bool:
        return self.contains(v)

    def __len__(self) -> int:
        return self.bits.bit_count()

    def min(self) -> int:
        b = self.bits
        if not b:
            raise ValueError("min() arg is an empty sequence")
        return (b & -b).bit_length() - 1 + self.lo

    def max(self) -> int:
        if not self.bits:
            raise ValueError("max() arg is an empty sequence")
        return self.bits.bit_length() - 1 + self.lo

    def le(self, v: int) -> int | None:
        if v < self.lo:
            return None
        b = self.bits
        if v < self.hi:
            b &= (1 << (v - self.lo + 1)) - 1
        return b.bit_length() - 1 + self.lo if b else None

    def lt(self, v: int) -> int | None:
        return self.le(v - 1)

    def ge(self, v: int) -> int | None:
        if v > self.hi:
            return None
        v = max(v, self.lo)
        b = self.bits >> (v - self.lo)
        return (b & -b).bit_length() - 1 + v if b else None

    def gt(self, v: int) -> int | None:
        return self.ge(v + 1)

    def values(self) -> list[int]:
        res = []
        b = self.bits
        while b:
            lsb = b & -b
            res.append(lsb.bit_length() - 1 + self.lo)
            b ^= lsb
        return res

    def _shifted(self, bits: int, d: int) -> int:
        if d > self.hi - self.lo or -d >= bits.bit_length():
            return 0
        if d < 0:
            return (bits >> -d) & self.mask
        return (bits << d) & self.mask

    def shift(self, d: int) -> None:
        self.bits = self._shifted(self.bits, d)

    def shift_or(self, d: int) -> None:
        self.bits |= self._shifted(self.bits, d)

    def merge(self, other: "BitSet", d: int) -> None:
        """Insert x + d for each x in other, even with different bounds."""
        self.bits |= self._shifted(other.bits, d + other.lo - self.lo)

    def __lshift__(self, d: int) -> "BitSet":
        """c = a << d"""
        res = self.copy()
        res.shift(d)
        return res

    def __rshift__(self, d: int) -> "BitSet":
        """c = a >> d"""
        return self << -d

    def __ilshift__(self, d: int) -> "BitSet":
        """a <<= d"""
        self.shift(d)
        return self

    def __irshift__(self, d: int) -> "BitSet":
        """a >>= d"""
        self.shift(-d)
        return self

    def __or__(self, other: "BitSet") -> "BitSet":
        """c = a | b"""
        res = self.copy()
        res |= other
        return res

    def __ior__(self, other: "BitSet") -> "BitSet":
        """a |= b"""
        assert self.lo == other.lo and self.hi == other.hi
        self.bits |= other.bits
        return self

    def __and__(self, other: "BitSet") -> "BitSet":
        """c = a & b"""
        res = self.copy()
        res &= other
        return res

    def __iand__(self, other: "BitSet") -> "BitSet":
        """a &= b"""
        assert self.lo == other.lo and self.hi == other.hi
        self.bits &= other.bits
        return self

    def __xor__(self, other: "BitSet") -> "BitSet":
        """c = a ^ b"""
        res = self.copy()
        res ^= other
        return res

    def __ixor__(self, other: "BitSet") -> "BitSet":
        """a ^= b"""
        assert self.lo == other.lo and self.hi == other.hi
        self.bits ^= other.bits
        return self

    def __sub__(self, other: "BitSet") -> "BitSet":
        """c = a - b"""
        res = self.copy()
        res -= other
        return res

    def __isub__(self, other: "BitSet") -> "BitSet":
        """a -= b"""
        assert self.lo == other.lo and self.hi == other.hi
        self.bits &= ~other.bits
        return self
