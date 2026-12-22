# Source: https://github.com/hitori6541/lib
# File: graph/lowlink.py

class LowLink:
    """Iterative DFS for a 0-indexed undirected multigraph.

    Add edges before build(). Roots have par = par_edge = -1.
    order lists vertices in DFS preorder, and ord gives their ranks.
    bridges holds edge IDs, and articulations holds vertex IDs.
    Both result lists have unspecified order. Build takes O(n + m) time.
    """

    n: int
    edges: list[tuple[int, int]]
    adj: list[list[tuple[int, int]]]
    par: list[int]
    par_edge: list[int]
    order: list[int]
    ord: list[int]
    low: list[int]
    bridges: list[int]
    articulations: list[int]
    _built: bool

    def __init__(self, n: int):
        assert n >= 0
        self.n = n
        self.edges = []
        self.adj = [[] for _ in range(n)]
        self.par = []
        self.par_edge = []
        self.order = []
        self.ord = []
        self.low = []
        self.bridges = []
        self.articulations = []
        self._built = False

    def add_edge(self, a: int, b: int):
        assert not self._built
        assert 0 <= a < self.n and 0 <= b < self.n
        edge_id = len(self.edges)
        self.edges.append((a, b))
        self.adj[a].append((b, edge_id))
        self.adj[b].append((a, edge_id))

    def build(self):
        if self._built:
            return

        n = self.n
        adj = self.adj
        par = [-1] * n
        par_edge = [-1] * n
        order = self.order
        ord = [-1] * n
        low = [-1] * n
        bridges = self.bridges
        articulations = self.articulations
        next_edge = [0] * n
        is_articulation = [False] * n

        stack: list[int] = []
        for root in range(n):
            if ord[root] != -1:
                continue
            ord[root] = low[root] = len(order)
            order.append(root)
            stack.append(root)
            root_children = 0

            while stack:
                v = stack[-1]
                i = next_edge[v]
                if i < len(adj[v]):
                    to, edge_id = adj[v][i]
                    next_edge[v] = i + 1
                    if edge_id == par_edge[v]:
                        continue
                    if ord[to] == -1:
                        par[to] = v
                        par_edge[to] = edge_id
                        ord[to] = low[to] = len(order)
                        order.append(to)
                        stack.append(to)
                        if v == root:
                            root_children += 1
                    elif ord[to] < low[v]:
                        low[v] = ord[to]
                    continue

                stack.pop()
                if v == root:
                    if root_children >= 2:
                        articulations.append(v)
                    continue

                if is_articulation[v]:
                    articulations.append(v)
                p = par[v]
                if low[v] < low[p]:
                    low[p] = low[v]
                if low[v] > ord[p]:
                    bridges.append(par_edge[v])
                if p != root and low[v] >= ord[p]:
                    is_articulation[p] = True

        self.par = par
        self.par_edge = par_edge
        self.ord = ord
        self.low = low
        self._built = True
