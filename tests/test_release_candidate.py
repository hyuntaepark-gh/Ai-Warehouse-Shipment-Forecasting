"""Publication boundary checks for the clean CFS source tree."""

from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from deployment.cfs_area_gate import load_approved_cfs
from deployment.page_publication import CFS_RELEASE_CHECKS, cfs_area_plan
from deployment.validate_public_data_package import validate_package
from navigation import LABELS, RESEARCH_ROUTES, ROUTES, WAREHOUSE_ROUTES
from release_policy import PUBLIC_HOLD
from verify_public_stage import ROOT, SOURCE_FILES, verify_source


class ReleaseCandidateTests(unittest.TestCase):
    def test_public_routes_render_without_private_authorization(self):
        app = AppTest.from_file(str(ROOT / "app.py"))
        self.assertEqual(len(set(ROUTES)),13)
        with patch("pandas.read_csv",side_effect=AssertionError("Private CSV must not load")):
            app.run(timeout=30)
            for route in ROUTES:
                app.sidebar.button(key="nav_"+route).click().run(timeout=30)
                self.assertFalse(app.exception,route)
                self.assertEqual(app.title[0].value,"AI Warehouse Shipment Forecasting" if route=="Executive Overview" else LABELS[route])
                self.assertFalse(app.get("download_button"))
                if route in RESEARCH_ROUTES:self.assertFalse(app.get("plotly_chart"))

    def test_public_summaries_do_not_activate_independent_cfs_data(self):
        app=AppTest.from_file(str(ROOT / "app.py"))
        app.session_state["navigation"]="Data Foundation"
        with patch("deployment.cfs_area_gate.load_approved_cfs") as gate,patch("cfs_area_coverage.render_coverage") as renderer:
            app.run(timeout=30)
            self.assertFalse(app.exception);gate.assert_not_called();renderer.assert_not_called()

    def test_conditional_decision_cannot_activate_the_plan(self):
        plan = cfs_area_plan()
        with self.assertRaises(ValueError):
            plan.validate({"status": "blocked", "release_checks": CFS_RELEASE_CHECKS}, service_id="test-service")
        with self.assertRaisesRegex(ValueError, "distribution of the CFS pilot files is denied"):
            plan.validate_git({}, repository="owner/repository")
        self.assertEqual(plan.download_scopes, {})

    def test_unreviewed_files_fail_source_build(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in SOURCE_FILES:
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, target)
            self.assertEqual(verify_source(root), SOURCE_FILES)
            (root / "runtime").mkdir()
            (root / "runtime" / "unreviewed.csv").write_bytes(b"example")
            with self.assertRaisesRegex(ValueError, "Unexpected source entry"):
                verify_source(root)

    def test_package_rejects_altered_file_bytes(self):
        plan = cfs_area_plan()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name, pin in plan.files.items():
                (root / name).write_bytes(b"!" * pin["bytes"])
            with self.assertRaisesRegex(ValueError, "reviewed bytes"):
                validate_package(root, {"files": plan.files})


if __name__ == "__main__":
    unittest.main()
