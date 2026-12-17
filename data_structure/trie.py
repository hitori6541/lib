# Source: https://github.com/hitori6541/lib
# File: data_structure/trie.py
# cheat sheet: data_structure/trie_memo.md

TrieLabel = str  # Codon: change to int for integer sequences.

class Trie:
    """Trie for strings or integer sequences. Root = 0, par[0] = -1.

    g[v][c] is the child reached by label c. Keep terminal IDs externally:
    tail = [trie.add(s) for s in sequences]
    """

    g: list[dict[TrieLabel, int]]
    par: list[int]
    fail: list[int]
    bfs_order: list[int]

    def __init__(self):
        self.g = [{}]
        self.par = [-1]
        self.fail = []
        self.bfs_order = []

    def __len__(self):
        return len(self.g)

    def add_point(self, v, c):
        """Return the child of v labeled c, creating it if absent."""
        child = self.g[v]
        if c not in child:
            child[c] = len(self.g)
            self.g.append({})
            self.par.append(v)
            if self.bfs_order:
                self.fail = []
                self.bfs_order = []
        return child[c]

    def add(self, s):
        """Insert s and return its terminal vertex. Empty sequences end at 0."""
        v = 0
        for c in s:
            v = self.add_point(v, c)
        return v

    def bfs(self):
        """Return the cached BFS order from root 0. Do not modify the list."""
        if self.bfs_order:
            return self.bfs_order
        order = [0]
        i = 0
        while i < len(order):
            v = order[i]
            i += 1
            for u in self.g[v].values():
                order.append(u)
        self.bfs_order = order
        return order

    def dfs(self, start_id=0, lex=False):
        """Return subtree preorder. Set lex=True to visit siblings by label."""
        order: list[int] = []
        stack = [start_id]
        while stack:
            v = stack.pop()
            order.append(v)
            child = self.g[v]
            if lex and len(child) > 1:
                for c in sorted(child.keys(), reverse=True):
                    stack.append(child[c])
            else:
                for u in child.values():
                    stack.append(u)
        return order

    def build_aho(self):
        """Build fail using bfs(). New vertices invalidate fail and bfs_order."""
        g = self.g
        fail = [0] * len(g)
        for v in self.bfs():
            if v == 0:
                continue
            for c, u in g[v].items():
                f = fail[v]
                while f and c not in g[f]:
                    f = fail[f]
                if c in g[f]:
                    fail[u] = g[f][c]
        self.fail = fail

    def step(self, v, c):
        """Return the state after consuming one label c from v. Requires build_aho()."""
        assert self.fail
        g = self.g
        fail = self.fail
        while v and c not in g[v]:
            v = fail[v]
        if c in g[v]:
            return g[v][c]
        return 0
