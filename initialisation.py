import xbmc

from singleton import Singleton
from tools import gen_hex_code


class Initialisation(metaclass=Singleton):
    def __init__(self, configuration, service):
        super().__init__()

        # Récupération des paramètres
        device_id = gen_hex_code(12)
        device_key_id = gen_hex_code(12)
        pass_id = configuration.addon.getSetting('pass_id')

        if pass_id == '' or pass_id is None:
            configuration.addon.openSettings()
            return

        configuration.addon.setSetting('device_id', device_id)
        configuration.addon.setSetting('device_key_id', device_key_id)

        pass_token = service.create_token(device_id, pass_id)
        configuration.addon.setSetting('pass_token', pass_token)

        xbmc.log("device_id: %s" % device_id, 1)
        xbmc.log("device_key_id: %s" % device_key_id, 1)
        xbmc.log("pass_id: %s" % pass_id, 1)
        xbmc.log("pass_token: %s" % pass_token, 1)
