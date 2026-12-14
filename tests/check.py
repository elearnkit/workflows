"""Run the actual validation step with valid and invalid release directories."""
import base64
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import yaml

workflow = yaml.safe_load(Path(".github/workflows/sbom-validate.yml").read_text())
script = workflow["jobs"]["validate"]["steps"][-1]["run"]


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.output = self.root / "outputs"
        self.files = self.root / "release"
        self.files.mkdir()
        self.package = self.files / "example-1.0.tgz"
        self.package.write_bytes(b"package")
        self.sbom = self.files / "example-1.0.cdx.json"
        self.data = {
            "bomFormat": "CycloneDX", "version": 1, "specVersion": "1.6",
            "metadata": {"component": {"name": "example", "version": "1.0"}},
            "components": [],
        }
        self.sbom.write_text(json.dumps(self.data))

    def validate(self):
        return subprocess.run(
            ["bash", "-c", script], cwd=self.files, capture_output=True,
            env=dict(os.environ, GITHUB_OUTPUT=str(self.output), COMPONENT="example", VERSION="1.0")
        ).returncode

    def test_valid_and_modified_package(self):
        self.assertEqual(self.validate(), 0)
        outputs = dict(line.split("=", 1) for line in self.output.read_text().splitlines())
        self.assertEqual(outputs["subject"], self.package.name)
        self.assertEqual(outputs["sbom"], self.sbom.name)
        for expected in [0, 1]:
            result = subprocess.run(["sha256sum", "--check", "--strict"], cwd=self.files,
                                    input=base64.b64decode(outputs["manifest"]), capture_output=True)
            self.assertEqual(result.returncode, expected)
            self.package.write_bytes(b"changed")

    def test_invalid_metadata(self):
        for patch in [{"bomFormat": "other"}, {"specVersion": "x"}, {"version": 0},
                      {"metadata": {"component": {"name": "example", "version": "0.9"}}},
                      {"components": [{}]}, {"components": None}]:
            with self.subTest(patch=patch):
                self.sbom.write_text(json.dumps({**self.data, **patch}))
                self.assertNotEqual(self.validate(), 0)

    def test_multiple_json_documents(self):
        self.sbom.write_text(self.sbom.read_text() * 2)
        self.assertNotEqual(self.validate(), 0)

    def test_missing_sbom(self):
        self.sbom.unlink()
        self.assertNotEqual(self.validate(), 0)

    def test_ambiguous_inputs(self):
        for name in ["other.jar", "other.cdx.json", "unexpected.txt"]:
            with self.subTest(name=name):
                path = self.files / name
                path.write_bytes(self.sbom.read_bytes())
                self.assertNotEqual(self.validate(), 0)
                path.unlink()

    def test_empty_package(self):
        self.package.write_bytes(b"")
        self.assertNotEqual(self.validate(), 0)


if __name__ == "__main__":
    unittest.main()
