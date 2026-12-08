import unittest
from pathlib import Path

from tools.inventory_builder import build_ansible_json, load_cmdb, render_ini
from tools.preflight_check import run_preflight

SAMPLE_CSV = Path(__file__).resolve().parent.parent / "inventory" / "cmdb.example.csv"


class TestAutomationTools(unittest.TestCase):
    def test_inventory_builder_json(self):
        rows = load_cmdb(SAMPLE_CSV)
        inv = build_ansible_json(rows)
        self.assertIn("linux_web", inv)
        self.assertIn("windows_ad", inv)
        self.assertEqual(inv["_meta"]["hostvars"]["dc-01"]["ansible_connection"], "winrm")
        self.assertEqual(inv["_meta"]["hostvars"]["core-sw-01"]["ansible_network_os"], "cisco.ios.ios")

    def test_inventory_builder_ini(self):
        ini = render_ini(load_cmdb(SAMPLE_CSV))
        self.assertIn("[linux_web]", ini)
        self.assertIn("lab-web-01 ansible_host=192.0.2.21", ini)

    def test_preflight_dry_run(self):
        results = run_preflight(SAMPLE_CSV, timeout=1.0, workers=4, dry_run=True)
        self.assertEqual(len(results), 5)
        self.assertTrue(all(r["reachable"] for r in results))


if __name__ == "__main__":
    unittest.main()
