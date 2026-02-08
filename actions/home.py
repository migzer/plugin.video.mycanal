import xbmc
import xbmcgui
import xbmcplugin

from models import Actions
from tools import go_to


def home(configuration, service):
    """
    Home
    """
    menu_labels = [
        Actions.CHANNELS.value,
        Actions.ON_GOING.value,
        Actions.SEARCH.value
    ]

    # Définir le mode d'affichage
    xbmcplugin.setContent(configuration.addon_handle, 'files')

    for menu_label in menu_labels:
        list_item = xbmcgui.ListItem(label=menu_label.capitalize())
        dest = go_to(
            configuration.base_url,
            action=menu_label
        )
        xbmc.log(f"dest: {dest}", 1)
        xbmcplugin.addDirectoryItem(
            handle=configuration.addon_handle,
            url=dest,
            listitem=list_item,
            isFolder=True
        )

    # Fin de la liste
    xbmcplugin.endOfDirectory(configuration.addon_handle)
