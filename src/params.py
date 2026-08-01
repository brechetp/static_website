import yaml
from utils import read_yaml

class Params:

    def __init__(self, config_fn: str , nav_fn: str, ui_text_fn: str):

        vals = []

        for fn in [config_fn, nav_fn, ui_text_fn]:

            val = read_yaml(fn)
            vals.append(val)

        #config, nav, ui_text = vals

        self.config, self.nav, self._ui_text = vals
        self.basepath = self.config['url']

    @property
    def basepath(self):
        return self._basepath

    @basepath.setter
    def basepath(self, value):
        # ensures the trailing character of value is exactly one '/'
        value = value.rstrip('/')
        self._basepath = f"{value}/"
    
    @property
    def locale(self):
        return self.config['locale']

    @property
    def ui_text(self):
        return self._ui_text[self.locale]

    @property
    def basename(self):
        return self.config['url']

    @property
    def author(self):
        return self.config['author']

    def abs_url(self, rel):

        return f"{self.basepath}{rel.lstrip('/')}"
