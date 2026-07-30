import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):

        node = HTMLNode("a", None, None, None, {'href': 'https://wikipedia.org', 'target': '_blank'})
        html = node.props_to_html()

        self.assertEqual('href="https://wikipedia.org" target="_blank"', html)

    def test_flags_to_html(self):

        node = HTMLNode("a", None, None, ['link'], None)
        html = node.flags_to_html()

        self.assertEqual('link', html)


    def test_to_html(self):

        node = LeafNode("a", 'Link', ['flag'], {'href': 'https://wikipedia.org', 'target': '_blank'})
        html = node.to_html()

        self.assertEqual('<a flag href="https://wikipedia.org" target="_blank">Link</a>', html)



if __name__ == "__main__":
    unittest.main()
