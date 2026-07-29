from textnode import TextNode, TextType
from utils import copy_r, generate_page_recursive
import sys


def main(args):

    basepath = args[1] if len(args) > 1 else '/'
    target = args[2] if len(args) > 2 else "public"
    copy_r("static", target)

    generate_page_recursive("content", "template.html", target, basepath=basepath)





if __name__ == "__main__":
    main(sys.argv)
