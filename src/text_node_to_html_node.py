from htmlnodes import LeafNode
from textnode import TextNode, TextType


def text_node_to_html_node(text_node: TextNode):
    text_type = text_node.text_type
    text = text_node.text
    url = text_node.url

    if text_type == TextType.TEXT:
        return LeafNode(None, text)
    if text_type == TextType.BOLD:
        return LeafNode("b", text)
    if text_type == TextType.ITALIC:
        return LeafNode("i", text)
    if text_type == TextType.CODE:
        return LeafNode("code", text)
    if text_type == TextType.LINK:
        return LeafNode("a", text, {"href": url})
    if text_type == TextType.IMAGE:
        return LeafNode("img", None, {"src": url, "alt": text})
    raise ValueError(f"Text type {text_type} is not supported")
