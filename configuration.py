import xbmcaddon


class Configuration:
    """
    Configuration class
    """

    def __init__(self, base_url, addon_handle, params):
        """
        Configuration constructor
        """
        self.addon = xbmcaddon.Addon(id='plugin.video.mycanal')
        self.base_url = base_url
        self.addon_handle = addon_handle
        self.params = params
