from typing import Literal

from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: Literal["`", "**", "_"], text_type: TextType
):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        rest = node.text
        if rest.count(delimiter) % 2 != 0:
            raise ValueError(f"Closing deliminator not found in: {rest}")
        while delimiter in rest:
            before, current, rest = rest.split(delimiter, 2)
            if len(before):
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(current, text_type))
        if len(rest):
            new_nodes.append(TextNode(rest, TextType.TEXT))
    return new_nodes
