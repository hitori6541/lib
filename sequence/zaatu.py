# Source: https://github.com/hitori6541/lib
# File: sequence/zaatu.py

from bisect import bisect_left, bisect_right
class Zaatu:
    """昇順・0始まりの整数の座標圧縮。初回の参照で自動構築する。

    add(x) / add(values): 構築前に整数を単体または一括で登録する。
    z(x) / z[i]: 登録値から添字、添字から登録値への変換。
    lt(x) / le(x): x 未満 / 以下の登録値の種類数。未登録の x も可。
    ge(x) / gt(x): x 以上 / より大きい登録値の種類数。未登録の x も可。
    """

    def __init__(self):
        self.vals: set[int] = set()
        self.v: list[int] = []
        self.r: dict[int, int] = {}
        self.built = False

    def add(self, values):
        assert not self.built
        if isinstance(values, int):
            self.vals.add(values)
        else:
            self.vals.update(values)

    def build(self):
        assert not self.built
        self.v = sorted(self.vals)
        self.vals.clear()
        self.r = {x: i for i, x in enumerate(self.v)}
        self.built = True

    def __len__(self):
        if not self.built:
            self.build()
        return len(self.v)

    def __call__(self, x):
        "val -> idx"
        if not self.built:
            self.build()
        i = self.r.get(x, -1)
        assert i >= 0
        return i

    def __getitem__(self, i):
        "idx -> val"
        if not self.built:
            self.build()
        if i < 0:
            raise IndexError(str(i))
        return self.v[i]

    def lt(self, x):
        if not self.built:
            self.build()
        return bisect_left(self.v, x)

    def le(self, x):
        if not self.built:
            self.build()
        return bisect_right(self.v, x)

    def ge(self, x):
        if not self.built:
            self.build()
        return len(self.v) - bisect_left(self.v, x)

    def gt(self, x):
        if not self.built:
            self.build()
        return len(self.v) - bisect_right(self.v, x)

    def comp(self, values):
        if not self.built:
            self.build()
        r = self.r
        result: list[int] = []
        for x in values:
            i = r.get(x, -1)
            assert i >= 0
            result.append(i)
        return result
