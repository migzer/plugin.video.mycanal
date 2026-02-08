try:
    from urllib.parse import urlencode
except ImportError:
    from urllib import urlencode


def gen_hex_code(myrange=6):
    import random
    return ''.join([random.choice('0123456789abcdef') for x in range(myrange)])


def go_to(base_url, **kwargs):
    return base_url + '?' + urlencode(
        dict(kwargs)
    )


def pl_char(char):
    if type(char) is not str:
        char = char.encode('utf-8')
    char = char.replace('\\u0105', '\xc4\x85').replace('\\u0104', '\xc4\x84')
    char = char.replace('\\u0107', '\xc4\x87').replace('\\u0106', '\xc4\x86')
    char = char.replace('\\u0119', '\xc4\x99').replace('\\u0118', '\xc4\x98')
    char = char.replace('\\u0142', '\xc5\x82').replace('\\u0141', '\xc5\x81')
    char = char.replace('\\u0144', '\xc5\x84').replace('\\u0144', '\xc5\x83')
    char = char.replace('\\u00f3', '\xc3\xb3').replace('\\u00d3', '\xc3\x93')
    char = char.replace('\\u015b', '\xc5\x9b').replace('\\u015a', '\xc5\x9a')
    char = char.replace('\\u017a', '\xc5\xba').replace('\\u0179', '\xc5\xb9')
    char = char.replace('\\u017c', '\xc5\xbc').replace('\\u017b', '\xc5\xbb')
    char = char.replace('&#8217;', "'")
    char = char.replace('&#8211;', "-")
    char = char.replace('&#8230;', "...")
    char = char.replace('&#8222;', '"').replace('&#8221;', '"')
    char = char.replace('[&hellip;]', "...")
    char = char.replace('&#038;', "&")
    char = char.replace('&#039;', "'")
    char = char.replace('&quot;', '"')
    char = char.replace('&nbsp;', ".").replace('&amp;', '&')
    return char
