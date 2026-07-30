__doc__="""read the config infos from config.yml and initialize the page template"""

from htmlnode import ParentNode, LeafNode
import yaml
from utils import assert_paths

@assert_paths
def read_config(config_fpath):

    with config_fpath.open('r') as _f:
        config = yaml.safe_load(_f)
    return config


# generate_page_template


def generate_page_template(config:dict, template_fpath:str, page_fpath:str):
    """Generate and write the page template from init template and the config options"""
    pass

def generate_head(config:dict, template_fpath:str) -> str:
    """Generate head html code from the config"""
    pass

def generate_body(config: dict, template_fpath:str) -> str:
    """Generate body html code from the config and write it to the template path"""
    pass

def generate_main(config, tpath:str):
    """Generate the html code for """
    pass

def generate_sidebar(config):

    pass

def generate_footer(config):

    pass


if __name__ == "__main__":

    config = read_config("config.yml")
    print(config.keys())
