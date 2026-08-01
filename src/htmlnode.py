import json 
from collections.abc import Iterable

class HTMLNode:

    tag: str | None
    _value: str | None
    children: Iterable['HTMLNode'] | None
    props: dict[str, str] | None
    flags: list[str] | None

    def __init__(self, tag:str | None = None,
                 value:str | None = None,
                 children: Iterable['HTMLNode'] | None = None,
                 flags: list[str] | None = None,
                 props: dict[str, str] | None = None):

        self.tag = tag
        self._value = value
        self.children = children
        self.flags = flags
        self.props = props

    @property
    def value(self):
        return self._value

    @property
    def single_tag(self):
        # for nodes that do not need a second </close > hence a value even for LeafNodes
        return self.tag in ('img', 'meta', 'link')

    def to_html(self):

        raise NotImplementedError()

    def flags_to_html(self):
        acc = []
        if self.flags is not None:
            for f in self.flags:
                acc.append(f'{f}')
        return ' '.join(acc)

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
        flagshtml = self.flags_to_html()
        otag = (
            f"<{self.tag}"
            + (" " if flagshtml else "")
            + flagshtml
            + (" " if propshtml else "")
            + propshtml
            + ("/" if self.single_tag else "")   # self closing tag for images
            + ">"
        )
        ctag = f"</{self.tag}>" if not self.single_tag  else ''  # no closing tag for image
        return otag, ctag

            
    def __repr__(self):
        rs = f"HTMLNode(tag={self.tag}, value={self.value}, flags={self.flags}, props={self.props}, children={self.children})"
        return rs


class LeafNode(HTMLNode):

    def __init__(self, tag: str | None, value: str | None, 
                 flags: list[str] | None = None, 
                 props: dict[str, str] | None = None):

        super().__init__(tag=tag, value=value, flags=flags, props=props)


    def to_html(self):

        if self.value is None and not self.single_tag:
            raise ValueError("A nonsingle LeafNode  must have a value")
        
        if self.tag is None:
            return self.value

        # propshtml = self.props_to_html()

        tagopen, tagclose = self.tags()

        valstr = self.value if self.value is not None else ''

        html = f"{tagopen}{valstr}{tagclose}"
        return html

    def __repr__(self):
        rs = f"LeafNode(tag={self.tag}, value={self.value}, props={self.props})"
        return rs

class ScriptNode(LeafNode):
    """A script node class"""

    def __init__(self, value, flags = None, props=None):
        super().__init__('script', value, flags, props)
        self._value = value

    @property
    def value(self):

        if self.props is not None and self.props.get('type', False) == "application/ld+json":
            return json.dumps(self._value, ensure_ascii=False)
        return self._value











class ParentNode(HTMLNode):
    def __init__(
        self,
        tag: str | None,
        children: list[HTMLNode],
        flags: list[str] | None = None,
        props: dict[str, str] | None = None,
    ):

        super().__init__(tag=tag, children=children, flags=flags, props=props)

    def to_html(self):

        if self.tag is None:
            ot, ct = '', ''
            #raise ValueError("ParentNode must have a tag attribute")
        else:
            ot, ct = self.tags()

        if self.children is None:
            raise ValueError("ParentNode must have a children attribute")


        strchildren = []
        for child in self.children:
            strchildren.append(child.to_html())

        return ''.join([ot] + strchildren + [ct])


if __name__ == "__main__":

    opts = {'@context': 'http://schema.org',
            '@type': 'Person',
            'name': 'Pierre Bréchet',
            'url': 'https://brechetp.github.io',
            'sameAs': None
            }
    node = ScriptNode(value = opts, props={'type':'application/ld+json'})

    html = node.to_html()
    print(html)
