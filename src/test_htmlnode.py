import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):

        node = HTMLNode("a", None, None, {'href': 'https://wikipedia.org', 'target': '_blank'})
        html = node.props_to_html()

        self.assertEqual('href="https://wikipedia.org" target="_blank"', html)





if __name__ == "__main__":
    unittest.main()
