import unittest

from utils import extract_title



class TestUtils(unittest.TestCase):

    def test_extract_title(self):

        md = """
        # this is the title
        """

        expect = "this is the title"

        out = extract_title(md)

        self.assertEqual(out, expect)





if __name__ == "__main__":
    unittest.main()
