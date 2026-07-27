from textnode import TextNode, TextType
from utils import copy_r, generate_page_recursive
import sys


def main(args):

    basepath = args[1] if len(args) > 1 else '/'
    copy_r("static", "docs")

    generate_page_recursive("content", "template.html", "docs", basepath=basepath)





if __name__ == "__main__":
    main(sys.argv)
