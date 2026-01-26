def markdown_to_blocks(markdown: str):
    stripped_blocks = []
    for block in markdown.split("\n\n"):
        block = block.strip("\n").strip()
        if len(block):
            stripped_blocks.append(block)
    return stripped_blocks
