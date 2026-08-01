from utils import assert_paths
from htmlnode import LeafNode, ParentNode, ScriptNode
from parse_markdown import markdown_to_html_node
import pathlib
from template import Template
import yaml
import re
import frontmatter
from params import Params


class Page:

    def __init__(self, template, mdfile):
        self.template = template
        self.mdfile = pathlib.Path(mdfile)
        self._seo = self._main = self._body = None

    def meta(self, key):
        """Return the correct content for the meta key"""

        props = {'property': f'og:{key}'}
        match key:
            case 'title':
                props['content'] = self.title
            case 'site_name':
                props['content'] = self.params.config['title']
            case 'url':
                props['content'] = self.url
            case 'locale':
                props['content'] = self.params.config[key]

        return LeafNode(tag='meta', value=None, props=props)



    @property
    def title(self):
        return self.mdfile.stem.title()

    @property
    def rel_path(self):
        return self.mdfile.relative_to('.').stem  # assume calling from root of project

    @property
    def params(self):
        return self.template.params

    @property
    def url(self):
        basepath = self.params.basepath
        return f"{basepath}{self.rel_path}"  # add a trainling '/'?

    @property
    def seo(self):
        if not self._seo:
            self._seo = self.generate_seo()
        return self._seo

    @property
    def main(self):
        if not self._main:
            self._main = self.generate_main()
        return self._main

    @property
    def body(self):
        if not self._body:
            self._body = self.generate_body()
        return self._body




    def generate_seo(self):

        # items = [LeafNode(tag='meta', value=None, props={'charset': 'utf-8'})]

        seo = []
        title = LeafNode(tag='title', value=self.params.config['title_separator'].join(
            [self.title, self.params.config['title']]))
        seo.append(title)
        for key in ['locale', 'site_name', 'title', 'url']:

            seo.append(self.meta(key))
        link = LeafNode(tag='link', value=None,
                        props={'rel': "canonical", 
                               'href': self.url}
                        )
        seo.insert(-1, link)  # penultimate

        #script
        sval = {'@context': 'http://schema.org',
                '@type': 'Person',
                'name': self.template.author['name'], 
                'url': self.params.basepath,
                'sameAs': None
                }
        script = ScriptNode(value = sval, props={'type':'application/ld+json'})

        seo.append(script)
        return ParentNode(tag=None, children=seo)

    def generate_content(self):
        """Generate the article section based on the mdfile"""
        with open(self.mdfile, 'r') as _f:
            post = frontmatter.load(_f)



        node = markdown_to_html_node(post.content)
        return ParentNode(tag='div', children=[node],
                          props={'class': 'archive'})

    def generate_main(self):
        sidebar = self.template.sidebar
        content = self.generate_content()
        return ParentNode(tag='div',  children=[sidebar, content], 
                          props={'id': 'main',
                                 'role': 'main'})

    def generate_body(self):

        masthead = self.template.masthead
        main = self.main
        footer = self.template.footer
        return ParentNode(tag=None, children=[masthead, main, footer])

    def to_html(self):
        return self.body.to_html()


@assert_paths
def generate_page(from_path, template_path, dest_path, basepath='/', config='config.yml', nav='_data/navigation.yml', ui_text='_data/ui-text.yml'):

    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with from_path.open('r') as _f:
        mdfile = _f.read()

    with template_path.open('r') as _f:
        templatefile = _f.read()

    params = Params(config, nav, ui_text)
    template = Template(params)

    page = Page(template, from_path)


    #html_nodes = markdown_to_html_node(markdown)
    html = page.to_html() # html_nodes.to_html()


    seo_re = re.compile(r"{{ SEO }}")

    pagehtml = seo_re.sub(page.seo.to_html(), templatefile)

    body_re = re.compile(r"{{ BODY }}")

    pagehtml = body_re.sub(page.body.to_html(), pagehtml)

    bn_re = re.compile(r'(href|src)="/')

    page = bn_re.sub(f'\\1="{basepath}', pagehtml)

    dest_path.parent.mkdir(parents=True, exist_ok=True)

    with dest_path.open('w') as _f:
        _f.write(page)

@assert_paths
def generate_page_recursive(dir_path_content, template_path, dest_dir_path, basepath='/'):

    suffix = template_path.suffix

    for entry in dir_path_content.iterdir():

        dest_path = dest_dir_path / entry.relative_to(dir_path_content)

        if entry.is_file() and entry.suffix == ".md":

            generate_page(entry, template_path, dest_path.with_suffix(suffix), basepath=basepath)

        elif entry.is_dir():
            generate_page_recursive(entry, template_path, dest_path, basepath=basepath)

        else:
            raise ValueError(f"Neither md file nor directory: {entry}")

if __name__ == "__main__":

    from_path = "pages/cv.md"
    template_path = "template.html"
    dest_path = "public/cv.html"

    generate_page(from_path, template_path, dest_path, basepath='/', config='config.yml', nav='_data/navigation.yml', ui_text='_data/ui-text.yml')


