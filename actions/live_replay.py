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


def live_replay(configuration, service):
    """

    """
    device_id = configuration.addon.getSetting('device_id')
    pass_id = configuration.addon.getSetting('pass_id')
    device_key_id = configuration.addon.getSetting('device_key_id')
    pass_token = service.create_token(device_id, pass_id)
    video_id = configuration.params.get('content_id', '')
    value_pass_token = 'PASS Token="%s"' % urllib.parse.quote(pass_token)

    stream_url, jsonparser_stream_datas = service.get_stream_url_ex(value_pass_token, device_id, video_id)

    headers2 = {
        'Accept': quote('application/json, text/plain, */*'),
        'Authorization': value_pass_token,
        'Content-Type': 'text/plain',
        'User-Agent': quote('Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:93.0) Gecko/20100101 Firefox/93.0'),
        'XX-DEVICE': 'pc %s' % device_key_id,
        'XX-DOMAIN': 'cpfra',
        'XX-OPERATOR': 'pc',
        'XX-Profile-Id': '0',
        'XX-SERVICE': 'mycanal',
    }

    PROTOCOL = 'mpd'
    DRM = 'com.widevine.alpha'

    is_helper = inputstreamhelper.Helper(PROTOCOL, drm=DRM)

    # PROXY_PATH = 'http://127.0.0.1:%s/license=' % str(service.proxyport)
    PROXY_PATH = 'http://127.0.0.1:%s/license=' % str(service.proxyport)

    # ab = "https://secure-gen-hapi.canal-plus.com" + jsonparser_stream_datas['@licence'] + '?drmType=DRM_WIDEVINE'
    ab = "https://secure-gen-hapi.canal-plus.com"
    ab += jsonparser_stream_datas['@licence'] + '?drmConfig=mkpl::true|%s|b{SSM}|B' % urlencode(headers2)

    # configuration.addon.setSetting('hea', str(headers2))
    # configuration.addon.setSetting('licurl', str(ab))

    configuration.addon.setSetting('hea', str(headers2))
    configuration.addon.setSetting('licurl', str(ab))

    url = PROXY_PATH + ab
    # LICKEY = url + '|%s|b{SSM}|B' % urlencode(headers2)

    # certificate_data = service.get_certificate()

    if is_helper.check_inputstream():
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
        play_item.setProperty('inputstream.adaptive.license_key', url)
        if configuration.addon.getSetting('drmcert') == 'true':
            xbmc.log('drmcert', 1)
            # play_item.setProperty('inputstream.adaptive.server_certificate', certificate_data)

        xbmc.log('resolve url()', 1)
        xbmcplugin.setResolvedUrl(configuration.addon_handle, True, listitem=play_item)
        xbmc.log('after resolve url', 1)
