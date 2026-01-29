from extractors import extract_title
from markdown_to_html_node import markdown_to_html_node


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path}, to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        md_content = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html_content = markdown_to_html_node(md_content).to_html()
    title = extract_title(md_content)

    page = template.replace("{{ Title }}", title).replace("{{ Content }}", html_content)

    with open(dest_path, "w") as f:
        f.write(page)
