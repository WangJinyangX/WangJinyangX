"""Draw the public upstream PR chart published alongside the contribution snake."""

import json
import os
import sys
from base64 import b64encode
from collections import Counter
from html import escape
from http.client import HTTPException
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

AUTHOR = "WangJinyangX"
# Optional display overrides. Every repository in the search counts.
DISPLAY_NAMES = {
    "alibaba/spring-ai-alibaba": "Spring AI Alibaba",
    "infiniflow/ragflow": "RAGFlow",
    "apache/skywalking": "Apache SkyWalking",
    "Mintplex-Labs/anything-llm": "AnythingLLM",
    "comet-ml/opik": "Opik",
    "deepset-ai/haystack-core-integrations": "Haystack Core Integrations",
    "langbot-app/LangBot": "LangBot",
}


def search(extra, page):
    query = urlencode({
        "q": f"author:{AUTHOR} is:pr is:merged is:public -user:{AUTHOR}{extra}",
        "per_page": 100,
        "sort": "created",
        "order": "asc",
        "page": page,
    })
    request = Request(f"https://api.github.com/search/issues?{query}")
    if token := os.environ.get("GH_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=20) as response:
        result = json.load(response)
    if result["incomplete_results"]:
        raise RuntimeError("Incomplete GitHub search")
    return result


def discover():
    pulls = set()
    extra = ""
    result = search(extra, 1)
    expected = result["total_count"]
    while True:
        total = result["total_count"]
        pages = min(10, (total + 99) // 100)
        for page in range(1, pages + 1):
            if page > 1:
                result = search(extra, page)
            for item in result["items"]:
                repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
                if (
                    repo.count("/") != 1 or repo.split("/")[0].lower() == AUTHOR.lower()
                    or item["user"]["login"].lower() != AUTHOR.lower()
                    or not item["pull_request"]["merged_at"]
                ):
                    raise RuntimeError("Unexpected pull request in GitHub search")
                pulls.add((repo, item["number"]))
        if total <= 1000:
            break
        # Search exposes at most 1,000 results. Include the boundary second
        # again so simultaneous PRs are neither lost nor counted twice.
        cursor = result["items"][-1]["created_at"]
        if extra == f" created:>={cursor}":
            raise RuntimeError("GitHub search cursor did not advance")
        extra = f" created:>={cursor}"
        result = search(extra, 1)
    if not pulls or len(pulls) != expected:
        raise RuntimeError(f"Expected {expected} merged PRs, found {len(pulls)} distinct PRs")
    return Counter(repo for repo, _ in pulls)


def avatar(owner):
    url = f"https://avatars.githubusercontent.com/{quote(owner, safe='')}?s=56"
    try:
        with urlopen(url, timeout=5) as response:
            mime = response.headers.get_content_type()
            data = response.read()
            if mime in {"image/png", "image/jpeg", "image/webp"} and data:
                return f"data:{mime};base64,{b64encode(data).decode('ascii')}"
    except (OSError, HTTPException) as error:
        print(f"Cannot load avatar for {owner}: {error}", file=sys.stderr)
    return None


def icon(repo):
    if repo is None:
        return '<path class="icon" d="M4 0h.1M12 0h.1M20 0h.1" stroke="#95b5d0" stroke-width="4" stroke-linecap="round"/>'
    owner, slug = repo.split("/")
    if repo in DISPLAY_NAMES:
        path = Path(__file__).with_name("logos") / f"{slug}.png"
        src = "data:image/png;base64," + b64encode(path.read_bytes()).decode("ascii")
    else:
        src = avatar(owner)
    if src:
        return f'<image y="-12" width="24" height="24" xlink:href="{src}"/>'
    return '<path class="icon" d="M4 7v-14q0-3 3-3h13V9H7a2 2 0 0 1 0-4h13M9-6v7" fill="none" stroke="#95b5d0" stroke-width="2"/>'


def chart(counts):
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0].lower()))
    rows = ranked[:8]
    if len(ranked) > 8:
        rows.append((None, sum(n for _, n in ranked[8:])))
    peak = max(n for _, n in rows)
    total = sum(counts.values())
    height = 88 + 32 * len(rows)
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1120 {height}" width="1120" height="{height}" role="img" aria-labelledby="title">
  <title id="title">{total} merged PRs by {AUTHOR} across {len(counts)} public upstream repositories</title>
  <style>
    @media (prefers-color-scheme: light) {{
      .panel {{ fill: #f6f9fd; stroke: #cbd9e7; stroke-width: 2 }}
      .heading {{ fill: #132b46 }}
      .labels {{ fill: #253f5c }}
      .count {{ fill: #006b60 }}
      .divider {{ stroke: #cbd9e7 }}
      .icon {{ stroke: #48647e }}
      .track {{ fill: #e1eaf3 }}
      #bar stop:first-child {{ stop-color: #3568cf }}
      #bar stop:last-child {{ stop-color: #008575 }}
    }}
    @media (prefers-reduced-motion: no-preference) {{
      .bar {{ animation: grow 700ms ease-out }}
      @keyframes grow {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
    }}
  </style>
  <defs>
    <linearGradient id="bar"><stop stop-color="#729dff"/><stop offset="1" stop-color="#61f2d5"/></linearGradient>
    <clipPath id="label"><rect x="36" y="-15" width="276" height="30"/></clipPath>
  </defs>
  <rect class="panel" width="1120" height="{height}" fill="#081525" rx="18"/>
  <g class="labels" font-family="Segoe UI, Arial, sans-serif" font-size="18" fill="#dbeaff">
    <text class="heading" x="30" y="42" font-size="25" font-weight="700" fill="#f1f7ff"><tspan class="count" fill="#81f7df">{total}</tspan> Merged PRs · <tspan class="count" fill="#81f7df">{len(counts)}</tspan> Projects</text>
    <path class="divider" d="M30 60H1090" stroke="#223850"/>"""]
    names = {repo: DISPLAY_NAMES.get(repo, repo.split("/")[1]) for repo, _ in rows if repo}
    duplicates = Counter(name.lower() for name in names.values())
    for index, (repo, count) in enumerate(rows):
        name = names.get(repo, "Others")
        if repo and (duplicates[name.lower()] > 1 or name.lower() == "others"):
            name = repo
        if repo not in DISPLAY_NAMES and len(name) > 22:
            name = name[:11] + "…" + name[-9:]
        y = 86 + 32 * index
        parts.append(f"""    <g transform="translate(30 {y})">
      <title>{escape(repo or "Others")}</title>
      {icon(repo)}
      <text x="36" y="6" clip-path="url(#label)">{escape(name)}</text>
      <g transform="translate(324 0)">
        <rect class="track" y="-6" width="654" height="12" rx="6" fill="#1a3048"/>
        <rect class="bar" y="-6" width="{654 * count / peak:.2f}" height="12" rx="6" fill="url(#bar)"/>
      </g>
      <text class="count" x="1058" y="6" text-anchor="end" font-weight="700" fill="#81f7df">{count}</text>
    </g>""")
    parts.append("  </g>\n</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    print(chart(discover()))
