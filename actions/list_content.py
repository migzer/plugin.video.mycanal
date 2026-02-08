import xbmc
import xbmcgui
import xbmcplugin

from models import Actions
from tools import go_to


def list_content(configuration, service):
    """

    """
    cms_token = configuration.addon.getSetting('cms_token')
    page_url = configuration.params.get('page_url', None)
    page = service.get_page(page_url, cms_token)

    # Définir le mode d'affichage
    mode = 'videos' if len(page) > 0 and page[0].get('type', '') == 'VoD' else 'files'
    xbmcplugin.setContent(configuration.addon_handle, mode)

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
            action=Actions.LIST_CONTENT.value if content.get('type') != 'VoD' else Actions.LIVE_REPLAY.value,
            page_url=content.get('url', ''),
            content_id=content.get('content_id', '')
        )
        # xbmc.log(f"dest: {dest}", 1)
        xbmcplugin.addDirectoryItem(
            handle=configuration.addon_handle,
            url=dest,
            listitem=list_item,
            isFolder=content.get('type') != 'VoD'
        )

    # Fin de la liste
    xbmcplugin.endOfDirectory(configuration.addon_handle)
