import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from child_support.core import analyze, chart_svg, demo_tasks, validate
from child_support.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestChildSupport(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_tasks())
        self.assertEqual(s["count"], 10)
        self.assertEqual(s["done"], 4)
        self.assertEqual(s["coverage_pct"], 40.0)
        self.assertEqual(s["overdue_count"], 2)
        self.assertEqual([t["title"] for t in s["overdue"]],
                         ["Library books return", "Dentist appointment"])
        self.assertEqual(s["pending_h"], 9.5)
        self.assertEqual(s["tasks"][0]["due_in_days"], -3)

    def test_load_and_most_overloaded(self):
        s = analyze(demo_tasks())
        self.assertEqual(s["load"]["Bruno"]["pending_h"], 4.0)
        self.assertEqual(s["load"]["Ana"]["pending_h"], 3.5)
        self.assertEqual(s["most_overloaded"], {"owner": "Bruno", "pending_h": 4.0, "pending": 2})
        self.assertEqual(s["by_category"]["transport"], {"total": 2, "done": 1, "pending": 1})

    def test_rebalance(self):
        r = analyze(demo_tasks())["rebalance"]
        self.assertEqual(r["from"], "Bruno")
        self.assertEqual(r["to"], "Diego")
        self.assertEqual(r["task"], "Dentist appointment")
        self.assertEqual(r["from_pending_h_after"], 2.0)
        self.assertEqual(r["to_pending_h_after"], 3.0)
        balanced = [
            {"title": "A", "category": "food", "owner": "Ana", "due_in_days": 1, "effort_h": 1, "done": False},
            {"title": "B", "category": "rest", "owner": "Bruno", "due_in_days": 1, "effort_h": 1, "done": False},
        ]
        self.assertIsNone(analyze(balanced)["rebalance"])

    def test_portuguese_aliases(self):
        tasks = [{"titulo": "Buscar na escola", "categoria": "transport",
                  "responsavel": "Ana", "prazo_dias": -1, "esforco_h": 1, "feito": False}]
        s = analyze(tasks)
        self.assertEqual(s["overdue_count"], 1)
        self.assertEqual(s["tasks"][0]["owner"], "Ana")

    def test_validation(self):
        base = demo_tasks()[0]
        for bad in ([], [dict(base, category="school")], [dict(base, title=" ")],
                    [dict(base, owner="")], [dict(base, effort_h=0)],
                    [dict(base, effort_h=99)], [dict(base, due_in_days=999)],
                    [dict(base, done="yes")], ["nope"]):
            with self.assertRaises(ValueError):
                validate(bad)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_tasks()), chart_svg(demo_tasks()))
        svg = chart_svg(demo_tasks())
        self.assertIn("Support timeline", svg)
        self.assertIn("Bruno", svg)
        self.assertIn("coverage 40.0%", svg)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1158-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        keys = ["title", "subtitle", "timeline", "coverage", "overdue", "load",
                "rebalance", "cards", "analyze", "limits", "transport",
                "health_admin", "rebmove"]
        i18n = PAGE.split("const I18N={", 1)[1].split("};", 1)[0]
        for key in keys:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z_])' + key + r':"', i18n)), 3, key)
        # equivalent key sets across the three dictionaries
        dicts = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.*?)\}(?:,|\};)", PAGE, re.S)
            dicts[lang] = set(re.findall(r'(?<![A-Za-z_])(\w+):"', m.group(1)))
        self.assertEqual(dicts["en"], dicts["pt"])
        self.assertEqual(dicts["en"], dicts["es"])

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/logo.svg", "assets/print.png",
                         "assets/grafico.svg", "11580", "/api/support"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/apoio.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh)["tasks"])
        self.assertEqual(s["count"], 10)
        self.assertEqual(s["coverage_pct"], 40.0)


if __name__ == "__main__":
    unittest.main()
