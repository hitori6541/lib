# Trie / Aho-Corasick チートシート

[trie.py](trie.py) のクラス定義に続けて使う。Codon で整数列を扱うときは定義の前で `TrieLabel = int` に変更する。

## 例題
### Trie
ABC403E-Forbidden Prefix  
ABC437E-Sort Arrays
### Aho-Corasick
ABC419F-All Included  
ABC458F-Critical Misread  

## 目次

- [Trie / Aho-Corasick チートシート](#trie--aho-corasick-チートシート)
  - [例題](#例題)
    - [Trie](#trie)
    - [Aho-Corasick](#aho-corasick)
  - [目次](#目次)
  - [入力番号から終端頂点を引く](#入力番号から終端頂点を引く)
  - [既存の列に 1 要素足す（ABC437 E）](#既存の列に-1-要素足すabc437-e)
  - [重複込みで入力番号を辞書順に並べる](#重複込みで入力番号を辞書順に並べる)
  - [ある接頭辞を持つ列を数える](#ある接頭辞を持つ列を数える)
  - [文字列を 1 本読むなら step](#文字列を-1-本読むなら-step)
  - [DP 用に密な遷移表を作る](#dp-用に密な遷移表を作る)
  - [遷移表から遷移行列を作って長さ L の文字列を数える](#遷移表から遷移行列を作って長さ-l-の文字列を数える)
  - [今どのパターンが一致したか（ABC419 F）](#今どのパターンが一致したかabc419-f)
  - [各パターンが何回出たか](#各パターンが何回出たか)

## 入力番号から終端頂点を引く

同じ列は同じ頂点で終わるので、入力ごとに `add` の戻り値を持つ。

```python
S = ["ab", "a", "ab", ""]
trie = Trie()
tail = [trie.add(s) for s in S]  # [2, 1, 2, 0]

cnt = [0] * len(trie)
for v in tail:
    cnt[v] += 1
print(cnt[tail[0]])  # 2
```

## 既存の列に 1 要素足す（ABC437 E）

列 i が「列 p の末尾に x を追加した列」なら、列そのものを復元せずに済む。

```python
trie = Trie()
tail = [0]  # 列 0 は空列
for p, x in [(0, 5), (1, 3), (0, 5)]:
    tail.append(trie.add_point(tail[p], x))
print(tail)  # [0, 1, 2, 1]
```

## 重複込みで入力番号を辞書順に並べる

辞書順 DFS の行きがけに終端を拾うと、接頭辞の短い方が先に来て、同じ列は入力順に並ぶ。

```python
S = ["b", "ab", "a", "ab"]
trie = Trie()
tail = [trie.add(s) for s in S]
end: list[list[int]] = [[] for _ in range(len(trie))]
for i, v in enumerate(tail):
    end[v].append(i)

ans = []
for v in trie.dfs(lex=True):
    ans.extend(end[v])
print(ans)  # [2, 1, 3, 0]
```

## ある接頭辞を持つ列を数える

終端の個数を BFS 逆順で親に足すと部分木の合計になる。根は par[0] = -1 なので飛ばす。

```python
trie = Trie()
tail = [trie.add(s) for s in ["ab", "a", "ab", "b"]]
cnt = [0] * len(trie)
for v in tail:
    cnt[v] += 1
for v in reversed(trie.bfs()):  # キャッシュなので .reverse() はしない
    if v:
        cnt[trie.par[v]] += cnt[v]
print(cnt[trie.g[0]["a"]])  # 3
```

## 文字列を 1 本読むなら step

辺がなければ文字を消費せずに何度でも fail を辿る。根から順に読むと全体で O(|T|)。

```python
trie = Trie()
tail = [trie.add(s) for s in ["abcd", "bce", "cf"]]
trie.build_aho()  # この後に頂点を増やしたら再構築

v = 0
for c in "abcf":
    v = trie.step(v, c)  # 最後の f で abc → bc → c → cf
assert v == tail[2]
assert trie.step(v, "x") == 0  # 根にも x がない
```

## DP 用に密な遷移表を作る

fail の行は BFS 順なら計算済み。各マスで step を呼ぶ必要はなく、表の構築は O(Nσ)。

```python
alphabet = "abc"
trie = Trie()
tail = [trie.add(s) for s in ["ab", "bc"]]
trie.build_aho()

go = [[0] * len(alphabet) for _ in range(len(trie))]
for v in trie.bfs():
    for j, c in enumerate(alphabet):
        if c in trie.g[v]:
            go[v][j] = trie.g[v][c]
        elif v:
            go[v][j] = go[trie.fail[v]][j]

assert go[tail[0]][2] == tail[1]  # "ab" + alphabet[2] → "bc"
```

## 遷移表から遷移行列を作って長さ L の文字列を数える

[matrix.py](../math/matrix.py) の `apply_pow_to_vec` は列ベクトルに左から行列を掛けるので、**A[行き先][出発点]** に同じ遷移をする文字の個数を入れる。

```python
# 文字は a, b, c の 3 種類。長さ L で "ab" で終わる文字列を数える。
# 状態 0 = 根, 1 = "a", 2 = "ab"。各行は a, b, c の順に遷移先を並べる。
go = [[1, 0, 0], [1, 2, 0], [1, 0, 0]]
MOD = 998244353
L = 4
N = len(go)
A = [[0] * N for _ in range(N)]
for v in range(N):
    for u in go[v]:
        A[u][v] += 1  # 根から b, c の両方で根に戻るので A[0][0] = 2

dp = [0] * N
dp[0] = 1  # 空文字列は根に 1 通り
dp = apply_pow_to_vec(A, L, dp, MOD)  # dp[u] = L 文字読んで u にいる通り数
print(dp[2])  # 9 = 3**2（末尾の ab 以外は自由）
assert sum(dp) % MOD == pow(3, L, MOD)
```

## 今どのパターンが一致したか（ABC419 F）

短い接尾辞の一致も拾うため、BFS 順に fail 先から自分へビット集合を配る。

```python
trie = Trie()
tail = [trie.add(s) for s in ["he", "she", "hers"]]
trie.build_aho()
hit = [0] * len(trie)
for i, v in enumerate(tail):
    hit[v] |= 1 << i
for v in trie.bfs():
    if v:
        hit[v] |= hit[trie.fail[v]]

print(hit[tail[1]])  # 3 = 0b011 ("she" の末尾で "he" と "she" が一致)
```

## 各パターンが何回出たか

各位置で訪れた頂点を数え、BFS 逆順に自分から fail 先へ足すと、重なる出現も数えられる。

```python
trie = Trie()
tail = [trie.add(s) for s in ["a", "aa", "aaa"]]
trie.build_aho()
cnt = [0] * len(trie)
v = 0
cnt[0] = 1  # 空パターンも数える場合の先頭位置
for c in "aaaa":
    v = trie.step(v, c)
    cnt[v] += 1
for v in reversed(trie.bfs()):
    if v:
        cnt[trie.fail[v]] += cnt[v]

print([cnt[v] for v in tail])  # [4, 3, 2]
```
