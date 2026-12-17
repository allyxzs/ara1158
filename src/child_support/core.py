"""Core of ARA 1158 Child Support Network.

Practical support tasks for a child, shared across a support network:
coverage, overdue pending tasks, load per person, the most overloaded
person and a deterministic rebalancing suggestion. Local and private.
"""
from collections import Counter, defaultdict
from xml.sax.saxutils import escape

CATEGORIES = {"transport", "food", "homework", "health_admin", "rest", "other"}

# Portuguese aliases are accepted on input and normalized to English keys.
ALIASES = {
    "titulo": "title", "categoria": "category", "responsavel": "owner",
    "prazo_dias": "due_in_days", "esforco_h": "effort_h", "feito": "done",
}


def _normalize(task):
    if not isinstance(task, dict):
        raise ValueError("task must be an object")
    t = {ALIASES.get(k, k): v for k, v in task.items()}
    title = str(t.get("title", "")).strip()
    if not title:
        raise ValueError("task without title")
    category = t.get("category")
    if category not in CATEGORIES:
        raise ValueError(f"unknown category: {category}")
    owner = str(t.get("owner", "")).strip()
    if not owner:
        raise ValueError(f"task without owner: {title}")
    try:
        due = int(t["due_in_days"])
        effort = float(t["effort_h"])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"bad due_in_days/effort_h: {title}") from None
    if isinstance(t.get("due_in_days"), bool) or not (-60 <= due <= 365):
        raise ValueError(f"due_in_days out of range (-60..365): {title}")
    if not (0 < effort <= 40):
        raise ValueError(f"effort_h out of range (0..40]: {title}")
    done = t.get("done", False)
    if not isinstance(done, bool):
        raise ValueError(f"done must be true/false: {title}")
    return {"title": title, "category": category, "owner": owner,
            "due_in_days": due, "effort_h": round(effort, 2), "done": done}


def validate(tasks):
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("no tasks")
    return [_normalize(t) for t in tasks]


def _rebalance(pending, load):
    """Suggest moving one pending task from most to least loaded person."""
    if len(load) < 2:
        return None
    ranked = sorted(load.items(), key=lambda kv: (-kv[1]["pending_h"], kv[0]))
    most, least = ranked[0], ranked[-1]
    diff = round(most[1]["pending_h"] - least[1]["pending_h"], 2)
    if diff <= 0:
        return None
    candidates = [t for t in pending if t["owner"] == most[0]]
    if not candidates:
        return None
    half = diff / 2
    pick = min(candidates,
               key=lambda t: (abs(t["effort_h"] - half), t["due_in_days"], t["title"]))
    return {"task": pick["title"], "from": most[0], "to": least[0],
            "effort_h": pick["effort_h"],
            "from_pending_h_after": round(most[1]["pending_h"] - pick["effort_h"], 2),
            "to_pending_h_after": round(least[1]["pending_h"] + pick["effort_h"], 2)}


def analyze(tasks):
    norm = validate(tasks)
    ordered = sorted(norm, key=lambda t: (t["due_in_days"], t["title"]))
    done = [t for t in ordered if t["done"]]
    pending = [t for t in ordered if not t["done"]]
    overdue = [t for t in pending if t["due_in_days"] < 0]
    due_soon = [t for t in pending if 0 <= t["due_in_days"] <= 7]

    load = defaultdict(lambda: {"tasks": 0, "done": 0, "pending": 0,
                                "pending_h": 0.0, "done_h": 0.0, "overdue": 0})
    for t in ordered:
        e = load[t["owner"]]
        e["tasks"] += 1
        if t["done"]:
            e["done"] += 1
            e["done_h"] += t["effort_h"]
        else:
            e["pending"] += 1
            e["pending_h"] += t["effort_h"]
            if t["due_in_days"] < 0:
                e["overdue"] += 1
    load = {name: {**e, "pending_h": round(e["pending_h"], 2),
                   "done_h": round(e["done_h"], 2)}
            for name, e in sorted(load.items())}
    most = None
    if load:
        name, e = sorted(load.items(), key=lambda kv: (-kv[1]["pending_h"], kv[0]))[0]
        most = {"owner": name, "pending_h": e["pending_h"], "pending": e["pending"]}

    by_category = {}
    for cat in sorted(CATEGORIES):
        items = [t for t in ordered if t["category"] == cat]
        if items:
            by_category[cat] = {"total": len(items),
                                "done": sum(1 for t in items if t["done"]),
                                "pending": sum(1 for t in items if not t["done"])}

    total_h = round(sum(t["effort_h"] for t in ordered), 2)
    done_h = round(sum(t["effort_h"] for t in done), 2)
    return {
        "agent": "ara1158", "date": "2026-12-17",
        "count": len(ordered), "done": len(done), "pending": len(pending),
        "coverage_pct": round(100 * len(done) / len(ordered), 1),
        "effort_coverage_pct": round(100 * done_h / total_h, 1) if total_h else 0.0,
        "total_h": total_h, "done_h": done_h,
        "pending_h": round(total_h - done_h, 2),
        "overdue_count": len(overdue), "overdue": overdue,
        "due_soon_count": len(due_soon),
        "owners": sorted(load), "load": load,
        "most_overloaded": most,
        "rebalance": _rebalance(pending, load),
        "by_category": by_category,
        "tasks": ordered,
    }


