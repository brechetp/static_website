
from htmlnode import LeafNode, ParentNode, HTMLNode



class Template():

    def __init__(self, 
                 config:dict, 
                 nav:dict,
                 basepath: str  = '/'): 
                 #tag: str,
                 #children:list[HTMLNode], 
                 #props:dict | None = None):

        #super().__init__(tag, children, props)
        self.config = config
        self.nav = nav  # dict with main links, nav['main']['title','url']
        self._masthead = self._main = self._footer = None
        self.basepath = basepath

    @property
    def masthead(self):  # read only 
        if not self._masthead:
            self._masthead = self.generate_masthead()
        return self._masthead


    def generate_masthead(self, class_=None):
        """Generate the masthead hierarchy from the nav and config parameters"""

        def generate_ul():
            # helper to generate the items of the menu list in the masthead
            # the values are links given by both the config (for the name, first item)and  inav attribute for the rest
            children = []  # list of li tags, children to ul
            home_link = LeafNode(tag='a', value=self.config['title'], props={'href':self.basepath})
            children.append(
                    ParentNode(tag='li', children=[home_link], props={'class':'masthead__menu-item masthead__menu-item--lg'}))

            for tu in self.nav['main']:
                title, url = tu['title'], tu['url'].lstrip('/') # remove leading '/'? assert self.basepath has a trailing '/'
                link = LeafNode(tag='a', value=title, props={'href':f'{self.basepath}{url}'})
                children.append(ParentNode(tag='li', children=[link], 
                                          props = {'class':'masthead__menu-item'}
                                           )
                                )
                                

            ul = ParentNode(tag='ul', children=children, props={'class':'visible-links'})

            return ul


        def generate_nav():


            button = ParentNode(tag='button', 
                                children = [LeafNode(tag='div', value='', props={'class':'navicon'})],
                                )

            ul = generate_ul()

            return ParentNode(tag='nav', children=[button, ul], 
                              props={'id':'site-nav', 'class':'greedy-nav'})

        def generate_div(level=''):

            children = []
            match level:

                case '':
                    children = [generate_div('inner-wrap')]
                
                case 'inner-wrap':
                    children = [generate_div('menu')]

                case 'menu': 
                    children = [generate_nav()]

            classstr= 'masthead' +  (f'__{level}' if level else '')
            return ParentNode(tag='div', children=children, props={'class': classstr})

       # inside generate_masthead 

        masthead = generate_div()
        return masthead


if __name__ == "__main__":

    from utils import read_yaml


    config = read_yaml("config.yml")
    nav = read_yaml("_data/navigation.yml")

    template = Template(config, nav)

    masthead = template.masthead

    html = masthead.to_html()

    print(html)
