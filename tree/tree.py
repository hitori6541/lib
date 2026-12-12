# Source: https://github.com/hitori6541/lib
# File: tree/tree.py
# 木DP想定の雑Tree

class Tree:
    def __init__(self,n):
        self.n:int = n
        self.adj:list[list[int]] = [[] for _ in range(n)]
        self.edges:list[tuple[int,int]] = []

        self.par:list[int] = []
        self.child:list[list[int]] = []
        self.order:list[int] = []
        self.depth:list[int] = []

        self.size:list[int] = []

    def add_edge(self,a,b):
        self.adj[a].append(b)
        self.adj[b].append(a)
        self.edges.append((a,b))

    def build(self, root=0):
        self.size = []
        n = self.n
        assert len(self.edges)==n-1
        assert 0 <= root < n
        g = self.adj
        par = [-1]*n
        child = [[] for _ in range(n)]
        order = [root]
        depth = [0]*n
        idx = 0
        while idx < len(order):
            v = order[idx]
            idx += 1
            for nv in g[v]:
                if nv != par[v]:
                    par[nv] = v
                    child[v].append(nv)
                    order.append(nv)
                    depth[nv] = 1+depth[v]
        self.par = par
        self.child = child
        self.order = order
        self.depth = depth

    def build_size(self):
        assert self.order
        size = [1]*self.n
        for v in reversed(self.order[1:]):
            size[self.par[v]] += size[v]
        self.size = size