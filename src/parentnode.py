from htmlnode import HTMLNode, LeafNode, ParentNode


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


        






