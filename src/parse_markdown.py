from inline import markdown_to_blocks, text_to_textnodes
from block import block_to_block_type, BlockType, HType
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType
import re
import pdb




def p_block_to_node(block: str) -> HTMLNode:
    """Parse a paragraph block into a HTML hierarchy"""

    #pdb.set_trace()
    text_nodes: list[TextNode] = text_to_textnodes(block)  # list[TextNode]
    children: list[LeafNode] = [tn.to_html_node() for tn in text_nodes]  
    # children = text_to_children(block)
    return ParentNode(tag='p', children=children)

def h_block_to_node(block: str, level=1) -> HTMLNode:
    """Parse a heading block into a HTML hierarchy"""

    # we first must get rid of the delimiters # 
    # block is (for now) one line '## heading' or heading\n===
    text = block.lstrip('# ').rstrip('= ')
    text_nodes: list[TextNode] = text_to_textnodes(text)  # list[TextNode]
    children: list[LeafNode] = [tn.to_html_node() for tn in text_nodes]  
    return ParentNode(tag=f'h{level}', children=children)

def c_block_to_node(block: str) -> HTMLNode:
    """Parse a code block into a HTML hierarchy"""

    # code block is multiline , first get rid of ```
    text = block.strip('`\n')
    text = '\n'.join([t.strip() for t in text.split('\n')])
    #pdb.set_trace()
    tn = TextNode(text = text, text_type=TextType.CODE)
    children = [tn.to_html_node()]
    return ParentNode(tag='pre', children=children)

def q_block_to_node(block: str) -> HTMLNode:
    """Parse a quote block into a HTML hierarchy"""

    # quote can be multiline
    q_re = re.compile(r"^> *", re.MULTILINE)  # regexp to be removed
    filt = q_re.sub('', block)  # remove the regexp from the text
    text_nodes = text_to_textnodes(filt)  # could still have formatting
    children = [tn.to_html_node() for tn in text_nodes]
    return ParentNode(tag='blockquote', children=children)

def ul_block_to_node(block: str) -> ParentNode:
    """Parse a unordered list block into a HTML hierarchy"""

    u_re = re.compile(r"^ *(-|\*{1}) *", re.MULTILINE)

    items = [i.replace('\n', ' ').strip() for i in u_re.split(block) if i and i not in ('*', '-')]

    # there could be some formatting inside the items
    items_html = []
    for i in items:
        text_nodes = text_to_textnodes(i)  
        children = [tn.to_html_node() for tn in text_nodes] # if only text, returns the raw value for the html
        items_html.append(ParentNode(tag='li', children=children))
    return ParentNode(tag='ul', children=items_html)


def ol_block_to_node(block: str) -> ParentNode:
    """Parse a ordered list block into a HTML hierarchy"""

    o_re = re.compile(r"^ *\d+. *", re.MULTILINE)

    items = [i.replace('\n', ' ').strip() for i in o_re.split(block) if i]

    # there could be some formatting inside the items
    items_html = []
    for i in items:
        text_nodes = text_to_textnodes(i)  
        children = [tn.to_html_node() for tn in text_nodes] # if only text, returns the raw value for the html
        items_html.append(ParentNode(tag='li', children=children))
    return ParentNode(tag='ol', children=items_html)
        


    




def block_to_node(block):

    block_type = block_to_block_type(block)  # BlockType.PARAGRAPH,HEADING,CODE,QUOTE, UL, OL
    node = None

    match block_type:

        case BlockType.PARAGRAPH:
            node = p_block_to_node(block)

        case BlockType.HEADING:
            node = h_block_to_node(block, block_type.value.value)

        case BlockType.CODE:
            node = c_block_to_node(block)

        case BlockType.QUOTE:
            node = q_block_to_node(block)

        case BlockType.UNORDERED_LIST:
            node = ul_block_to_node(block)
        
        case BlockType.ORDERED_LIST:
            node = ol_block_to_node(block)

    
    if node is None:
        raise ValueError(f"No block type was detected for {block}")
    return node 

def markdown_to_html_node(markdown: str) -> HTMLNode:
    """Perform splitting and parsing of markdown input into HTML hierarchy"""

    blocks = markdown_to_blocks(markdown) # list of blocks 
    children = []

    for block in blocks:
        
        node = block_to_node(block)
        children.append(node)

    main_node = ParentNode(tag='div', children=children)
    return main_node

if __name__ == "__main__":

    md1 = """### some title"""
    md2 = """some other title
    ==  """

    node1 = block_to_node(md1.strip())
    node2 = block_to_node(md2.strip())

    print(node1.to_html(), node2.to_html())


