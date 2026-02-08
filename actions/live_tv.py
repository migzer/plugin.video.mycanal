import sys

try:
    import http.cookiejar
    import urllib.request, urllib.parse, urllib.error
    from urllib.parse import urlencode, quote_plus, quote, unquote, parse_qsl, urlparse

except ImportError:
    import cookielib
    import urllib
    import urlparse
    from urllib import urlencode, quote_plus, quote, unquote
    from urlparse import parse_qsl

import xbmc
import xbmcgui
import xbmcplugin
import inputstreamhelper


def live_tv(configuration, service):
    """

    """
    device_id = configuration.addon.getSetting('device_id')
    device_key_id = configuration.addon.getSetting('device_key_id')
    pass_id = configuration.addon.getSetting('pass_id')
    live_token = configuration.addon.getSetting('live_token')
    url = configuration.params.get('url', '')
    epg_id = configuration.params.get('epg_id', '')

    str_url = service.get_dvr_src(url)
    stream_url = service.get_stream_url(str_url)

    in_data = quote(
        '{"ServiceRequest":{"InData":{"EpgId":' + epg_id + ',"Mode":"MKPL","LiveToken":"' + live_token + '","UserKeyId":"' + device_id + '","DeviceKeyId":"' + device_key_id + '","ChallengeInfo":"b{SSM}"}}}'
    )

    headers3 = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7',
        'content-type': 'application/json',
        'origin': 'https://www.canalplus.com',
        'priority': 'u=1, i',
        'referer': 'https://www.canalplus.com/',
        'sec-ch-ua': '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'cross-site',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36',
    }

    PROTOCOL = 'mpd'
    DRM = 'com.widevine.alpha'

    PROXY_PATH = 'http://127.0.0.1:%s/licensetv=' % str(service.proxyport)

    offer_zone = 0
    drm_id = 0

    abtv = "https://ltv.slc-app-aka.prod.bo.canal.canalplustech.pro/api/V4/zones/cpfra/devices/31/apps/1/jobs/GetLicence"
    configuration.addon.setSetting('heatv', str(headers3))
    configuration.addon.setSetting('lictvurl', str(abtv))

    LICKEY = PROXY_PATH + abtv + "|" + urlencode(headers3) + "|" + in_data + "|B"

    certificate_data = service.get_certificate()

    is_helper = inputstreamhelper.Helper(PROTOCOL, drm=DRM)
    if is_helper.check_inputstream():
        xbmc.log('is_helper.check_inputstream()', 1)
        play_item = xbmcgui.ListItem(path=stream_url)
        play_item.setMimeType('application/dash+xml')
        play_item.setContentLookup(False)

        if sys.version_info >= (3, 0, 0):
            play_item.setProperty('inputstream', is_helper.inputstream_addon)
        else:
            play_item.setProperty('inputstreamaddon', is_helper.inputstream_addon)

        play_item.setProperty("IsPlayable", "true")

        play_item.setProperty('inputstream.adaptive.manifest_type', PROTOCOL)
        play_item.setProperty('inputstream.adaptive.license_type', DRM)
        play_item.setProperty('inputstream.adaptive.license_key', LICKEY)
        if configuration.addon.getSetting('drmcert') == 'true':
            xbmc.log('drmcert', 1)
            play_item.setProperty('inputstream.adaptive.server_certificate', certificate_data)

        xbmcplugin.setResolvedUrl(configuration.addon_handle, True, listitem=play_item)
