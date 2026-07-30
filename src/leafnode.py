from htmlnode import HTMLNode, LeafNode, ParentNode
import pdb


class LeafNode(HTMLNode):

    def __init__(self, tag: str | None, value: str | None, props: dict[str, str] | None = None):

        super().__init__(tag=tag, value=value, props=props)


    def to_html(self):

        if self.value is None and self.tag != 'img':
            raise ValueError("A LeafNode (except img) must have a value")
        
        if self.tag is None:
            return self.value

        # propshtml = self.props_to_html()

        tagopen, tagclose = self.tags()

        html = f"{tagopen}{self.value}{tagclose}"
        return html

    def __repr__(self):
        rs = f"LeafNode(tag={self.tag}, value={self.value}, props={self.props})"
        return rs

