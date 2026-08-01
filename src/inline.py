import re
from textnode import TextNode, TextType

FORMATS = [
        ('**', TextType.BOLD), 
        ('_', TextType.ITALIC),
        ('`', TextType.CODE),
        ]


def split_nodes_delimiter(
        old_nodes: list[TextNode], 
        delimiter: str, 
        text_type: TextType
        ) -> list[TextNode]:

    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        text = node.text
        # find all the delimited areas
        dpos = text.find(delimiter)
        while dpos >= 0:
            pretext = text[:dpos]
            if pretext:
                new_nodes.append(
                        TextNode(text=pretext, text_type=TextType.TEXT)
                        )
            text = text[dpos:]
            cdpos = text.find(delimiter, len(delimiter))
            between = text[len(delimiter):cdpos]
            if len(between) > 0:
                new_nodes.append(
                        TextNode(text=between, text_type=text_type)
                        )
            text = text[cdpos+len(delimiter):]
            dpos = text.find(delimiter)

        if len(text) > 0:
            new_nodes.append(
                    TextNode(text=text, text_type=TextType.TEXT)
                    )
    return new_nodes
                

def extract_markdown_images(text: str) -> list[tuple]:

    img_regexp = r"!\[([^\[\]]+)\]\(([^()]+)\)"  # ![alt](url)
    match = re.finditer(img_regexp, text)
    return match


def extract_markdown_links(text: str) -> list[tuple]:

    link_regexp = r"(?<!!)\[([^\[\]]+)\]\(([^()]+)\)"  # [alt](url)
    match = re.finditer(link_regexp, text)
    return match

def split_nodes_image(
        old_nodes: list[TextNode]
        ) -> list[TextNode]:

    new_nodes = []
    for node in old_nodes:
        matches = extract_markdown_images(node.text)
        #macheI = [(m, m.span()) for m in match]
        text = node.text
        p = 0
        for m in matches:
            b,e = m.span()
            pretext = text[p:b]
            alt = m.group(1)
            src = m.group(2)
            if pretext:
                new_nodes.append(
                        TextNode(text=pretext, text_type=TextType.TEXT)
                        )
            new_nodes.append(
                    TextNode(text=alt, text_type=TextType.IMAGE, url=src)
                    )
            p = e
        if p == 0:
            new_nodes.append(node)
        elif text[p:]:
            new_nodes.append(
                    TextNode(text=text[p:], text_type=TextType.TEXT)
                    )

    return new_nodes



def split_nodes_link(
        old_nodes: list[TextNode]
        ) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        matches = extract_markdown_links(node.text)
        text = node.text
        p = 0
        for m in matches:
            b,e = m.span()
            pretext = text[p:b]
            alt = m.group(1)
            src = m.group(2)
            if pretext:
                new_nodes.append(
                        TextNode(text=pretext, text_type=TextType.TEXT)
                        )
            new_nodes.append(
                    TextNode(text=alt, text_type=TextType.LINK, url=src)
                    )
            p = e
        if p == 0:
            new_nodes.append(node)
        elif text[p:]:
            new_nodes.append(
                    TextNode(text=text[p:], text_type=TextType.TEXT)
                    )

    return new_nodes
    

def text_to_textnodes(text) -> list[TextNode]:
    """Return a list of textnodes splitting an inline text (markdown) into corresponding textnodes tags"""
    # text can be multiline, strip it first 
    text = ' '.join([l.strip() for l in text.split('\n') if l.strip()])  # one line 
    nodes = [TextNode(text=text, text_type=TextType.TEXT)]
    for delim, ttype in FORMATS: 
        nodes = split_nodes_delimiter(nodes, delim, ttype)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_image(nodes)
    return nodes


def markdown_to_blocks(markdown: str) -> list[str]:
    """Split a markdown text into list of blocks"""

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", markdown) 
                  if len(p.strip()) > 0]

    return paragraphs


                


