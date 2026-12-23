"""Draw the public upstream PR chart published alongside the contribution snake."""

import json
import os
from base64 import b64encode
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

PROJECTS = {
    "alibaba/spring-ai-alibaba": "Spring AI Alibaba",
    "infiniflow/ragflow": "RAGFlow",
    "apache/skywalking": "Apache SkyWalking",
    "Mintplex-Labs/anything-llm": "AnythingLLM",
    "comet-ml/opik": "Opik",
    "deepset-ai/haystack-core-integrations": "Haystack Core Integrations",
    "langbot-app/LangBot": "LangBot",
}
LOGOS = {
    name: Path(__file__).with_name("logos") / f"{repo.split('/')[1]}.png"
    for repo, name in PROJECTS.items()
}


def merged_count(repo):
    query = urlencode({
        "q": f"repo:{repo} author:WangJinyangX is:public is:pr is:merged",
        "per_page": 1,
    })
    request = Request(f"https://api.github.com/search/issues?{query}")
    if token := os.environ.get("GH_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=20) as response:
        result = json.load(response)
    if result["incomplete_results"]:
        raise RuntimeError(f"Incomplete GitHub search for {repo}")
    return result["total_count"]


def chart(counts, date):
    rows = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    total = sum(counts.values())
    peak = max(counts.values()) or 1
    height = 110 + 38 * len(rows)
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1120 {height}" width="1120" height="{height}" role="img" aria-labelledby="title">
  <title id="title">{total} merged PRs by WangJinyangX in {len(rows)} featured repositories as of {date} UTC</title>
  <style>
    @media (prefers-reduced-motion: no-preference) {{
      .bar {{ animation: grow 700ms ease-out }}
      @keyframes grow {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
    }}
  </style>
  <defs>
    <linearGradient id="bar"><stop stop-color="#729dff"/><stop offset="1" stop-color="#61f2d5"/></linearGradient>
  </defs>
  <rect width="1120" height="{height}" fill="#081525" rx="20"/>
  <g font-family="Segoe UI, Arial, sans-serif" font-size="20" fill="#dbeaff">
    <text x="32" y="51" font-size="27" font-weight="700" fill="#f1f7ff"><tspan font-size="34" fill="#81f7df">{total}</tspan> merged pull requests across {len(rows)} projects</text>
    <text x="1086" y="51" text-anchor="end" fill="#95b5d0">{date} UTC</text>
    <path d="M32 73H1088" stroke="#223850"/>"""]
    for index, (name, count) in enumerate(rows):
        y = 105 + 38 * index
        logo = b64encode(LOGOS[name].read_bytes()).decode("ascii")
        parts.append(f"""    <g transform="translate(32 {y})">
      <image y="-14" width="28" height="28" xlink:href="data:image/png;base64,{logo}"/>
      <text x="40" y="7">{name}</text>
      <g transform="translate(334 0)">
        <rect y="-7" width="644" height="14" rx="7" fill="#1a3048"/>
        <rect class="bar" y="-7" width="{644 * count / peak:.2f}" height="14" rx="7" fill="url(#bar)"/>
      </g>
      <text x="1054" y="7" text-anchor="end" font-weight="700" fill="#81f7df">{count}</text>
    </g>""")
    parts.append("  </g>\n</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    counts = {name: merged_count(repo) for repo, name in PROJECTS.items()}
    print(chart(counts, datetime.now(timezone.utc).date()))
