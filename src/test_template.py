import unittest
from template import Template
from utils import read_yaml


class TestTemplateNode(unittest.TestCase):



    def test_masthead(self):

        config = read_yaml("config.yml")
        nav = read_yaml("_data/navigation.yml")
        basepath = 'https://brechetp.github.io/'
        template = Template(config, nav, basepath)
        masthead = template.masthead
        html = masthead.to_html()
        expect = """<div class="masthead"><div class="masthead__inner-wrap"><div class="masthead__menu"><nav id="site-nav" class="greedy-nav"><button><div class="navicon"></div></button><ul class="visible-links"><li class="masthead__menu-item masthead__menu-item--lg"><a href="https://brechetp.github.io/">Pierre B.</a></li><li class="masthead__menu-item"><a href="https://brechetp.github.io/publications/">Publications</a></li><li class="masthead__menu-item"><a href="https://brechetp.github.io/cv/">CV</a></li></ul></nav></div></div></div>"""
        self.assertEqual(html, expect)




if __name__ == "__main__":
    unittest.main()
