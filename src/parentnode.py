from htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props = None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("All parent nodes must have a tag.")
        if self.children is None:
            raise ValueError("All parent nodes must have children.")
        html_list = []
        html_list.append(f"<{self.tag}{self.props_to_html()}>")
        for child in self.children:
            html_list.append(child.to_html())
        html_list.append(f"</{self.tag}>")
        return "".join(html_list)
    