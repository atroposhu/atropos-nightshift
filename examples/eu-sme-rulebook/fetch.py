"""Download the EU SME rulebook corpus from the Publications Office of the EU (CELLAR).

    python examples/eu-sme-rulebook/fetch.py            # fetch what is missing
    python examples/eu-sme-rulebook/fetch.py --check    # only verify corpus/MANIFEST.sha256

Each act in sources.toml is fetched in English as XHTML by its CELEX number and stored as
plain text in corpus/<id>.txt. The EUR-Lex HTML pages sit behind a bot challenge, so the
script uses the documented CELLAR content negotiation instead. It sleeps between requests.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))

from nightshift.textify import html_to_text  # noqa: E402

CELLAR = "https://publications.europa.eu/resource/celex/{celex}"
HEADERS = {
    "Accept": "application/xhtml+xml, text/html;q=0.9",
    "Accept-Language": "eng",
    "User-Agent": "atropos-nightshift-fetch/0.1",
}


def fetch(celex: str, timeout: float = 120.0) -> str:
    req = urllib.request.Request(CELLAR.format(celex=celex), headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def manifest(corpus: Path) -> str:
    lines = []
    for f in sorted(corpus.glob("*.txt")):
        lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--corpus", type=Path, default=HERE / "corpus")
    ap.add_argument("--check", action="store_true", help="verify the manifest and exit")
    ap.add_argument("--pause", type=float, default=3.0, help="seconds between requests")
    args = ap.parse_args()

    acts = tomllib.loads((HERE / "sources.toml").read_text(encoding="utf-8"))["act"]
    corpus: Path = args.corpus
    if args.check:
        want = (corpus / "MANIFEST.sha256").read_text(encoding="utf-8")
        ok = want == manifest(corpus)
        print("manifest ok" if ok else "manifest MISMATCH")
        return 0 if ok else 1

    corpus.mkdir(parents=True, exist_ok=True)
    failed = 0
    for act in acts:
        out = corpus / f"{act['id']}.txt"
        if out.exists() and out.stat().st_size > 0:
            continue
        try:
            text = html_to_text(fetch(act["celex"]))
        except (urllib.error.URLError, TimeoutError) as exc:
            print(f"FAIL {act['id']} ({act['celex']}): {exc}")
            failed += 1
            continue
        out.write_text(f"{act['title']}\nCELEX {act['celex']}\n{text}", encoding="utf-8")
        print(f"ok   {act['id']:32} {out.stat().st_size:>9} bytes")
        time.sleep(args.pause)
    (corpus / "MANIFEST.sha256").write_text(manifest(corpus), encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
