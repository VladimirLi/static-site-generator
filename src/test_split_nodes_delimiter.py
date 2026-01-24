import unittest

from split_nodes_delimiter import split_nodes_delimiter
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_single_block(self):
        node = TextNode("**Bold 1**", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [TextNode("Bold 1", TextType.BOLD)],
        )

    def test_multiple_blocks(self):
        node = TextNode("**Bold 1****Bold 2**", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [TextNode("Bold 1", TextType.BOLD), TextNode("Bold 2", TextType.BOLD)],
        )

    def test_multiple_blocks_apart(self):
        node = TextNode("A **Bold 1** and **Bold 2**.", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("A ", TextType.TEXT),
                TextNode("Bold 1", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("Bold 2", TextType.BOLD),
                TextNode(".", TextType.TEXT),
            ],
        )

    def test_multiple_old_nodes_bold_deliminator(self):
        self.assertEqual(
            split_nodes_delimiter(
                [
                    TextNode("A **Bold 1** and **Bold 2**.", TextType.TEXT),
                    TextNode("Something Bold", TextType.BOLD),
                    TextNode("Something Italic", TextType.ITALIC),
                    TextNode("Regular text with `code block`", TextType.TEXT),
                ],
                "**",
                TextType.BOLD,
            ),
            [
                TextNode("A ", TextType.TEXT),
                TextNode("Bold 1", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("Bold 2", TextType.BOLD),
                TextNode(".", TextType.TEXT),
                TextNode("Something Bold", TextType.BOLD),
                TextNode("Something Italic", TextType.ITALIC),
                TextNode("Regular text with `code block`", TextType.TEXT),
            ],
        )

    def test_italic_deliminator(self):
        self.assertEqual(
            split_nodes_delimiter(
                [TextNode(" _Italic block _ here ", TextType.TEXT)],
                "_",
                TextType.ITALIC,
            ),
            [
                TextNode(" ", TextType.TEXT),
                TextNode("Italic block ", TextType.ITALIC),
                TextNode(" here ", TextType.TEXT),
            ],
        )

    def test_code_deliminator(self):
        self.assertEqual(
            split_nodes_delimiter(
                [TextNode("This is a `code block` ", TextType.TEXT)], "`", TextType.CODE
            ),
            [
                TextNode("This is a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" ", TextType.TEXT),
            ],
        )

    def test_raises_value_err(self):
        self.assertRaises(
            ValueError,
            lambda: split_nodes_delimiter(
                [TextNode("_ Italic with no ending", TextType.TEXT)],
                "_",
                TextType.ITALIC,
            ),
        )
