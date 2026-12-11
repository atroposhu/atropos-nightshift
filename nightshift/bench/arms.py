"""The three arms of the long-context benchmark. Same model, same question; only the context differs.

A  whole corpus in one request.
B  the corpus cut into consecutive windows of at most `window` tokens; one request per window.
C  retrieval: BM25 over ~600-token passages; for every passage, its most similar passages in *other*
   documents are found, and the highest-scoring cross-document pairs are packed side by side into
   `calls` contexts of at most `window` tokens each. (Contradictions are pairs of similar passages,
   so this is the retrieval set-up that gives retrieval its best chance without knowing the answers.)

Every context keeps the original document paths and line numbers, so all arms are scored the same way.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from ..corpus import Corpus
from .bm25 import BM25, tokenize

TASK = """Some passages in this corpus were edited so that two different documents now make incompatible
statements about the same specific subject (for example the same named register, body, scheme, deadline,
threshold or amount). Find every such contradiction pair you can see.

Rules: report a pair only when both passages are in the corpus you were given, and cite both. Do not use
outside knowledge of the real law. Differences that the texts themselves explain (a different scope, an
amendment, a different regime) are not contradictions.

Answer with one ```json block: {{"contradictions": [{{"subject": "...", "claim": "how the two statements
conflict", "evidence": [{{"location": "path:line", "quote": "..."}}, {{"location": "path:line", "quote": "..."}}]}}]}}
with at most 60 items. {evidence_rules}"""


@dataclass
class Fragment:
    path: str
    start: int  # 1-based line number of the first line
    lines: list[str]

    def render(self) -> str:
        body = "\n".join(f"{self.start + i}| {s}" for i, s in enumerate(self.lines))
        return f"=== {self.path} ===\n{body}\n"


def render(fragments: list[Fragment]) -> str:
    return "\n".join(f.render() for f in fragments)


def _line_cost(path_len: int, line: str, n: int, bpt: float) -> float:
    return (len(line.encode("utf-8")) + len(str(n)) + 3) / bpt


def arm_a(corpus: Corpus) -> list[list[Fragment]]:
    return [[Fragment(d.path, 1, d.lines) for d in corpus.documents]]


def arm_b(corpus: Corpus, window: int, bpt: float) -> list[list[Fragment]]:
    contexts: list[list[Fragment]] = [[]]
    used = 0.0
    for d in corpus.documents:
        cur = Fragment(d.path, 1, [])
        header = (len(d.path) + 10) / bpt
        used += header
        for n, line in enumerate(d.lines, 1):
            cost = _line_cost(len(d.path), line, n, bpt)
            if used + cost > window and (cur.lines or contexts[-1]):
                if cur.lines:
                    contexts[-1].append(cur)
                contexts.append([])
                cur = Fragment(d.path, n, [])
                used = header
            cur.lines.append(line)
            used += cost
        if cur.lines:
            contexts[-1].append(cur)
    return [c for c in contexts if c]


@dataclass
class Passage:
    doc: str
    start: int
    lines: list[str]
    tokens: list[str]
    cost: float


def passages(corpus: Corpus, size: int, bpt: float) -> list[Passage]:
    out = []
    for d in corpus.documents:
        cur: list[str] = []
        start, cost = 1, 0.0
        for n, line in enumerate(d.lines, 1):
            if not cur:
                start = n
            cur.append(line)
            cost += _line_cost(len(d.path), line, n, bpt)
            if cost >= size:
                out.append(Passage(d.path, start, cur, tokenize(" ".join(cur)), cost))
                cur, cost = [], 0.0
        if cur:
            out.append(Passage(d.path, start, cur, tokenize(" ".join(cur)), cost))
    return out


def similar_pairs(ps: list[Passage], per_passage: int = 5, query_terms: int = 24) -> list[tuple[float, int, int]]:
    """Cross-document passage pairs, scored by BM25 relative to the query passage's own score."""
    index = BM25([p.tokens for p in ps])
    postings: dict[str, list[int]] = {}
    for i, tf in enumerate(index.tf):
        for t in tf:
            postings.setdefault(t, []).append(i)
    best: dict[tuple[int, int], float] = {}
    for i, p in enumerate(ps):
        tf = Counter(p.tokens)
        query = sorted(tf, key=lambda t: -tf[t] * index.idf.get(t, 0))[:query_terms]
        self_score = index.score(query, i) or 1.0
        cands = {j for t in query for j in postings.get(t, ()) if ps[j].doc != p.doc}
        scored = sorted(((index.score(query, j) / self_score, j) for j in cands), reverse=True)[:per_passage]
        for s, j in scored:
            key = (min(i, j), max(i, j))
            best[key] = max(best.get(key, 0.0), s)
    return sorted(((s, i, j) for (i, j), s in best.items()), reverse=True)


def arm_c(corpus: Corpus, window: int, calls: int, bpt: float, passage_tokens: int = 600) -> list[list[Fragment]]:
    ps = passages(corpus, passage_tokens, bpt)
    pairs = similar_pairs(ps)
    contexts: list[set[int]] = [set() for _ in range(calls)]
    costs = [0.0] * calls
    k = 0
    for _, i, j in pairs:
        placed = False
        for _ in range(calls):
            c = contexts[k]
            add = sum(ps[x].cost + 8 for x in (i, j) if x not in c)
            if costs[k] + add <= window:
                c.update((i, j))
                costs[k] += add
                placed = True
                k = (k + 1) % calls
                break
            k = (k + 1) % calls
        if not placed:
            break
    out = []
    for c in contexts:
        chosen = sorted(c, key=lambda x: (ps[x].doc, ps[x].start))
        out.append([Fragment(ps[x].doc, ps[x].start, ps[x].lines) for x in chosen])
    return [c for c in out if c]


def oracle_queries(corpus: Corpus, subjects: list[str], window: int, bpt: float,
                   passage_tokens: int = 600) -> list[list[Fragment]]:
    """Reference arm (not part of the gate): retrieval told each planted subject, top passages per subject."""
    ps = passages(corpus, passage_tokens, bpt)
    index = BM25([p.tokens for p in ps])
    per_subject = window / max(1, len(subjects))
    chosen: set[int] = set()
    for s in subjects:
        used = 0.0
        for i, _ in index.rank(tokenize(s)):
            if used + ps[i].cost > per_subject:
                break
            chosen.add(i)
            used += ps[i].cost
    ordered = sorted(chosen, key=lambda x: (ps[x].doc, ps[x].start))
    return [[Fragment(ps[x].doc, ps[x].start, ps[x].lines) for x in ordered]]
