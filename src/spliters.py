from typing import Literal, LiteralString

from extractors import extract_markdown_images, extract_markdown_links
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


def split_nodes_image(old_nodes: list[TextNode]):
    return split_node_link_or_image(old_nodes, "image")


def split_nodes_link(old_nodes: list[TextNode]):
    return split_node_link_or_image(old_nodes, "link")


LinkOrImageType = Literal["link", "image"]


def raise_invalid_link_or_image_type():
    raise ValueError(f'Invalid type {type} not one of: ["link", "image"]')


def get_extractor(type: LinkOrImageType):
    if type == "link":
        return extract_markdown_links
    if type == "image":
        return extract_markdown_images
    raise_invalid_link_or_image_type()


def get_text_type(type: LinkOrImageType):
    if type == "link":
        return TextType.LINK
    if type == "image":
        return TextType.IMAGE
    raise_invalid_link_or_image_type()


def get_formatter(type: LinkOrImageType):
    if type == "link":
        return lambda x: f"[{x[0]}]({x[1]})"
    if type == "image":
        return lambda x: f"![{x[0]}]({x[1]})"
    raise_invalid_link_or_image_type()


def split_node_link_or_image(old_nodes: list[TextNode], type: LinkOrImageType):
    new_nodes = []
    extract = get_extractor(type)
    text_type = get_text_type(type)
    formatter = get_formatter(type)
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        parts = extract(node.text)
        rest = node.text
        for part in parts:
            before, rest = rest.split(formatter(part), 1)
            if len(before):
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(part[0], text_type, part[1]))
        if len(rest):
            new_nodes.append(TextNode(rest, TextType.TEXT))
    return new_nodes


def text_to_text_nodes(text: str):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
