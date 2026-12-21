"""Smoke tests for static page routes served by server.py (stdlib unittest)."""
import subprocess
import sys
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ServerRoutesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.port = 18771
        cls.proc = subprocess.Popen(
            [sys.executable, "server.py"],
            cwd=str(ROOT),
            env={"PORT": str(cls.port), "PATH": "/usr/bin:/bin"},
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        deadline = time.time() + 5
        while time.time() < deadline:
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{cls.port}/health", timeout=1).close()
                return
            except Exception:
                time.sleep(0.1)
        raise RuntimeError("server.py did not start in time")

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        cls.proc.wait(timeout=5)

    def _status_and_type(self, path):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=3) as resp:
                return resp.status, resp.headers.get("Content-Type", "")
        except urllib.error.HTTPError as err:
            return err.code, err.headers.get("Content-Type", "")

    def test_public_routes(self):
        for path, want_ct in [
            ("/", "text/html"),
            ("/index.html", "text/html"),
            ("/privacy.html", "text/html"),
            ("/assets/site.css", "text/css"),
        ]:
            code, ct = self._status_and_type(path)
            self.assertEqual(code, 200, path)
            self.assertIn(want_ct, ct, path)

    def test_drafts_not_served(self):
        for path in ("/drafts/terms.html", "/terms.html"):
            code, _ = self._status_and_type(path)
            self.assertEqual(code, 404, path)


if __name__ == "__main__":
    unittest.main()
