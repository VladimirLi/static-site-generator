import unittest

from spliters import (
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    text_to_text_nodes,
)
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


class TestSplitNodesImage(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_images_mixed(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another [link](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(
                    " and another [link](https://i.imgur.com/3elNhQu.png)",
                    TextType.TEXT,
                ),
            ],
            new_nodes,
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_split_links(self):
        node = TextNode(
            "This is text with an [link](https://i.imgur.com/zjjcJKZ.png) and another [second link](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second link", TextType.LINK, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links_mixed(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another [link](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ",
                    TextType.TEXT,
                ),
                TextNode("link", TextType.LINK, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )


class TestTextToTextNodes(unittest.TestCase):
    def test_mixed_types(self):
        self.assertEqual(
            text_to_text_nodes(
                "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
            ),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )
