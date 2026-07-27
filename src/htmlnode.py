class HTMLNode():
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




