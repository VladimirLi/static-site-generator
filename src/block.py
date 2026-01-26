import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str):
    if re.search(r"^#{1,6} .*", block, re.MULTILINE):
        return BlockType.HEADING
    if re.search(r"^```(\w*)\n([\s\S]*?)```", block, re.MULTILINE):
        return BlockType.CODE
    if re.search(r"^(>.*(?:\n>.*)*)", block, re.MULTILINE):
        return BlockType.QUOTE
    if re.search(r"^(-.*(?:\n-.*)*)", block, re.MULTILINE):
        return BlockType.UNORDERED_LIST
    if re.search(r"^(\d\..*(?:\n\d\..*)*)", block, re.MULTILINE):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH
