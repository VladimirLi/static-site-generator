import re

from markdown_to_blocks import markdown_to_blocks


def extract_markdown_images(text: str):
    return re.findall(r"\!\[(.*?)\]\((.*?)\)", text)


def extract_markdown_links(text: str):
    return re.findall(r"(?<!\!)\[(.*?)\]\((.*?)\)", text)


def extract_title(md: str):
    for block in markdown_to_blocks(md):
        if re.search(r"^#{1} .*", block, re.MULTILINE):
            return block.strip().lstrip("# ")
    raise Exception("No title found")
