import re

from block import BlockType, block_to_block_type
from htmlnodes import LeafNode, ParentNode
from markdown_to_blocks import markdown_to_blocks
from spliters import text_to_text_nodes
from text_node_to_html_node import text_node_to_html_node


def markdown_to_html_node(md: str):
    md_blocks = markdown_to_blocks(md)
    main_node = ParentNode("div", [])
    for block in md_blocks:
        block_type = block_to_block_type(block)
        html_node = BLOCK_TYPE_TO_HTML_NODE_GETTER_MAP[block_type](block)
        main_node.children.append(html_node)
    return main_node


def text_to_children(text: str):
    text = text.replace("\n", " ")
    text_nodes = text_to_text_nodes(text)
    html_nodes = []
    for node in text_nodes:
        html_nodes.append(text_node_to_html_node(node))
    return html_nodes


def paragraphs_block_to_html(block: str):
    html_node = ParentNode("p", text_to_children(block))
    return html_node


def heading_block_to_html(block: str):
    heading_tag = None
    text = None
    for i in range(6, 0, -1):
        if block.startswith("#" * i + " "):
            text = block.lstrip("#" * i + " ")
            heading_tag = f"h{i}"
            break
    if heading_tag is None or text is None:
        raise ValueError("Invalid block passed to hearing_block_to_html: ", block)
    return ParentNode(heading_tag, text_to_children(text))


def code_block_to_html(block: str):
    return ParentNode("pre", [LeafNode("code", block.strip("```").lstrip("\n"))])


def quote_block_to_html(block: str):
    return ParentNode("blockquote", text_to_children(block.replace("> ", "")))


def unordered_list_block_to_html(block: str):
    children = []
    for item in block.split("- "):
        if len(item) == 0:
            continue
        item = item.strip("\n")
        children.append(ParentNode("li", text_to_children(item)))
    return ParentNode("ul", children)


def ordered_list_block_to_html(block: str):
    children = []
    for item in re.split(r"\d+. ", block):
        if len(item) == 0:
            continue
        item = item.strip("\n")
        children.append(ParentNode("li", text_to_children(item)))
    return ParentNode("ol", children)


BLOCK_TYPE_TO_HTML_NODE_GETTER_MAP = {
    BlockType.PARAGRAPH: paragraphs_block_to_html,
    BlockType.HEADING: heading_block_to_html,
    BlockType.CODE: code_block_to_html,
    BlockType.QUOTE: quote_block_to_html,
    BlockType.UNORDERED_LIST: unordered_list_block_to_html,
    BlockType.ORDERED_LIST: ordered_list_block_to_html,
}