def demo_tasks():
    return [
        {"title": "School pickup", "category": "transport", "owner": "Ana",
         "due_in_days": -2, "effort_h": 1.5, "done": True},
        {"title": "Library books return", "category": "other", "owner": "Ana",
         "due_in_days": -3, "effort_h": 0.5, "done": False},
        {"title": "Dentist appointment", "category": "health_admin", "owner": "Bruno",
         "due_in_days": -1, "effort_h": 2.0, "done": False},
        {"title": "Reading homework", "category": "homework", "owner": "Carla",
         "due_in_days": 0, "effort_h": 1.0, "done": False},
        {"title": "Bath and bedtime routine", "category": "rest", "owner": "Bruno",
         "due_in_days": 0, "effort_h": 1.0, "done": True},
        {"title": "Weekly groceries", "category": "food", "owner": "Diego",
         "due_in_days": 1, "effort_h": 2.5, "done": True},
        {"title": "Afternoon rest routine", "category": "rest", "owner": "Diego",
         "due_in_days": 1, "effort_h": 1.0, "done": False},
        {"title": "Football practice ride", "category": "transport", "owner": "Bruno",
         "due_in_days": 2, "effort_h": 2.0, "done": False},
        {"title": "Meal prep for the week", "category": "food", "owner": "Ana",
         "due_in_days": 3, "effort_h": 3.0, "done": False},
        {"title": "Vaccination card update", "category": "health_admin", "owner": "Carla",
         "due_in_days": 5, "effort_h": 0.5, "done": True},
    ]


def chart_svg(tasks):
    """Timeline of support tasks + pending load bars, mint on dark."""
    s = analyze(tasks)
    ordered = s["tasks"]
    lo = min(t["due_in_days"] for t in ordered)
    hi = max(t["due_in_days"] for t in ordered)
    span = max(hi - lo, 1)
    owners = s["owners"]
    lane = {name: 130 + i * 52 for i, name in enumerate(owners)}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 520" role="img" '
           'aria-label="Child support task timeline and pending load">',
           '<rect width="880" height="520" fill="#04150f"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" '
           'fill="#ecfdf5">ARA 1158 — Support timeline (days from today)</text>',
           f'<text x="40" y="74" font-family="monospace" font-size="15" fill="#6ee7b7">'
           f'coverage {s["coverage_pct"]}% · overdue pending {s["overdue_count"]} · '
           f'pending {s["pending_h"]} h</text>']
    x0, x1 = 150, 820
    def x(due):
        return x0 + (due - lo) / span * (x1 - x0)
    # today marker
    if lo <= 0 <= hi:
        out.append(f'<line x1="{x(0):.1f}" y1="100" x2="{x(0):.1f}" y2="{130 + len(owners) * 52:.0f}" '
                   'stroke="#a7f3d0" stroke-width="2" stroke-dasharray="6 5"/>')
        out.append(f'<text x="{x(0) - 22:.1f}" y="96" font-family="monospace" font-size="13" '
                   'fill="#a7f3d0">today</text>')
    for name in owners:
        y = lane[name]
        out.append(f'<text x="40" y="{y + 5}" font-family="monospace" font-size="15" '
                   f'fill="#d1fae5">{escape(name)}</text>')
        out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#134e3a" stroke-width="4" '
                   'stroke-linecap="round"/>')
    for t in ordered:
        cx, cy = x(t["due_in_days"]), lane[t["owner"]]
        if t["done"]:
            fill = "#34d399"
        elif t["due_in_days"] < 0:
            fill = "#fbbf24"
        else:
            fill = "#6ee7b7"
        out.append(f'<circle cx="{cx:.1f}" cy="{cy}" r="10" fill="{fill}" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<text x="{cx - 8:.1f}" y="{cy - 16}" font-family="monospace" font-size="11" '
                   f'fill="#a7f3d0">{t["due_in_days"]:+d}d</text>')
    # pending load bars
    by = 150 + len(owners) * 52
    out.append(f'<text x="40" y="{by}" font-family="monospace" font-size="16" font-weight="700" '
               'fill="#ecfdf5">Pending load (h)</text>')
    max_h = max((e["pending_h"] for e in s["load"].values()), default=1) or 1
    for i, name in enumerate(owners):
        e = s["load"][name]
        y = by + 18 + i * 34
        w = e["pending_h"] / max_h * 520
        out.append(f'<text x="40" y="{y + 16}" font-family="monospace" font-size="14" '
                   f'fill="#d1fae5">{escape(name)}</text>')
        out.append(f'<rect x="150" y="{y}" width="{w:.1f}" height="20" rx="10" fill="#34d399"/>')
        out.append(f'<text x="{160 + w:.1f}" y="{y + 16}" font-family="monospace" font-size="14" '
                   f'fill="#a7f3d0">{e["pending_h"]} h</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
