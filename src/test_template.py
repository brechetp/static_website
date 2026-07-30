import unittest
from template import Template
from utils import read_yaml


class TestTemplateNode(unittest.TestCase):



    def test_masthead(self):

        config = read_yaml("config.yml")
        nav = read_yaml("_data/navigation.yml")
        ui_text = read_yaml("_data/ui-text.yml")
        # basepath = 'https://brechetp.github.io/'
        template = Template(config, nav, ui_text)
        masthead = template.masthead
        html = masthead.to_html()
        expect = """<div class="masthead"><div class="masthead__inner-wrap"><div class="masthead__menu"><nav id="site-nav" class="greedy-nav"><button><div class="navicon"></div></button><ul class="visible-links"><li class="masthead__menu-item masthead__menu-item--lg"><a href="https://brechetp.github.io/">Pierre B.</a></li><li class="masthead__menu-item"><a href="https://brechetp.github.io/publications/">Publications</a></li><li class="masthead__menu-item"><a href="https://brechetp.github.io/cv/">CV</a></li></ul></nav></div></div></div>"""
        self.assertEqual(html, expect)


    def test_sidebar(self):

        config = read_yaml("config.yml")
        nav = read_yaml("_data/navigation.yml")
        ui_text = read_yaml("_data/ui-text.yml")
        # basepath = 'https://brechetp.github.io/'
        template = Template(config, nav, ui_text)
        sidebar = template.sidebar
        html = sidebar.to_html()
        expect = '<div class="sidebar sticky"><div itemscope itemtype="http://schema.org/Person"><div class="author__avatar"><img src="https://brechetp.github.io/images/profile.png" class="author__avatar" alt="Pierre Bréchet"/></div><div class="author__content"><h3 class="author__name">Pierre Bréchet</h3><p class="author__bio">Third year PhD student in machine learning.</p></div><div class="author__urls-wrapper"><button class="btn btn--inverse">Follow:</button><ul class="author__urls social-icons"><li><i class="fa fa-fw fa-map-marker" aria-hidden="true"></i>Leipzig</li><li><a href="mailto:pierre.brechet@proton.me"><i class="fas fa-fw fa-envelope" aria-hidden="true"></i>Email</a></li><li><a href="https://github.com/brechetp"><i class="fab fa-fw fa-github" aria-hidden="true"></i>Github</a></li></ul></div></div></div>' 


        self.assertEqual(html, expect)


if __name__ == "__main__":
    unittest.main()
