from enum import Enum
import re
from inline import markdown_to_blocks

class HType(Enum):
    H1 = 1
    H2 = 2
    H3 = 3
    H4 = 4
    H5 = 5
    H6 = 6

class BlockType(Enum):

    PARAGRAPH = 0
    HEADING = HType
    CODE = 2
    QUOTE = 3
    UNORDERED_LIST = 4
    ORDERED_LIST = 5

    def __call__(self, value):
        """Set the subtype for heading"""

        if self == BlockType.HEADING:
            self._value_ = HType(value)
        return self

        


def block_to_block_type(block: str) -> BlockType:
    lines = [l.strip() for l in block.split('\n') if l.strip()]
    # have to check if first line matches a regexp
    h_a_re = re.compile(r"^(#+) ([^#]+)$")  # for the ## syntax
    h_b_re = re.compile(r"^(.+)$\n^(=+)$", re.MULTILINE)  # for the == syntax
    # c_re = re.compile(r"^(```)$")
    q_re = re.compile(r"^(>)")
    u_re = re.compile(r"^(-|\*{1}) (.+)$")
    o_re = re.compile(r"^(\d+)\. (.+)$")

    if h_a_re.match(lines[0]):
        if len(lines) == 1:  # do we allow multiline headings?
            h = len(lines[0].split(' ')[0])  # 
            return BlockType.HEADING(h)
        # delim = h_re.group(1)
    elif len(lines) == 2 and h_b_re.match('\n'.join(lines)):
        h = len(lines[1])  # the number of '='
        return BlockType.HEADING(h)
    elif lines[0] == '```':  # possible code block
        if len(lines) > 2 and lines[-1] == '```':
            return BlockType.CODE
    elif q_re.match(lines[0]):
        if all(q_re.match(l) for l in lines):
            return BlockType.QUOTE
    elif u_re.match(lines[0]):
        # allow for multiline list items (i.e. not every line starts with '-'
        #if all(u_re.matchl) or p_re.match(l) for l in lines):
        return BlockType.UNORDERED_LIST
    elif o_re.match(lines[0]):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH



if __name__ == "__main__":


    md1 = """This is a title
    ====="""

    md2 = "#### This is a title too"

    b1 = markdown_to_blocks(md1) 
    b2 = markdown_to_blocks(md2)

    t1 = [block_to_block_type(b) for b in b1]
    t2 = [block_to_block_type(b) for b in b2]

    print(t1, t2)



