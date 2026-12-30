"""Render the most recent 90 days of GitHub contributions."""
import json
import os
from datetime import date, timedelta
from pathlib import Path
from urllib.request import Request, urlopen


def daily_counts():
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            weeks { contributionDays { date contributionCount } }
          }
        }
      }
    }
    """
    payload = {"query": query, "variables": {"login": os.environ["GITHUB_REPOSITORY_OWNER"]}}
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                 "Content-Type": "application/json"},
    )
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise ValueError(result["errors"])
    calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [(date.fromisoformat(day["date"]), day["contributionCount"])
            for week in calendar["weeks"] for day in week["contributionDays"]][-90:]
    if len(days) != 90 or days[-1][0] - days[0][0] != timedelta(days=89):
        raise ValueError("Expected 90 consecutive contribution days")
    return [count for _, count in days]


def render(counts):
    current = best = 0
    for count in counts:
        current = current + 1 if count else 0
        best = max(best, current)
    active = sum(count > 0 for count in counts)
    summary = f"{active} active days, {current} consecutive days, longest run {best}"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 246" role="img">',
        f'<title>GitHub activity over 90 days — {summary}</title>',
        '<rect width="1000" height="246" rx="18" fill="#0d2935"/>',
        '<g font-family="system-ui,Arial,sans-serif" fill="#f4fcff">',
        '<text x="36" y="41" font-size="21" font-weight="700" fill="#91e9d6">GitHub activity · Last 90 days</text>',
    ]
    for x, value, label in [(36, active, "Active days"), (228, current, "Current streak"),
                            (420, best, "Longest streak")]:
        svg.append(f'<text x="{x}" y="134" font-size="62" font-weight="700">{value}</text>')
        svg.append(f'<text x="{x}" y="171" font-size="20">{label}</text>')
    svg.append(f'<text x="36" y="218" fill="#b9cfdd" font-size="18">{sum(counts):,} contributions</text>')
    colors = ["#264651", "#297c79", "#40b6a5", "#91e9d6", "#ffca72"]
    for i, count in enumerate(counts, start=1):
        x, y = 640 + (i // 7) * 25, 25 + (i % 7) * 24
        color = colors[sum(count >= limit for limit in (1, 3, 6, 10))]
        svg.append(f'<rect x="{x}" y="{y}" width="20" height="19" rx="4" fill="{color}"/>')
    svg.append('<text x="640" y="219" fill="#b9cfdd" font-size="17">Less</text>')
    for i, color in enumerate(colors):
        svg.append(f'<rect x="{690+i*24}" y="204" width="19" height="16" rx="3" fill="{color}"/>')
    svg.append('<text x="817" y="219" fill="#b9cfdd" font-size="17">More</text>')
    svg.append('<text x="955" y="219" text-anchor="end" fill="#91e9d6" font-size="17">Today ↑</text>')
    return "\n".join(svg + ["</g></svg>", ""])


if __name__ == "__main__":
    Path("assets/activity.svg").write_text(render(daily_counts()), encoding="utf-8")
