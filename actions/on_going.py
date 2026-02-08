import xbmcgui
import xbmcplugin

from models import Actions
from tools import go_to


def on_going(configuration, service):
    """

    """
    actions = {
        'VoD': Actions.LIVE_REPLAY.value,
        'folder': Actions.LIST_CONTENT.value
    }

    pass_token = configuration.addon.getSetting('pass_token')
    cms_token = service.get_cms_token()
    configuration.addon.setSetting("cms_token", cms_token)

    page = service.get_on_going(cms_token, pass_token)

    # Définir le mode d'affichage
    xbmcplugin.setContent(configuration.addon_handle, 'files')

    for content in page:
        list_item = xbmcgui.ListItem(label=content.get('title', ''))
        list_item.setProperty("IsPlayable", str(content.get('type') != 'VoD'))
        list_item.setArt({
            'thumb': content.get('image', 'image'),
            'poster': content.get('image', 'image'),
            'banner': content.get('image', 'image'),
            'fanart': content.get('image', 'image')
        })

        dest = go_to(
            configuration.base_url,
            action=actions.get(content.get('type', '')),
            page_url=content.get('url', ''),
            content_id=content.get('content_id', '')
        )
        # xbmc.log(f"dest: {dest}", 1)
        xbmcplugin.addDirectoryItem(
            handle=configuration.addon_handle,
            url=dest,
            listitem=list_item,
            isFolder=content.get('type', '') != 'VoD'
        )

    # Fin de la liste
    xbmcplugin.endOfDirectory(configuration.addon_handle)
