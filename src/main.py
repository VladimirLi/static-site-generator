from copy_to_public import copy_to_public
from generate_page import generate_pages_recursive


def main():
    copy_to_public()
    generate_pages_recursive("content", "template.html", "public")


main()
