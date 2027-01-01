import json, math, re, sys, urllib.request
from datetime import datetime, timezone

USER = "vivaan2005"   # LeetCode username
FILE = "leetcode.svg"

QUERY = """query($u:String!){
 allQuestionsCount{difficulty count}
 matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}}
 userContestRanking(username:$u){rating topPercentage}
 userContestRankingHistory(username:$u){attended rating contest{startTime}}
}"""

def fetch():
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0",
                 "Referer": "https://leetcode.com"})
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if res.get("errors") or not res["data"]["matchedUser"]:
        sys.exit(f"LeetCode error: {res.get('errors', 'user not found')}")
    return res["data"]

def sub(svg, pattern, repl, count=1):
    # \g<1> = jo text pehle tha, woh waisa hi rahega
    new, n = re.subn(pattern, lambda m: m.group(1) + repl + m.group(2), svg, count=count)
    if n == 0:
        sys.exit(f"SVG mein pattern nahi mila: {pattern}")
    return new

def render(svg, d):
    total = {x["difficulty"]: x["count"] for x in d["allQuestionsCount"]}
    done = {x["difficulty"]: x["count"]
            for x in d["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]}
    solved = done["All"]

    # ring aur "solved"
    arc = 2 * math.pi * 62 * solved / total["All"]
    svg = sub(svg, r'(class="d"[^>]*stroke-dasharray=")[^"]*(")', f"{arc:.1f} 390")
    svg = sub(svg, r'(<text x="94" y="180"[^>]*>)\d+(</text>)', str(solved))

    # Easy / Medium / Hard
    for level, y, color in (("Easy", 108, "#5EEAD4"), ("Medium", 168, "#FCD34D"), ("Hard", 228, "#FDA4AF")):
        svg = sub(svg, rf'(<text x="678" y="{y}"[^>]*>)[^<]*(</text>)', f"{done[level]} / {total[level]}")
        width = round(456 * done[level] / max(solved, 1))
        svg = sub(svg, rf'(width=")\d+(" height="7" rx="3.5" fill="{color}")', str(width))

    hist = [h for h in d["userContestRankingHistory"] or [] if h["attended"]]
    rank = d["userContestRanking"]
    if not hist or not rank:
        return svg

    ratings = [h["rating"] for h in hist]
    times = [h["contest"]["startTime"] for h in hist]
    lo, hi = min(ratings), max(ratings)
    t0, t1 = times[0], times[-1]

    svg = sub(svg, r'(<text x="20" y="362"[^>]*>)[^<]*(</text>)', str(round(rank["rating"])))
    svg = sub(svg, r'(<text x="229" y="362"[^>]*>)[^<]*(</text>)', str(round(hi)))
    svg = sub(svg, r'(<text x="709" y="362"[^>]*>)[^<]*(</text>)', f"Top {rank['topPercentage']:.2f}%")

    # graph
    def ypos(r):
        return 393 + (hi - r) * 153 / max(hi - lo, 1)
    pts = [(round(79 + 615 * (t - t0) / max(t1 - t0, 1)), round(ypos(r)))
           for t, r in zip(times, ratings)]
    line = " ".join(f"{x} {y}" for x, y in pts)
    svg = sub(svg, r'(<polygon points=")[^"]*(")', f"{line} {pts[-1][0]} 552 79 552")
    svg = sub(svg, r'(<polyline class="l" points=")[^"]*(")', line)

    length = max(1600, math.ceil(sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))))
    svg = sub(svg, r'(\.l\{stroke-dasharray:)\d+(;)', str(length))
    svg = sub(svg, r'(@keyframes line\{from\{stroke-dashoffset:)\d+(\})', str(length))

    best = pts[ratings.index(hi)]
    svg = sub(svg, r'(<circle )cx="[^"]*" cy="[^"]*"( r="5")', f'cx="{best[0]}" cy="{best[1]}"')

    # grid lines aur labels
    step = 100
    while (hi - lo) / step > 6:
        step *= 2
    grid = "".join(
        f'<path d="M64 {ypos(v):.2f}H710" stroke="#fff" stroke-opacity=".09"/>'
        f'<text x="56" y="{ypos(v) + 6:.2f}" font-size="16" text-anchor="end" opacity=".7">{v}</text>'
        for v in range(math.floor(hi / step) * step, math.ceil(lo) - 1, -step))
    svg = sub(svg, r'(Top [\d.]+%</text>).*?(<polygon)', grid)

    # neeche ki dates
    for x, t in ((64, t0), (709, t1)):
        month = datetime.fromtimestamp(t, timezone.utc).strftime("%b %Y")
        svg = sub(svg, rf'(<text x="{x}" y="575"[^>]*>)[^<]*(</text>)', month)
    return svg

if __name__ == "__main__":
    with open(FILE, encoding="utf-8") as f:
        old = f.read()
    new = render(old, fetch())
    with open(FILE, "w", encoding="utf-8") as f:
        f.write(new)
    print("updated")
