import os

import xbmc
import xbmcgui
import xbmcplugin

from models import Actions
from tools import gen_hex_code, go_to


def channels(configuration, service):
    """
    List tv channels.
    """
    device_id = configuration.addon.getSetting('device_id')
    device_key_id = configuration.addon.getSetting('device_key_id')
    pass_token = configuration.addon.getSetting('pass_token')
    xbmc.log("pass_token: %s" % pass_token, 1)

    init_live_data = service.init_live_tv(pass_token, device_id, device_key_id)

    live_token = init_live_data.get('live_token', '')
    channels_group = init_live_data.get('channels_group', [])

    configuration.addon.setSetting("live_token", live_token)

    # Définir le mode d'affichage
    xbmcplugin.setContent(configuration.addon_handle, 'videos')

    for group in channels_group:
        for channel in group.get('Channels', []):
            name = channel.get('Name' '')
            image = channel.get('LogoUrl' '')
            epg_id = channel.get('EpgId', '')
            url = channel.get('WSXUrl' '')

            list_item = xbmcgui.ListItem(label=name)

            list_item.setProperty("IsPlayable", 'True')

            list_item.setInfo(
                type="video",
                infoLabels={
                    'title': name,
                    'image': image,
                    'plot': name
                }
            )
            fanart = os.path.join(configuration.addon.getAddonInfo('path'), 'fanart.jpg')

            list_item.setArt({'thumb': image, 'poster': image, 'banner': fanart, 'fanart': image})
            dest = go_to(
                configuration.base_url,
                action=Actions.LIVE_TV.value,
                url=url,
                name=name,
                image=image,
                epg_id=epg_id
            )
            xbmcplugin.addDirectoryItem(
                handle=configuration.addon_handle,
                url=dest,
                listitem=list_item,
                isFolder=False
            )

    # Fin de la liste
    xbmcplugin.endOfDirectory(configuration.addon_handle)
