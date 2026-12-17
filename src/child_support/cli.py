import argparse, json, sys
from .core import analyze, chart_svg, demo_tasks
from .server import serve

TEXT = {
    "en": {"title": "ARA 1158 — Child Support Network (demo, 2026-12-17)",
           "done": "done", "pending": "pending", "overdue": "OVERDUE",
           "summary": "{count} tasks · coverage {coverage_pct}% · overdue pending {overdue_count} · pending {pending_h} h",
           "load": "Load per person (pending h)", "most": "Most overloaded",
           "rebalance": "Rebalance: move '{task}' from {from} to {to} ({effort_h} h)",
           "balanced": "Rebalance: loads are already balanced."},
    "pt": {"title": "ARA 1158 — Apoio de Crianças (demo, 2026-12-17)",
           "done": "feito", "pending": "pendente", "overdue": "ATRASADA",
           "summary": "{count} tarefas · cobertura {coverage_pct}% · atrasadas pendentes {overdue_count} · pendentes {pending_h} h",
           "load": "Carga por responsável (h pendentes)", "most": "Mais sobrecarregado",
           "rebalance": "Rebalanceamento: mover '{task}' de {from} para {to} ({effort_h} h)",
           "balanced": "Rebalanceamento: cargas já equilibradas."},
    "es": {"title": "ARA 1158 — Apoyo a la Infancia (demo, 2026-12-17)",
           "done": "hecho", "pending": "pendiente", "overdue": "VENCIDA",
           "summary": "{count} tareas · cobertura {coverage_pct}% · vencidas pendientes {overdue_count} · pendientes {pending_h} h",
           "load": "Carga por responsable (h pendientes)", "most": "Más sobrecargado",
           "rebalance": "Reequilibrio: mover '{task}' de {from} a {to} ({effort_h} h)",
           "balanced": "Reequilibrio: las cargas ya están equilibradas."},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for task in summary["tasks"]:
        status = t["done"] if task["done"] else t["pending"]
        flag = " " + t["overdue"] if (not task["done"] and task["due_in_days"] < 0) else ""
        print(f"- {task['due_in_days']:+3d}d {task['title']:<28} {task['category']:<12} "
              f"{task['owner']:<8} {task['effort_h']:>4} h  {status}{flag}")
    print(t["summary"].format(**summary))
    print(t["load"] + ": " + " · ".join(
        f"{name} {e['pending_h']} h" for name, e in summary["load"].items()))
    if summary["most_overloaded"]:
        m = summary["most_overloaded"]
        print(f"{t['most']}: {m['owner']} ({m['pending_h']} h)")
    r = summary["rebalance"]
    print(t["rebalance"].format(**r) if r else t["balanced"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1158 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1158")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "support", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_tasks()), a.lang); return 0
    if a.cmd == "support":
        if not a.arg:
            print("usage: ara1158 support exemplo/apoio.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["tasks"]), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_tasks()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
