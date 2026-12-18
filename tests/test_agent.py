import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from festival_trip.core import plan, demo_data, chart_svg
from festival_trip.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class TestFestival(unittest.TestCase):
    def setUp(self): self.r=plan(demo_data())
    def test_cost_math(self):
        x=self.r["items"][0]; self.assertEqual((x["days"],x["nights"]), (3,3))
        self.assertEqual(x["per_person"], 180+90*3+140); self.assertEqual(x["total"], 1180)
    def test_overlap_detected(self):
        self.assertEqual(self.r["overlaps"], [["Solstice Lights Festival","Riverbend Folk Weekend"]])
    def test_best_value_and_budget(self):
        self.assertIn(self.r["best_value"], [x["name"] for x in self.r["items"]])
        self.assertTrue(all(x["total"]<=1600 for x in self.r["items"] if x["name"] in self.r["within_budget"]))
    def test_days_until(self): self.assertGreater(self.r["items"][0]["days_until"], 180)
    def test_invalid(self):
        with self.assertRaises(ValueError): plan({"festivals":[]})
        bad=demo_data(); bad["festivals"][0]["end"]="2027-07-01"
        with self.assertRaises(ValueError): plan(bad)
    def test_chart_deterministic(self): self.assertEqual(chart_svg(self.r), chart_svg(plan(demo_data())))
    def test_i18n_parity(self):
        blocks=re.findall(r'"(en|pt|es)": \{([^}]*)\}', PAGE)
        self.assertEqual([b[0] for b in blocks], ["en","pt","es"])
        keys=[set(re.findall(r'"(\w+)":', b[1])) for b in blocks]
        self.assertEqual(keys[0], keys[1]); self.assertEqual(keys[0], keys[2])
        self.assertIn("localStorage", PAGE); self.assertIn('data-lang="pt"', PAGE)
    def test_readmes_link(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            t=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ["README.md","README.pt-BR.md","README.es.md"]: self.assertIn(other,t)
if __name__=="__main__": unittest.main()
