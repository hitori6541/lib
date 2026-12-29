# Source: https://github.com/hitori6541/lib
# File: union_find/partially_persistent_union_find.py
# Submit: https://atcoder.jp/contests/abc394/submissions/81746934

from bisect import bisect_right
class PartiallyPersistentUnionFind:
    """部分永続 UnionFind。頂点は 0-indexed。初期化 O(N)、空間 O(N)。

    time は初期状態で 0。unite の成否によらず 1 進む。
    時刻 t は unite を t 回実行した直後を表す (0 <= t <= time)。
    更新は最新状態のみ。以下の操作はすべて O(log N)（unite は償却）。

    unite(a, b): 併合に成功したかを bool で返す。
    root(a): 現在の根を返す。
    same(a, b): 現在連結かを bool で返す。
    size(a): 現在の連結成分のサイズを返す。
    root_at(t, a): 時刻 t の根を返す。
    same_at(t, a, b): 時刻 t で連結かを bool で返す。
    size_at(t, a): 時刻 t の連結成分のサイズを返す。
    first_same(a, b): 初めて連結になった時刻。同一頂点なら 0、未連結なら None。
    """

    def __init__(self, n: int):
        self.n = n
        self.time = 0
        self.par = [-1] * n  # 現在の根ではサイズの負値
        self.parent_time = [0] * n  # 0 は現在も根
        self.hist_time = [[] for _ in range(n)]
        self.hist_size = [[] for _ in range(n)]

    def unite(self, a: int, b: int) -> bool:
        a = self.root(a)
        b = self.root(b)
        self.time += 1
        if a == b:
            return False

        par = self.par
        if par[a] > par[b]:
            a, b = b, a
        par[a] += par[b]
        par[b] = a
        self.parent_time[b] = self.time

        self.hist_time[a].append(self.time)
        self.hist_size[a].append(-par[a])
        return True

    def root(self, a: int) -> int:
        assert 0 <= a < self.n
        par = self.par
        while par[a] >= 0:
            a = par[a]
        return a

    def same(self, a: int, b: int) -> bool:
        return self.root(a) == self.root(b)

    def size(self, a: int) -> int:
        return -self.par[self.root(a)]

    def root_at(self, t: int, a: int) -> int:
        assert 0 <= t <= self.time and 0 <= a < self.n
        par, pt = self.par, self.parent_time
        while 0 < pt[a] <= t:
            a = par[a]
        return a

    def same_at(self, t: int, a: int, b: int) -> bool:
        return self.root_at(t, a) == self.root_at(t, b)

    def size_at(self, t: int, a: int) -> int:
        a = self.root_at(t, a)
        i = bisect_right(self.hist_time[a], t)
        return self.hist_size[a][i - 1] if i else 1

    def first_same(self, a: int, b: int) -> int | None:
        assert 0 <= a < self.n and 0 <= b < self.n
        par, pt = self.par, self.parent_time
        t = 0
        while a != b:
            # 根の時刻 0 は無限大とみなし、早く親を持った側を上げる。
            ta, tb = pt[a], pt[b]
            if ta and (not tb or ta < tb):
                t, a = ta, par[a]
            elif tb:
                t, b = tb, par[b]
            else:
                return None
        return t
