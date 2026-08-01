import unittest

from parse_markdown import markdown_to_html_node



class TestParseMarkdown(unittest.TestCase):

    def test_markdown_to_html_node(self):
        md = """# Title

        text
        **bold**
        _italic_

        Some normal paragraph
        With a line break
        This should be the ouptupt of previous split

        >quote

        ```
        code
        ```

        - 1
        - 2
        - 3

        1. item
        2. other

        """

        node = markdown_to_html_node(md)
        html = node.to_html()
        expect = """<div><h1>Title</h1><p>text <b>bold</b> <i>italic</i></p><p>Some normal paragraph With a line break This should be the ouptupt of previous split</p><blockquote>quote</blockquote><pre><code>code\n</code></pre><ul><li>1</li><li>2</li><li>3</li></ul><ol><li>item</li><li>other</li></ol></div>"""



        self.assertEqual(html, expect)

    def test_paragraphs(self):
        md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_ul(self):
        md = """
    ```
    - some list
    - with a dash
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<ul><li> some list</li><li> with a dash</li></ul>"
        )

if __name__ == "__main__":
    unittest.main()
