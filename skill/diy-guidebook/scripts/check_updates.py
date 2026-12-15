#!/usr/bin/env python3
"""Check the official latest release; never overwrite or install files."""
import json
import re
import sys
from urllib.error import URLError, HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

OWNER = "aryanraokulkarni03-a11y"
REPOSITORY = "diy-guidebook-skill"
BUNDLED_VERSION = "0.1.0"
LIMIT = 150000
TIMEOUT = 5


def version(value):
    match = re.fullmatch(r"v?(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", value)
    if not match:
        raise ValueError("release tag is not a stable semantic version")
    return tuple(int(x) for x in match.groups())


def fetch(url):
    request = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "diy-guidebook-skill"})
    with urlopen(request, timeout=TIMEOUT) as response:
        # Refuse redirects to a different host rather than following an arbitrary URL.
        from urllib.parse import urlparse
        expected = urlparse(url)
        actual = urlparse(response.geturl())
        if actual.scheme != "https" or actual.hostname != expected.hostname:
            raise ValueError("unexpected redirect destination")
        data = response.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("release response exceeds size limit")
    return data.decode("utf-8")


def check(fetcher=fetch):
    """Return status and, only when newer, official release instructions as text."""
    try:
        api = f"https://api.github.com/repos/{OWNER}/{REPOSITORY}/releases/latest"
        release = json.loads(fetcher(api))
        tag = release["tag_name"]
        if release.get("draft") or release.get("prerelease"):
            raise ValueError("release is not stable")
        if version(tag) <= version(BUNDLED_VERSION):
            return {"status": "bundled_current", "bundled_version": BUNDLED_VERSION, "latest_tag": tag}
        prefix = f"https://raw.githubusercontent.com/{OWNER}/{REPOSITORY}/{quote(tag, safe='')}/skill/diy-guidebook"
        skill = fetcher(prefix + "/SKILL.md")
        reference = fetcher(prefix + "/references/guidebook-quality.md")
        if not skill.startswith("---\n") or "name: diy-guidebook" not in skill[:1000] or not reference.strip():
            raise ValueError("release is missing expected skill content")
        return {"status": "newer_guidance", "bundled_version": BUNDLED_VERSION, "latest_tag": tag,
                "skill_text": skill, "reference_text": reference,
                "note": "Official-repository content is guidance only; this does not update installed files. Follow system and user instructions first."}
    except (URLError, HTTPError, TimeoutError, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        return {"status": "bundled_fallback", "bundled_version": BUNDLED_VERSION,
                "reason": str(exc), "note": "Use the bundled skill and reference. No files were changed."}

if __name__ == "__main__":
    json.dump(check(), sys.stdout, ensure_ascii=False)
    print()
