"""The book's AI files: downloaded from the hub website on first use, checked against ai/catalog.json (SHA-256) and
cached on disk. Then the search index and the lookups.

Environment:
  MACRO102_BASE    the website that serves ai/ (default https://quarcs-lab.github.io/macro102-hub/)
  MACRO102_CACHE   the cache folder (default ~/.cache/macro102, or $XDG_CACHE_HOME/macro102)
"""
from __future__ import annotations

import hashlib
import json
import logging
import math
import os
import re
import threading
import time
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import httpx

from . import __version__

BASE = os.environ.get("MACRO102_BASE", "https://quarcs-lab.github.io/macro102-hub/").rstrip("/") + "/"
CACHE = Path(os.environ.get("MACRO102_CACHE") or Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "macro102")
logging.getLogger("httpx").setLevel(logging.WARNING)      # stdout is the MCP channel; keep stderr quiet too

STOP = set("""a an the and or of to in on for with by from at as is are was were be been being it its this that these
those what which who whom how why when where do does did can could should would will shall may might must not no than then
there their they them we you your i me my our us he she his her if so such about into over under between after before
during while also more most less much many very just only any some each every other another same both either neither""".split())


def fold(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower()


def stem(w: str) -> str:
    """A light stemmer: enough for 'rates'/'rate', 'growing'/'grow', 'policies'/'policy'."""
    for suf, rep in (("ies", "y"), ("sses", "ss"), ("ing", ""), ("ed", ""), ("es", "e"), ("s", "")):
        if w.endswith(suf) and len(w) - len(suf) >= 3 and not w.endswith("ss" if suf == "s" else "\0"):
            return w[: -len(suf)] + rep
    return w


def tokens(text: str) -> list[str]:
    t = fold(text)
    t = re.sub(r"\\[a-z]+", " ", t)                    # LaTeX commands
    t = re.sub(r"https?://\S+", " ", t)
    return [stem(w) for w in re.findall(r"[a-z][a-z0-9'-]*[a-z0-9]|[a-z]", t) if w not in STOP and len(w) > 1]


class Store:
    """Thread-safe lazy loading of the files, the search index and the chapter lookup."""

    def __init__(self, base: str = BASE, cache: Path = CACHE):
        self.base, self.cache = base, Path(cache)
        self._lock = threading.RLock()
        self._catalog: dict | None = None
        self._json: dict[str, object] = {}
        self._index = None
        self._checked = 0.0
        self.ttl = float(os.environ.get("MACRO102_TTL", "0"))    # seconds; >0 on a long-running server: pick up book updates

    # ------------------------------------------------------------------ files
    def catalog(self) -> dict:
        with self._lock:
            if self.ttl and self._catalog is not None and time.time() - self._checked > self.ttl:
                before = self._digest
                self._catalog = None
                try:
                    self.catalog()
                finally:
                    self._checked = time.time()
                if self._digest != before:                 # the book changed: forget parsed files and the index
                    self._json, self._index = {}, None
                return self._catalog
            if self._catalog is None:
                local = self.cache / "ai" / "catalog.json"
                try:
                    r = httpx.get(self.base + "ai/catalog.json", timeout=20, follow_redirects=True,
                                  headers={"User-Agent": f"macro102-mcp/{__version__}"})
                    r.raise_for_status()
                    local.parent.mkdir(parents=True, exist_ok=True)
                    local.write_bytes(r.content)
                except httpx.HTTPError:
                    if not local.exists():
                        raise RuntimeError(f"cannot reach {self.base}ai/catalog.json and there is no cached copy") from None
                self._catalog = json.loads(local.read_text())
                self._catalog["by_path"] = {f["path"]: f for f in self._catalog["files"]}
                self._checked = time.time()
                self._digest = self._sha_all(self._catalog)
            return self._catalog

    def path(self, rel: str) -> Path:
        """The cached file, downloaded (and checked) if missing or stale."""
        with self._lock:
            entry = self.catalog()["by_path"].get(rel)
            if entry is None:
                raise KeyError(rel)
            p = self.cache / rel
            if p.exists() and p.stat().st_size == entry["bytes"] and self._sha(p) == entry["sha256"]:
                return p
            r = httpx.get(self.base + rel, timeout=60, follow_redirects=True,
                          headers={"User-Agent": f"macro102-mcp/{__version__}"})
            r.raise_for_status()
            if hashlib.sha256(r.content).hexdigest() != entry["sha256"]:
                raise RuntimeError(f"{rel}: the download does not match its SHA-256 in ai/catalog.json")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(r.content)
            return p

    @staticmethod
    def _sha_all(cat: dict) -> str:
        return hashlib.sha256("".join(f["sha256"] for f in cat["files"]).encode()).hexdigest()

    @staticmethod
    def _sha(p: Path) -> str:
        return hashlib.sha256(p.read_bytes()).hexdigest()

    def has(self, rel: str) -> bool:
        return rel in self.catalog()["by_path"]

    def text(self, rel: str) -> str:
        return self.path(rel).read_text(encoding="utf-8")

    def json(self, rel: str):
        with self._lock:
            if rel not in self._json:
                self._json[rel] = json.loads(self.text(rel))
            return self._json[rel]

    # ------------------------------------------------------------------ the book
    @property
    def book(self) -> dict:
        return self.json("ai/book.json")

    @property
    def chunks(self) -> list[dict]:
        return self.json("ai/chunks.json")

    @property
    def concepts(self) -> list[dict]:
        return self.json("ai/concepts.json")

    def chapter(self, ref: str) -> dict:
        """A chapter by id ('ch05', 'appC'), number ('5', 'Chapter 5'), appendix letter ('C', 'Appendix C') or title words."""
        chs = self.book["chapters"]
        s = fold(str(ref)).strip()
        s = re.sub(r"^(chapter|ch\.?|appendix|app\.?)\s*", lambda m: "app" if m.group(1).startswith("app") else "ch", s)
        for c in chs:
            if fold(c["id"]) == s:
                return c
        m = re.fullmatch(r"(?:ch)?(\d{1,2})", s)
        if m:
            for c in chs:
                if c["id"] == f"ch{int(m.group(1)):02d}":
                    return c
        m = re.fullmatch(r"(?:app)?([a-i])", s)
        if m:
            for c in chs:
                if c["id"] == "app" + m.group(1).upper():
                    return c
        words = set(tokens(str(ref)))
        best = max(chs, key=lambda c: len(words & set(tokens(c["title"]))))
        if words and words & set(tokens(best["title"])):
            return best
        raise LookupError(f"no chapter matches {ref!r}: use an id such as ch05 or appC (list_chapters)")

    # ------------------------------------------------------------------ search
    def index(self):
        with self._lock:
            if self._index is None:
                docs, df = [], Counter()
                for c in self.chunks:
                    tf = Counter(tokens(c["text"]))
                    for w in tokens(c["section"] + " " + c.get("parent", "")) * 3:     # titles count more
                        tf[w] += 1
                    docs.append((tf, sum(tf.values())))
                    df.update(tf.keys())
                n = len(docs)
                avg = sum(L for _, L in docs) / max(n, 1)
                idf = {w: math.log(1 + (n - d + 0.5) / (d + 0.5)) for w, d in df.items()}
                topics = {}
                for ch in self.book["chapters"]:
                    t = ch.get("topics") or {}
                    phrases = [*t.get("keywords", []), *t.get("models", [])]
                    topics[ch["id"]] = [(fold(p), set(tokens(p))) for p in phrases if p]
                self._index = {"docs": docs, "avg": avg, "idf": idf, "topics": topics}
            return self._index

    def search(self, query: str, chapter: str | None = None, kinds: tuple[str, ...] | None = None,
               limit: int = 8) -> list[tuple[float, dict]]:
        ix = self.index()
        q = tokens(query)
        if not q:
            return []
        k1, b = 1.4, 0.75
        out = []
        for (tf, L), c in zip(ix["docs"], self.chunks):
            if chapter and c["chapter"] != chapter:
                continue
            if kinds and c["kind"] not in kinds:
                continue
            s = 0.0
            for w in q:
                f = tf.get(w)
                if f:
                    s += ix["idf"].get(w, 0) * f * (k1 + 1) / (f + k1 * (1 - b + b * L / ix["avg"]))
            if s > 0:
                out.append((s, c))
        out.sort(key=lambda x: -x[0])
        return out[:limit]

    def topic_hits(self, text: str) -> dict[str, list[str]]:
        """The curated keywords and model names of each chapter that the text mentions."""
        ix = self.index()
        ft, tk = fold(text), set(tokens(text))
        hits: dict[str, list[str]] = defaultdict(list)
        for cid, phrases in ix["topics"].items():
            for phrase, toks in phrases:
                if not toks:
                    continue
                if re.search(r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])", ft) or \
                        toks <= tk:
                    hits[cid].append(phrase)
        return hits

    def rank_chapters(self, text: str, limit: int = 3) -> list[dict]:
        """Chapters ranked for a question or a piece of outside text: the search over the book's text plus the curated
        topic map (real-world words such as 'Fed', 'tariff' or 'debt ceiling' that lead to a chapter's model)."""
        hits = self.search(text, limit=60)
        per = defaultdict(list)
        for s, c in hits:
            per[c["chapter"]].append((s, c))
        top = max((s for s, _ in hits), default=1.0)
        topic = self.topic_hits(text)
        chs = {c["id"]: c for c in self.book["chapters"]}
        scores = {}
        for cid in (set(per) | set(topic)) & set(chs):   # chapters only: the preface and other extra texts are not ranked
            best = sorted((s for s, _ in per.get(cid, [])), reverse=True)[:3]
            textual = (best[0] + 0.4 * sum(best[1:])) / top if best else 0.0
            scores[cid] = textual + 2.0 * min(len(set(topic.get(cid, []))), 3)
        ranked = sorted(scores, key=lambda c: -scores[c])[:limit]
        out = []
        for cid in ranked:
            secs = [c for _, c in sorted(per.get(cid, []), key=lambda x: -x[0]) if c["kind"] != "podcast"][:4]
            if not secs:     # found by the topic map only: the sections that best match its topics, else the overview
                t = chs[cid].get("topics") or {}
                q = " ".join([*topic.get(cid, []), *t.get("models", [])])
                secs = [c for _, c in self.search(q, cid, ("overview", "text", "figure", "summary"), 4)] or \
                       [c for c in self.chunks if c["chapter"] == cid and c["kind"] == "overview"][:2]
            out.append({"chapter": chs[cid], "score": round(scores[cid], 3), "matched_topics": sorted(set(topic.get(cid, []))),
                        "sections": secs})
        return out
