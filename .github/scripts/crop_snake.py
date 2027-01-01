"""Crop snk SVG to start July 2026 and add month labels.
snk has no start-date/month options; it always renders the last ~53 weeks.
Grid: cell x = 2 + week*16, viewBox="-16 -32 880 192".
Graph start = Sunday 52 weeks before the Sunday of current week (approx
GitHub last-year graph). We crop viewBox left edge to the week containing
2026-07-01 (clamped >=0) and inject month text labels above the grid.
"""
import datetime, re, sys

START = datetime.date(2026, 7, 1)
CELL = 16

def graph_start(today):
    sunday = today - datetime.timedelta(days=(today.weekday() + 1) % 7)
    return sunday - datetime.timedelta(weeks=52)

def process(path, today=None):
    today = today or datetime.date.today()
    svg = open(path).read()
    m = re.search(r'viewBox="(-?\d+) (-?\d+) (\d+) (\d+)" width="(\d+)" height="(\d+)"', svg)
    if not m:
        raise SystemExit(f"no viewBox in {path}")
    vx, vy, vw, vh, w, h = map(int, m.groups())
    gs = graph_start(today)
    crop_weeks = max(0, (START - gs).days // 7)
    # month labels: first week column of each month from max(START,gs)
    labels = []
    d = max(START, gs).replace(day=1)
    if d < max(START, gs):
        d = (d + datetime.timedelta(days=32)).replace(day=1)
    while d <= today:
        week = (d - gs).days // 7
        if week >= crop_weeks:
            x = 2 + week * CELL
            labels.append(f'<text x="{x}" y="-14" font-family="Segoe UI,Ubuntu,sans-serif" font-size="11" fill="#8b949e">{d.strftime("%b %y")}</text>')
        d = (d + datetime.timedelta(days=32)).replace(day=1)
    new_vx = vx + crop_weeks * CELL
    new_vw = vw - crop_weeks * CELL
    svg = svg.replace(m.group(0), f'viewBox="{new_vx} {vy} {new_vw} {vh}" width="{new_vw}" height="{h}"', 1)
    svg = svg.replace('</svg>', ''.join(labels) + '</svg>', 1)
    open(path, 'w').write(svg)
    print(path, 'graph_start', gs, 'crop_weeks', crop_weeks, 'labels', len(labels))

if __name__ == '__main__':
    for p in sys.argv[1:]:
        process(p)
