import os
import sys

from copy_to_public import copy_to
from generate_page import generate_pages_recursive

DST = "docs"


def main():
    args = sys.argv
    basepath = "/"
    if len(args) > 1:
        basepath = args[1]

    if not os.path.exists(DST):
        os.mkdir(DST)

    copy_to(DST)
    generate_pages_recursive("content", "template.html", DST, basepath)


main()
