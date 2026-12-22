import json
import unittest
import namumark


class RendererTest(unittest.TestCase):
    def test_render(self):
        self.assertIn("<h2>제목</h2>", namumark.render_html("== 제목 ==\n"))
        self.assertEqual(json.loads(namumark.render_ast_json("본문"))["type"], "document")
        self.assertIsInstance(namumark.render_html(""), str)
        with self.assertRaises(ValueError):
            namumark.render_html("a\0b")


if __name__ == "__main__":
    unittest.main()
