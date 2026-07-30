import pathlib
# import os
import shutil
import re
from parse_markdown import markdown_to_html_node
import yaml

from collections import defaultdict

class ordering(defaultdict):

    def __missing__(self, key):

        self[key] = new = len(self)
        return new


def assert_paths(f):

    def wrapper(*args, **kwargs):
        paths = [pathlib.Path(a) for a in args]
        result = f(*paths, **kwargs)
        return result
    return wrapper

@assert_paths
def copy_r(src_root: pathlib.Path, dst_root: pathlib.Path):
    """Recursively copy 'src' directory to 'dst'. Clean copy (first delete 'dst').
    Assumed to be run at the root of the project"""


    if dst_root.is_dir():
        shutil.rmtree(dst_root)

    dst_root.mkdir()

    for entry in src_root.iterdir():
        dst_path = dst_root / entry.relative_to(src_root)
        # copy if it's a file, recurse if it's a directory
        if entry.is_file():
            shutil.copy(entry, dst_path)
        elif entry.is_dir():

            copy_r(entry, dst_path)

def extract_title(markdown):
    """Strip the h1 title from the markdown file"""

    # assume it's the first non empty line

    md = markdown.strip()
    # md should now start with # title

    if not md.startswith("# "):
        raise ValueError("No title in", markdown)

    end = md.find('\n')
    end = len(md) if end == -1 else end
    title = md[2:end].strip()

    return title



@assert_paths
def generate_page(from_path, template_path, dest_path, basepath='/'):

    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with from_path.open('r') as _f:
        markdown = _f.read()

    with template_path.open('r') as _f:
        template = _f.read()

    html_nodes = markdown_to_html_node(markdown)
    html = html_nodes.to_html()

    title = extract_title(markdown)

    title_re = re.compile(r"{{ Title }}")

    page = title_re.sub(title, template)

    content_re = re.compile(r"{{ Content }}")

    page = content_re.sub(html, page)

    bn_re = re.compile(r'(href|src)="/')

    page = bn_re.sub(f'\\1="{basepath}', page)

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


@assert_paths
def read_yaml(fpath):

    with fpath.open('r') as _f:
        data = yaml.safe_load(_f)
    return data





if __name__ == "__main__":
    # copy_r("static", "public")
    dd = ordering()
    dd.update(github=1, email=0)
    print(dd['email'], dd['facebook'])
