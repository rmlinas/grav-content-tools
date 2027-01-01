from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from grav_content import inventory, metadata, slug


class TestPages(unittest.TestCase):
    def test_example(self):
        self.assertEqual(inventory("example")[0]["route"], "/guides/woodland")

    def test_unicode(self):
        self.assertEqual(slug("02.Žalia _ Žolė"), "žalia-žolė")

    def test_invalid(self):
        for text in ["---\nfoo", "---\n- a\n---"]:
            with self.assertRaises(ValueError):
                metadata(text)

    def test_root_and_hidden(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".hidden.md").touch()
            (root / "default.md").write_text("---\npublished: false\n---\nBody")
            self.assertEqual(inventory(root), [dict(route="/", title="", path="default.md", published=False)])

    def test_missing(self):
        with self.assertRaises(ValueError):
            inventory("example/missing")

    def test_links(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").touch()
            (root / "b.md").symlink_to(root / "a.md")
            self.assertEqual(len(inventory(root)), 1)
