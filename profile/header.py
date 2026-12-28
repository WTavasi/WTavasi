"""Draws the animated profile header with live GitHub numbers.

Run by .github/workflows/profile.yml once a day. Writes four images to dist/:
header-dark.svg, header-light.svg and a narrower pair for phones.

To change what the header says, edit FACTS and STACK below.
"""
import datetime as dt
import json
import os
import pathlib
import random
import sys
import urllib.request

LOGIN = "WTavasi"
NAME = "Wyclef Tavasi"
ROLE = "Cloud, DevOps and Networking"
FACTS = [
    ("Role", ROLE),
    ("Available", "Full-time from January 2027"),
    ("Location", "United States"),
    ("Degree", "BSc Informatics and Computer Science"),
]
STACK = [
    ("Cloud", "AWS, Docker, Kubernetes, GitHub Actions"),
    ("Network", "Cisco, TCP/IP, VLANs, DNS, DHCP"),
    ("Backend", "NestJS, FastAPI, PostgreSQL, Redis"),
    ("Languages", "Python, TypeScript, Swift, C++, Java"),
]

THEMES = {
    "dark": dict(bg="#0d1117", line="#30363d", fg="#e6edf3", val="#c9d1d9", dots="#30363d",
                 key="#a78bfa", good="#3fb950", bad="#f85149", cloud="#58a6ff", side="#a78bfa"),
    "light": dict(bg="#ffffff", line="#d1d9e0", fg="#1f2328", val="#1f2328", dots="#c8d1da",
                  key="#8250df", good="#1a7f37", bad="#cf222e", cloud="#0969da", side="#8250df"),
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"

CLOUD = [
    "           .-+**+=:",
    "         :#@@@@@@@@@=",
    "        =@@@@@@@@@@@@#===-.",
    "        %@@@@@@@@@@@@@@@@@@%-",
    "       :@@@@@@@@@@@@@@@@@@@@@+",
    "   :*%@@@@@@@@@@@@@@@@@@@@@@@%-:",
    "  -%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#:",
    "  *@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@%.",
    "  .#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#",
    "    -+##%%%%%%%%%%%%%%%%%%%%%%%%#+",
    "        .:::::::::::::::::::::.",
]
SERVER = ["+--------+", "| ##  :: |", "| ##  :: |", "+--------+"]


# ------------------------------------------------------------ GitHub numbers

QUERY = """query($login: String!, $from: DateTime, $to: DateTime) {
  user(login: $login) {
    createdAt
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar { totalContributions }
    }
  }
}"""


def ask(token, start=None, end=None):
    variables = {"login": LOGIN, "from": start and start.isoformat(), "to": end and end.isoformat()}
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": variables}).encode(),
        {"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": LOGIN},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        answer = json.load(response)
    if answer.get("errors"):
        sys.exit(f"GitHub returned an error: {answer['errors']}")
    return answer["data"]["user"]


def fetch_stats(token):
    user = ask(token)
    year = user["contributionsCollection"]
    start = dt.datetime.fromisoformat(user["createdAt"].replace("Z", "+00:00"))
    now, total = dt.datetime.now(dt.timezone.utc), 0
    while start < now:                      # GitHub answers for one year at a time
        end = min(start + dt.timedelta(days=364), now)
        part = ask(token, start, end)["contributionsCollection"]
        total += part["contributionCalendar"]["totalContributions"]
        start = end + dt.timedelta(days=1)
    return year["totalCommitContributions"], year["totalPullRequestContributions"], total


def stat_rows(stats):
    commits, pulls, total = stats
    return [("Commits", f"{commits:,} in the last year"),
            ("Pull requests", f"{pulls:,} in the last year"),
            ("Contributions", f"{total:,} in total")]


# ------------------------------------------------------------------- drawing

def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;")


def words(x, y, text, fill, advance, extra=""):
    """Text with a fixed width, so columns line up in every font."""
    return f'<text x="{x:g}" y="{y:g}" textLength="{len(text) * advance:g}" fill="{fill}" {extra}>{esc(text)}</text>'


def fact(x, y, cols, a, key, value, c):
    end = x + cols * a
    start = x + (len(key) + 2) * a
    dots = int((end - (len(value) + 1) * a - start) // a)
    fill = c["good"] if key in ("Role", "Available") else c["val"]
    return (words(x, y, key + ":", c["key"], a)
            + (words(start, y, "." * dots, c["dots"], a) if dots > 1 else "")
            + words(end - len(value) * a, y, value, fill, a))


def art(c):
    """The cloud, three data streams and three servers. About 330 x 345."""
    rnd, out = random.Random(4), []
    for r, row in enumerate(CLOUD):
        for k, char in enumerate(row):
            if char != " ":
                out.append(f'<text class="s" x="{k * 9}" y="{14 + r * 15.2:.1f}" fill="{c["cloud"]}" '
                           f'style="animation-delay:-{(k % 13) * .25:.2f}s">{char}</text>')
    for s, x in enumerate((48, 165, 282)):
        middle = s == 1
        fill = c["good"] if middle else c["side"]
        for j in (-1, 0, 1):
            for r in range(7):
                delay = f"{r * .18 + (j + 1) * .35 - 3:.2f}s" + (",0s" if middle else "")
                out.append(f'<text class="{"g" if middle else "f"}" x="{x + j * 16 - 4.5}" y="{185 + r * 15.2:.1f}" '
                           f'fill="{fill}" style="animation-delay:{delay}">{rnd.choice("01")}</text>')
        for q, line in enumerate(SERVER):
            out.append(f'<text{" class=" + chr(34) + "d" + chr(34) if middle else ""} x="{x - 45}" y="{300 + q * 15.2:.1f}" '
                       f'textLength="90" fill="{fill}">{line}</text>')
    return "\n".join(out)


def style(c):
    return f""".s{{animation:s 3s ease-in-out infinite}}
@keyframes s{{0%,100%{{opacity:1}}50%{{opacity:.5}}}}
.f{{animation:f 1.5s linear infinite}}
.g{{animation:f 1.5s linear infinite,g 10s linear infinite}}
@keyframes f{{0%{{opacity:1}}60%,100%{{opacity:.15}}}}
@keyframes g{{0%,38%,82%,100%{{fill:{c['good']}}}41%,79%{{fill:{c['bg']}}}}}
.d{{animation:d 10s linear infinite}}
@keyframes d{{0%,38%,82%,100%{{fill:{c['good']}}}41%,79%{{fill:{c['bad']}}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}"""


def wide(c, stats):
    a, x, cols = 9, 405, 62
    out = [f'<g transform="translate(36 66)">{art(c)}</g>',
           words(x, 66, NAME, c["fg"], 21.5, 'font-size="36" font-weight="700"')]
    y = 106
    for title, rows in ((None, FACTS), ("Stack", STACK), ("GitHub", stat_rows(stats))):
        if title:
            y += 14
            left = x + (len(title) + 1) * a
            out.append(words(x, y, title, c["fg"], a, 'font-weight="700"')
                       + f'<line x1="{left}" x2="{x + cols * a}" y1="{y - 5}" y2="{y - 5}" stroke="{c["line"]}" stroke-width="2"/>')
            y += 27
        for key, value in rows:
            out.append(fact(x, y, cols, a, key, value, c))
            y += 27
    return 985, y + 6, 15, out


def phone(c, stats):
    a, x, cols = 10.3, 24, 42
    out = [words(x, 62, NAME, c["fg"], 26, 'font-size="43" font-weight="700"'),
           words(x, 98, ROLE, c["good"], 12.4, 'font-size="20.5"'),
           f'<g transform="translate(98 122) scale(.86)" font-size="15">{art(c)}</g>']
    y = 456
    for key, value in FACTS[1:3] + stat_rows(stats):
        out.append(fact(x, y, cols, a, key, value, c))
        y += 33
    return 480, y - 6, 17, out


def svg(layout, c, stats):
    w, h, size, parts = layout(c, stats)
    label = (f"{NAME}. {ROLE}. Available full-time from January 2027. United States. "
             + " ".join(f"{k}: {v}." for k, v in stat_rows(stats)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{esc(label)}" font-family="{MONO}" font-size="{size}">\n<style>text{{white-space:pre}}\n{style(c)}</style>\n'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>\n'
            + "\n".join(parts) + "\n</svg>\n")


def main():
    if len(sys.argv) == 4:                  # preview: header.py COMMITS PULLS TOTAL
        stats = tuple(int(n) for n in sys.argv[1:])
    else:
        stats = fetch_stats(os.environ["GITHUB_TOKEN"])
    out = pathlib.Path("dist")
    out.mkdir(exist_ok=True)
    for theme, colours in THEMES.items():
        (out / f"header-{theme}.svg").write_text(svg(wide, colours, stats))
        (out / f"header-phone-{theme}.svg").write_text(svg(phone, colours, stats))


if __name__ == "__main__":
    main()
