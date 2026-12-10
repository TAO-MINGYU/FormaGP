import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
JULIAPKG_JSON = REPO_ROOT / "formagp" / "juliapkg.json"
DEV_CONFIG_SCRIPT = REPO_ROOT / "formagp" / "test" / "generate_dev_juliapkg.py"
FORMAGPCORE_UUID = "2f3e6290-2e47-47bb-9210-7339612df57d"
FORMAGPCORE_URL = "https://github.com/TAO-MINGYU/FormaGPCore.jl"


class TestJuliaPkgConfig(unittest.TestCase):
    def test_release_config_pins_formagpcore_tag(self):
        config = json.loads(JULIAPKG_JSON.read_text(encoding="utf-8"))
        package = config["packages"]["FormaGPCore"]

        self.assertEqual(package["uuid"], FORMAGPCORE_UUID)
        self.assertEqual(package["url"], FORMAGPCORE_URL)
        self.assertEqual(package["rev"], "0.1.0")
        self.assertEqual(package["preferences"], {"precompile_float64": False})
        self.assertNotIn("path", package)
        self.assertNotIn("dev", package)

    def test_dev_script_replaces_release_source_with_local_path(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_path = Path(tmp_dir) / "juliapkg.json"
            config_path.write_text(
                JULIAPKG_JSON.read_text(encoding="utf-8"), encoding="utf-8"
            )
            backend_path = "/workspace/FormaGPCore"

            subprocess.run(
                [
                    sys.executable,
                    str(DEV_CONFIG_SCRIPT),
                    str(config_path),
                    backend_path,
                ],
                check=True,
            )

            package = json.loads(config_path.read_text(encoding="utf-8"))["packages"][
                "FormaGPCore"
            ]

        self.assertEqual(package["uuid"], FORMAGPCORE_UUID)
        self.assertEqual(package["path"], backend_path)
        self.assertIs(package["dev"], True)
        self.assertEqual(package["preferences"], {"precompile_float64": False})
        self.assertNotIn("url", package)
        self.assertNotIn("rev", package)


if __name__ == "__main__":
    unittest.main()
