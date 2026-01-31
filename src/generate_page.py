import os

from extractors import extract_title
from markdown_to_html_node import markdown_to_html_node


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path}, to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        md_content = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html_content = markdown_to_html_node(md_content).to_html()
    title = extract_title(md_content)

    page = (
        template.replace("{{ Title }}", title)
        .replace("{{ Content }}", html_content)
        .replace('href="/', f'href="{basepath}')
        .replace('src="/', f'src="{basepath}')
    )

    with open(dest_path, "w") as f:
        f.write(page)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    if os.path.isfile(dir_path_content):
        return

    for item in os.listdir(dir_path_content):
        src = os.path.join(dir_path_content, item)
        dst = os.path.join(dest_dir_path, item)
        if src.endswith(".md"):
            dst = dst.replace(".md", ".html")
        if os.path.isfile(src):
            generate_page(src, template_path, dst, basepath)
        else:
            os.mkdir(dst)
            generate_pages_recursive(src, template_path, dst, basepath)
