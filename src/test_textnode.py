import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_noneq(self):
        node_a = TextNode("this is a first node", TextType.TEXT)
        node_b = TextNode("A second node", TextType.TEXT)

        self.assertNotEqual(node_a, node_b)

    def missing_url(self):
        node_a = TextNode("this is a url node", TextType.LINK, url=None)
        node_b = TextNode(
            "this is a url node", TextType.LINK, url="http://wikipedia.org"
        )

        self.assertNotEqual(node_a, node_b)
	

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = node.to_html_node()
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_img(self):
        node = TextNode("This is an image", TextType.IMAGE, url="someimg.png")
        html_node = node.to_html_node()
        self.assertEqual(html_node.tag, 'img')
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {'src': 'someimg.png', 'alt':"This is an image"}) 

if __name__ == "__main__":
    unittest.main()
