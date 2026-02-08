try:  # Python 3
    from http.server import BaseHTTPRequestHandler
except ImportError:  # Python 2
    from BaseHTTPServer import BaseHTTPRequestHandler

try:  # Python 3
    from socketserver import TCPServer
except ImportError:  # Python 2
    from SocketServer import TCPServer

try:  # Python 3
    from urllib.parse import parse_qs, urlparse, urlencode, quote, unquote
except ImportError:  # Python 2
    from urlparse import urlparse, parse_qs
    from urllib import urlencode, quote, unquote

import re

import xbmc
import xbmcaddon
import socket
from contextlib import closing

addon = xbmcaddon.Addon(id='plugin.video.mycanal')
import requests
import urllib3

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

import sys

PY3 = sys.version_info >= (3, 0, 0)


class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        """Handle http get requests, used for manifest"""
        path = self.path
        xbmc.log("do_GET", 1)
        # Path with parameters received from request e.g. "/manifest?id=234324"
        print('HTTP GET Request received to {}'.format(path))
        if '/manifest' not in path:
            self.send_response(404)
            self.end_headers()
            return
        try:
            # Call your method to do the magic to generate DASH manifest data
            manifest_data = b'my manifest data'
            self.send_response(200)
            self.send_header('Content-type', 'application/xml')
            self.end_headers()
            self.wfile.write(manifest_data)
        except Exception:
            self.send_response(500)
            self.end_headers()

    def do_POST(self):
        xbmc.log("do_POST", 1)
        """Handle http post requests, used for license"""
        path = self.path  # Path with parameters received from request e.g. "/license?id=234324"
        print('HTTP POST Request received to {}'.format(path))
        if '/license' not in path:
            self.send_response(404)
            self.end_headers()
            return

        length = int(self.headers.get('content-length', 0))
        isa_data = self.rfile.read(length).decode('utf-8').split('!')
        xbmc.log("isa_data = %s" % str(isa_data), 1)

        challenge = isa_data[0]
        if 'cense=' in path:
            path2 = path.split('cense=')[-1]

            licurl = (addon.getSetting('licurl'))
            xbmc.log("licurl = %s" % str(licurl), 1)
            hea = addon.getSetting('hea')
            xbmc.log("hea = %s" % str(hea), 1)
            ab = eval(hea)
            result = requests.post(url=licurl, headers=ab, data=challenge, verify=False).content
            xbmc.log("result = %s" % str(result), 1)
            if PY3:
                result = result.decode(encoding='utf-8', errors='strict')
            licens = re.findall('ontentid=".+?">(.+?)<', result)[0]
            if PY3:
                licens = licens.encode(encoding='utf-8', errors='strict')

            xbmc.log("license = %s" % str(licens), 1)
        elif 'censetv=' in path:
            path2 = path.split('censetv=')[-1]

            licurl = (addon.getSetting('lictvurl'))
            xbmc.log("licurl = %s" % str(licurl), 1)
            heatv = addon.getSetting('heatv')
            xbmc.log("heatv = %s" % str(heatv), 1)
            ab = eval(heatv)
            xbmc.log("data = %s" % str(challenge), 1)
            result = requests.post(url=licurl, headers=ab, data=challenge, verify=False)
            data = result.json()

            xbmc.log("result = %s" % str(data), 1)

            licens = data.get('ServiceResponse', {}).get('OutData', {}).get('LicenseInfo', '')
            if PY3:
                licens = licens.encode(encoding='utf-8', errors='strict')
            xbmc.log("license = %s" % str(licens), 1)

        self.send_response(200)
        self.end_headers()

        self.wfile.write(licens)


def find_free_port():
    with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
        s.bind(('', 0))
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        addon.setSetting('proxyport', str(s.getsockname()[1]))
        return s.getsockname()[1]


address = '127.0.0.1'  # Localhost

port = 41025

server_inst = TCPServer((address, port), SimpleHTTPRequestHandler)
# The follow line is only for test purpose, you have to implement a way to stop the http service!
xbmc.log("[MYCANAL] Starting PROXY Licence Server on %s" % str(port), 1)
server_inst.serve_forever()
