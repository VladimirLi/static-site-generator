import unittest

from extractors import extract_markdown_images, extract_markdown_links, extract_title


class TestExtractMarkdownImages(unittest.TestCase):
    def test_single_image(self):
        self.assertEqual(
            extract_markdown_images(
                '"This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif)"'
            ),
            [("rick roll", "https://i.imgur.com/aKaOqIh.gif")],
        )

    def test_multiple_images(self):
        self.assertEqual(
            extract_markdown_images(
                "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
            ),
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
        )

    def test_broken_image_tag(self):
        self.assertEqual(
            extract_markdown_images(
                "This is text with a [rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
            ),
            [
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
        )


class TestExtractMarkdownLinks(unittest.TestCase):
    def test_multiple_links(self):
        self.assertEqual(
            extract_markdown_links(
                "This is text with a [rick roll](https://i.imgur.com/aKaOqIh.gif) and [obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
            ),
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
        )

    def test_one_link_and_one_image(self):
        self.assertEqual(
            extract_markdown_links(
                "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and [obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
            ),
            [
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
        )


class TestExtractTitle(unittest.TestCase):
    def test_with_title(self):
        title = extract_title("""# Hello world

This is a test""")
        self.assertEqual(title, "Hello world")

    def test_no_title(self):
        self.assertRaises(Exception, lambda: extract_title("Hello world"))
