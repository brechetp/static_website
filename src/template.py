
from htmlnode import LeafNode, ParentNode, HTMLNode, ScriptNode
from collections import defaultdict
import pathlib
from params import Params
# from utils import orderring 

#URLORDER = ordering()

# useless? the order is the same as in the yaml file
#URLORDER.update(email=0, github=1)  # set the order of the urls in the infos on the left



class Template():

    def __init__(self, 
                 params: Params,
                 # config:dict, 
                 # nav:dict,
                 # ui_text:dict,
                 ):
                 #tag: str,
                 #children:list[HTMLNode], 
                 #props:dict | None = None):

        #super().__init__(tag, children, props)
        self.params = params
        #self.nav = nav  # dict with main links, nav['main']['title','url']
        #self.ui_text = ui_text[self.params.locale['locale']]  # only keep relevant locale
        self._masthead = self._sidebar = self._footer = None
        # self.basepath = self.config['url']


    @property
    def masthead(self):  # read only 
        if not self._masthead:
            self._masthead = self.generate_masthead()
        return self._masthead

    @property
    def sidebar(self):  # read only 
        if not self._sidebar:
            self._sidebar = self.generate_sidebar()
        return self._sidebar

    @property
    def footer(self):
        if not self._footer:
            self._footer = self.generate_footer()
        return self._footer

    @property
    def author(self):
        return self.params.author

 
    def abs_url(self, rel):

        #path = 'images/' if type_ == 'image' else ''
        return self.params.abs_url(rel)

    @property
    def url_keys(self):
        if not hasattr(self, '_url_keys') or self._url_keys is None:
            exclude = ['name', 'avatar', 'bio']
            # keys = self.author.keys()[5:] # remove the first 5 keys (name .... employer) as order is kept 
            keys =  [k for k in self.author if k not in exclude and self.author[k]] # only key not None values
            #keys = sorted(keys, key=lambda k: URLORDER[k])
            self._url_keys = keys
        return self._url_keys

    def get_url(self, key):
        """Formatting for outside urls """
        cheat = defaultdict(str)

        cheat.update({'email':'mailto:',
                    'github': 'https://github.com/'})
        return f"{cheat[key]}{self.author[key]}"
    
    def fa_class(self, key): 
        '''The font-awesome class for the given key (email, github, etc.)'''
        cheat = defaultdict(str)
        cheat.update({'location': 'fa fa-fw fa-map-marker',
                 'email': 'fas fa-fw fa-envelope',
                 'github': 'fab fa-fw fa-github'
                 })
        return cheat[key]



    def generate_masthead(self, class_=None):
        """Generate the masthead hierarchy from the nav and config parameters"""

        def generate_ul():
            # helper to generate the items of the menu list in the masthead
            # the values are links given by both the config (for the name, first item)and  inav attribute for the rest
            children = []  # list of li tags, children to ul
            home_link = LeafNode(tag='a', value=self.params.config['title'], props={'href':self.params.basepath})
            children.append(
                    ParentNode(tag='li', children=[home_link], props={'class':'masthead__menu-item masthead__menu-item--lg'}))

            for tu in self.params.nav['main']:
                title, url = tu['title'], tu['url'].lstrip('/') # remove leading '/'? assert self.basepath has a trailing '/'
                link = LeafNode(tag='a', value=title, props={'href':f'{self.abs_url(url)}'})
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

    def generate_sidebar(self):
        """Generate the sidebar from the config author infos"""

        def generate_avatar():
            img = LeafNode(tag='img', 
                           value=None, 
                           props = {'src': self.abs_url(self.author['avatar']),
                                    'class': 'author__avatar',
                                    'alt': self.author['name']
                                    }
                           )

            return ParentNode(tag='div', children=[img],
                              props={'class': 'author__avatar'}
                              )

        def generate_content():
            # author content with name and bio
            name = LeafNode(tag='h3', value=self.author['name'],
                            props={'class': 'author__name'}
                            )
            bio = LeafNode(tag='p', value=self.author['bio'],
                           props={'class': 'author__bio'}
                           )
            return ParentNode(tag='div', children=[name, bio],
                              props={'class': 'author__content'}
                              )

        def generate_urls():
            # helper to generate the author url section

            def generate_item(key):
                # helper for each item in the list 
                icon = LeafNode(tag='i', value='', 
                                props={'class': self.fa_class(key), 'aria-hidden':'true' })
                match key:
                    case 'location':
                        node = LeafNode(tag=None, value=' '+self.author[key]) 
                        children = [icon, node]
                    case _:
                        node = LeafNode(tag=None, value=' ' + self.params.ui_text.get(f'f{key}_label', key.title()))
                        url = self.get_url(key) 
                        children=[ParentNode(tag='a', children=[icon, node],
                                             props={'href':url})]

                return ParentNode(tag='li', children=children)

            items = []
            for key in self.url_keys:
                item = generate_item(key)
                items.append(item)

            ul = ParentNode(tag='ul', children=items, 
                            props={'class': 'author__urls social-icons'})

            button = LeafNode(tag='button', value=self.params.ui_text['follow_label'],
                              props={'class': 'btn btn--inverse'})
            wrapper = ParentNode(tag='div', children=[button, ul],
                                 props={'class': 'author__urls-wrapper'})
            return wrapper

        # inside generate_sidebar
        # truct of sidebar is 
        # avatar
        # content
        # urls
        avatar = generate_avatar()
        content = generate_content()
        urls = generate_urls()

        children = [avatar, content, urls]
        itemscope = ParentNode(tag='div', children=children, 
                               flags = ['itemscope'],
                               props= {'itemtype': 'http://schema.org/Person' })

        return  ParentNode(tag='div', children=[itemscope],
                                  props={'class': 'sidebar sticky'})


    def generate_footer(self):
        """Construct the footer of the template"""

        # consistes of page__footer-follow and page__footer-copyright
        def generate_follow():

            return None  # no social links

        def generate_copyright():

            return LeafNode(tag='div', value="&copy; 2026 Pierre Bréchet",
                            props={'class': 'page__footer-copyright'})

        return generate_copyright()








if __name__ == "__main__":



    params = Params("config.yml", "_data/navigation.yml","_data/ui-text.yml")

    template = Template(params)

    masthead = template.masthead

    mastheadhtml = masthead.to_html()

    sidebar = template.sidebar

    sidebarhtml = sidebar.to_html()

    print(sidebarhtml)


