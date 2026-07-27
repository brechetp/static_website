from enum import Enum
import re


class BlockType(Enum):

    PARAGRAPH = 0
    HEADING = 1
    CODE = 2
    QUOTE = 3
    UNORDERED_LIST = 4
    ORDERED_LIST = 5


def block_to_block_type(block: str) -> BlockType:
    lines = [l.strip() for l in block.split('\n')]
    # have to check if first line matches a regexp
    h_re = re.compile(r"^(#+) ([^#]+)$")
    # c_re = re.compile(r"^(```)$")
    q_re = re.compile(r"^(>)(.+)$")
    u_re = re.compile(r"^(-) (.+)$")
    o_re = re.compile(r"^(\d+)\. (.+)$")

    if h_re.match(lines[0]):
        if len(lines) == 1:  # do we allow multiline headings?
            return BlockType.HEADING
        # delim = h_re.group(1)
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
    else:
        return BlockType.PARAGRAPH





