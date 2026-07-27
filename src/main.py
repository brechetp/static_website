from textnode import TextNode, TextType
from utils import copy_r, generate_page_recursive


def main():

    copy_r("static", "public")

    generate_page_recursive("content", "template.html", "public")





if __name__ == "__main__":
    main()
