import ckan.plugins as plugins
import ckan.plugins.toolkit as toolkit


class SecondPlugin(plugins.SingletonPlugin):
    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.ITemplateHelpers)
    

    # IConfigurer

    def update_config(self, config_):
        toolkit.add_template_directory(config_, "templates")
        toolkit.add_public_directory(config_, "public")
        toolkit.add_resource("assets", "second")

    
    # ITemplateHelpers

    def get_helpers(self):
        return { "helper": self.helper }


    def helper(self):
        return "second helper"