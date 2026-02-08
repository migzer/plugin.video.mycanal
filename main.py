import base64
import json
import os
import re
import sys

from actions.channels import channels
from actions.home import home
from actions.live_replay import live_replay
from actions.live_tv import live_tv
from actions.on_going import on_going
from actions.replays import replays
from actions.search import search
from actions.list_content import list_content
from initialisation import Initialisation
from models import Actions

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

import requests
import urllib3
import base64

requests.packages.urllib3.disable_warnings()
try:
    requests.packages.urllib3.util.ssl_.DEFAULT_CIPHERS += ':HIGH:!DH:!aNULL'
    requests.packages.urllib3.contrib.pyopenssl.util.ssl_.DEFAULT_CIPHERS += ':HIGH:!DH:!aNULL'
except AttributeError:
    # no pyopenssl support used / needed / available
    pass

import ssl

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

import inputstreamhelper
import requests
import xbmc
import xbmcaddon
import xbmcgui
import xbmcplugin

from configuration import Configuration
from service import MyCanalService

# URL de base du plugin
base_url = sys.argv[0]
addon_handle = int(sys.argv[1])
params = dict(parse_qsl(sys.argv[2][1:]))

configuration = Configuration(base_url, addon_handle, params)
service = MyCanalService()

Initialisation(configuration, service)

actions = {
    '': home,
    Actions.CHANNELS.value: channels,
    Actions.LIVE_TV.value: live_tv,
    Actions.SEARCH.value: search,
    Actions.LIST_CONTENT.value: list_content,
    Actions.LIVE_REPLAY.value: live_replay,
    Actions.ON_GOING.value: on_going,
}

if __name__ == '__main__':
    action = params.get('action', '')
    xbmc.log(f'base_url: {base_url}', 1)
    xbmc.log(f'addon_handle: {addon_handle}', 1)
    xbmc.log(f'params: {params}', 1)

    actions.get(action, lambda c, s: None)(configuration, service)
