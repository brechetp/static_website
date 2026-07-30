class HTMLNode:

    tag: str | None
    value: str | None
    children: list[HTMLNode] | None
    props: dict[str, str] | None

    def __init__(self, tag:str | None = None,
                 value:str | None = None,
                 children: list[HTMLNode] | None = None,
                 props: dict[str, str] | None = None):

        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):

        raise NotImplementedError()

    def props_to_html(self):

        acc = []
        if self.props is not None:
            for k,v in self.props.items():
                acc.append(f'{k}="{v}"')
        return ' '.join(acc)

    def tags(self):
        if self.tag is None:
            raise ValueError("Error opening tag")
        propshtml = self.props_to_html()
        otag = f"<{self.tag}" + (" " if propshtml else '') + propshtml + ">"
        ctag = f"</{self.tag}>"
        return otag, ctag

            
    def __repr__(self):
        rs = f"HTMLNode(tag={self.tag}, value={self.value}, props={self.props}, children={self.children})"
        return rs


class LeafNode(HTMLNode):

    def __init__(self, tag: str | None, value: str | None, props: dict[str, str] | None = None):

        super().__init__(tag=tag, value=value, props=props)


    def to_html(self):

        if self.value is None:
            raise ValueError("A LeafNode must have a value")
        
        if self.tag is None:
            return self.value

        # propshtml = self.props_to_html()

        tagopen, tagclose = self.tags()

        html = f"{tagopen}{self.value}{tagclose}"
        return html

    def __repr__(self):
        rs = f"LeafNode(tag={self.tag}, value={self.value}, props={self.props})"
        return rs


class ParentNode(HTMLNode):
    def __init__(
        self,
        tag: str | None,
        children: list[HTMLNode],
        props: dict[str, str] | None = None,
    ):

        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):

        if self.tag is None:
            raise ValueError("ParentNode must have a tag attribute")

        if self.children is None:
            raise ValueError("ParentNode must have a children attribute")

        ot, ct = self.tags()

        strchildren = []
        for child in self.children:
            strchildren.append(child.to_html())

        return ''.join([ot] + strchildren + [ct])



class Template():

    def __init__(self, 
                 config:dict, 
                 nav:dict): 
                 #tag: str,
                 #children:list[HTMLNode], 
                 #props:dict | None = None):

        super().__init__(tag, children, props)
        self.config = config
        self.nav = nav  # dict with main links, nav['main']['title','url']
        self._masthead = self._main = self._footer = None
        self.basename = '/'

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
            home_link = LeafNode(tag='a', value=self.config['title'], props={'href':self.basename})
            children.append(
                    ParentNode(tag='li', children=home_link, props={'class':'masthead__menu-item masthead__menu-item--lg'}))

            for tu in self.nav['main']:
                title, url = tu
                link = LeafNode(tag='a', value=title, props={'href':f'{url}'})
                children.append(ParentNode(tag='li', children=link, 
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
                    children = generate_div('inner_wrap')
                
                case 'inner_wrap':
                    children = generate_div('menu')

                case 'menu': 
                    children = generate_nav()

            classstr= 'masthead' +  (f'__{level}' if level else '')
            return ParentNode(tag='div', children=children, props={'class': classstr})

       # inside generate_masthead 

        masthead = generate_div()
        return masthead
