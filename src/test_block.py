import unittest

from block import block_to_block_type, BlockType



class TestBlock(unittest.TestCase):

    def test_block_to_block_type_p(self):
        md = """Some normal paragraph
        With a line break
        This should be the ouptupt of previous split"""

        block_type = block_to_block_type(md)
        expect = BlockType.PARAGRAPH

        self.assertEqual(block_type, expect)

    def test_block_to_block_type_h(self):
        md = "### Some heading"

        block_type = block_to_block_type(md)
        expect = BlockType.HEADING

        self.assertEqual(block_type, expect)

    def test_block_to_block_type_c(self):
        md = """```
        some code block
        ```"""

        block_type = block_to_block_type(md)
        expect = BlockType.CODE

        self.assertEqual(block_type, expect)

    def test_block_to_block_type_q(self):
        md = """> this is a quote
        > with or without space
        >without here"""

        block_type = block_to_block_type(md)
        expect = BlockType.QUOTE

        self.assertEqual(block_type, expect)

    def test_block_to_block_type_u(self):
        md = """- a first item for the list 
        - a second one 
        which is multiline
        - a third one 
        """

        block_type = block_to_block_type(md)
        expect = BlockType.UNORDERED_LIST

        self.assertEqual(block_type, expect)

    def test_block_to_block_type_o(self):
        md = """1. a first item for the  numbered list 
        2. a second one 
        which is multiline
        3. a third one 
        1. but the numbers are irrelevant
        """

        block_type = block_to_block_type(md)
        expect = BlockType.ORDERED_LIST

        self.assertEqual(block_type, expect)

if __name__ == "__main__":
    unittest.main()
