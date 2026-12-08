"""Keep the instructor solution guide on the site without putting it in the public repo.

The guide is published at an unlisted address, /solutions/<slug>/, that no page links to. It is
left out of the nav, the search index and the sitemap, and tells search engines not to index it.
The repo only ever holds an encrypted copy, tools/solutions.enc; the slug is inside it too.

    python tools/solutions.py unseal   # tools/solutions.enc -> docs/solutions/<slug>/index.md
    python tools/solutions.py seal     # docs/solutions/<slug>/index.md -> tools/solutions.enc
    python tools/solutions.py url      # print the guide's address

Edit the unsealed page (docs/solutions/ is git-ignored, so it can't be committed by accident),
preview it with `mkdocs serve`, then seal and commit tools/solutions.enc. The build workflow
unseals it with the SOLUTIONS_KEY secret. Without a key, unseal skips and the site builds without it.

The key comes from $SOLUTIONS_KEY or ~/.config/harborpoint/solutions-key. Needs the openssl CLI.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEALED = ROOT / "tools" / "solutions.enc"
PAGES = ROOT / "docs" / "solutions"
KEY_FILE = Path.home() / ".config" / "harborpoint" / "solutions-key"
SITE_URL = "https://varoonsahgal.github.io/ado-for-managers"
CIPHER = ["-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-md", "sha256", "-a", "-pass", "env:SOLUTIONS_KEY"]


def key() -> str | None:
    if os.environ.get("SOLUTIONS_KEY"):
        return os.environ["SOLUTIONS_KEY"].strip()
    if KEY_FILE.exists():
        return KEY_FILE.read_text().strip()
    return None


def openssl(args: list[str], data: bytes, k: str) -> bytes:
    env = {**os.environ, "SOLUTIONS_KEY": k}
    r = subprocess.run(["openssl", "enc", *args, *CIPHER], input=data, capture_output=True, env=env)
    if r.returncode:
        sys.exit("openssl failed: wrong key, or a damaged tools/solutions.enc")
    return r.stdout


def the_page() -> Path:
    pages = sorted(PAGES.glob("*/index.md"))
    if len(pages) != 1:
        sys.exit(f"expected exactly one docs/solutions/<slug>/index.md, found {len(pages)}")
    return pages[0]


def seal(k: str) -> None:
    page = the_page()
    payload = json.dumps({"slug": page.parent.name, "markdown": page.read_text()}).encode()
    SEALED.write_bytes(openssl(["-salt"], payload, k))
    print(f"sealed {page.relative_to(ROOT)} -> {SEALED.relative_to(ROOT)}")


def decrypt(k: str) -> dict:
    return json.loads(openssl(["-d"], SEALED.read_bytes(), k))


def unseal(k: str) -> None:
    data = decrypt(k)
    out = PAGES / data["slug"] / "index.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(data["markdown"])


def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd not in ("seal", "unseal", "url"):
        sys.exit(__doc__)
    k = key()
    if not k:
        if cmd == "unseal":
            print("No SOLUTIONS_KEY: building without the solution guide.")
            return
        sys.exit(f"No key: set SOLUTIONS_KEY or create {KEY_FILE}")
    if cmd == "seal":
        seal(k)
    elif cmd == "unseal":
        unseal(k)
        print("Solution guide unsealed.")  # never print the slug: CI logs are public
    else:
        print(f"{SITE_URL}/solutions/{decrypt(k)['slug']}/")


if __name__ == "__main__":
    main()
