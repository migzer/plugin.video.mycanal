import xbmc
import xbmcgui
import xbmcplugin

from models import Actions
from tools import go_to


def replays(configuration, service):
    """

    """
    cms_token = service.get_cms_token()
    configuration.addon.setSetting("cms_token", cms_token)

    # Définir le mode d'affichage
    xbmcplugin.setContent(configuration.addon_handle, 'files')

    for content in page:
        list_item = xbmcgui.ListItem(label=content.get('title', ''))
        dest = go_to(
            configuration.base_url,
            action=Actions.LIVE_REPLAY.value,
            page_url=content.get('url', '')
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

