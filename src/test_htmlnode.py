import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_to_html(self):
        node = HTMLNode()
        self.assertRaises(NotImplementedError, node.to_html)

    def test_props_to_html_empty(self):
        node = HTMLNode()
        html_props = node.props_to_html()
        self.assertEqual(html_props, "")

    def test_props_to_html(self):
        node = HTMLNode(
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        html_props = node.props_to_html()
        self.assertEqual(html_props, ' href="https://www.google.com" target="_blank"')

    def test_repr(self):
        node_ch = HTMLNode("p")
        node = HTMLNode(
            "div",
            "ddd",
            [node_ch],
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            },
        )
        self.assertEqual(
            str(node),
            "HTMLNode(tag=div, value=ddd, children=[HTMLNode(tag=p, value=None, children=None, props=None)], props={'href': 'https://www.google.com', 'target': '_blank'})",
        )


if __name__ == "__main__":
    unittest.main()
