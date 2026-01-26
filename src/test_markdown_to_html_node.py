import unittest

from markdown_to_html_node import markdown_to_html_node


class TestMarkdownToHtmlNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        node = markdown_to_html_node("""
# h1

## h2

### h3

#### h4

##### h5

###### h6
""")
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>h1</h1><h2>h2</h2><h3>h3</h3><h4>h4</h4><h5>h5</h5><h6>h6</h6></div>",
        )

    def test_quotes(self):
        md = """
> line 1
> line 2
> line 3"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html, "<div><blockquote>line 1 line 2 line 3</blockquote></div>"
        )

    def test_ordered_list(self):
        md = """
1. item1
2. item2
3. item3
"""
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ol><li>item1</li><li>item2</li><li>item3</li></ol></div>",
        )

    def test_unordered_list(self):
        md = """
- item1
- item2
- item3
"""
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ul><li>item1</li><li>item2</li><li>item3</li></ul></div>",
        )
