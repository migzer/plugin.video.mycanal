import xbmc

import base64
import json
import re

import requests
import urllib.parse

from tools import pl_char


class MyCanalService:
    def __init__(self):
        self.session = requests.Session()
        self.proxyport = 41025

        self.cinema_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/6006.json'
        self.tv_show_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/6003.json'
        self.sport_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/5980.json'
        self.child_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/6001.json'
        self.doc_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/5978.json'
        self.lifestyle_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/5976.json'
        self.infos_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/5872.json'
        self.music_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/5974.json'
        self.channel_on_demand_url = 'https://hodor.canalplus.pro/api/v2/mycanal/page/{}/104556.json'
        self.on_going_url = 'https://hodor.canalplus.pro/api/v2/mycanal/me/{}/lists/ongoing'

    def create_token(self, device_id, pass_id):
        """
        Create token.
        """
        data = {
            'deviceId': device_id,
            'media': 'PC',
            'noCache': 'false',
            'portailId': 'vbdTj7eb6aM.',
            'vect': 'INTERNET',
            'zone': 'cpfra',
            'passId': pass_id
        }
        cookies = {
            'akacd_pr_pass_api_origin': '3902579426~rv=9~id=ed7162c28758e8191793537d13bd7c51',
            'ak_bmsc': '522AED2675FB32D43244BF4E4051A964~000000000000000000000000000000~YAAQFm7MF0OHIZqRAQAAlk+PqRhVZJx+6S2Aftu1KfYhDpdcnDHco8mXbolfAW4wiONpaxBJvOxc8Ik8aQAFrjlieIHTn4lFtIoX1EbC9upJkhrrFavgLpQjb40ceDEDrbWE+u8DHLDhhoznRMdyMAjARiJ6tAAiFq2Y+ZjnWQvIcQDP/nO3MULrM2TnpWew7/+IyqeBfg7NsCnOCdoMiYouQP7ftifWJHDnW2r7s2Ug5G8FSA/2+bf17Nsx8npwg7UrzqCEXUHeP26oQoaeJXXSXz/7qxVmJdxaW9jkpqtgEinsaRJlquJIvh3Cqrs5jtcKQkWfTHk4jMLxoHa2own0dScVPLJmPCQ1oFh5h92Ojwg1KCdjxWf2YP8fIKz6cw=='
        }
        headers = {
            'accept': '*/*',
            'accept-language': 'fr-FR,fr;q=0.9',
            'content-type': 'application/x-www-form-urlencoded',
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

        response = self.session.post(
            url='https://pass-api-v2.canal-plus.com/provider/services/fr/public/createToken',
            headers=headers,
            data=data,
            cookies=cookies,
            verify=False
        )
        data = response.json()
        pass_token = data.get('response', {}).get('passToken', '')

        return pass_token

    def init_live_tv(self, pass_token, device_id, device_key_id):
        """

        """
        headers = {
            'accept': 'application/json, text/plain, */*',
            'accept-language': 'fr-FR,fr;q=0.9',
            'content-type': 'application/json',
            'origin': 'https://secure-player.canal-plus.com',
            'priority': 'u=1, i',
            'referer': 'https://secure-player.canal-plus.com/',
            'sec-ch-ua': '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'cross-site',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36',
        }

        data = {
            "ServiceRequest": {
                "InData": {
                    "PassData": {
                        "Id": 0,
                        "Token": pass_token
                    },
                    "UserKeyId": device_id,
                    "DeviceKeyId": device_key_id,
                    "PDSData": {
                        "GroupTypes": "1;2;4"
                    }
                }
            }
        }

        data = json.dumps(data)

        urlk = 'https://ltv.slc-app-aka.prod.bo.canal.canalplustech.pro/api/V4/zones/cpfra/devices/3/apps/1/jobs/InitLiveTV'

        response = self.session.post(urlk, headers=headers, data=data, verify=False)
        data = response.json()

        live_token = data.get("ServiceResponse", {}).get("OutData", {}).get("LiveToken", "")
        channels_group = data.get('ServiceResponse', {}) \
            .get('OutData', {}) \
            .get('PDS', {}) \
            .get('ChannelsGroups', {}) \
            .get('ChannelsGroup', {})

        return {
            'live_token': live_token,
            'channels_group': channels_group
        }

    def get_dvr_src(self, url):
        """

        """
        headers = {
            'accept': '*/*',
            'accept-language': 'fr-FR,fr;q=0.9',
            'content-type': 'application/x-www-form-urlencoded',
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
        response = self.session.get(url, headers=headers, verify=False)
        data = response.json()

        str_url = data.get("dvr", {}).get('src', None)
        return str_url

    def get_stream_url(self, str_url):
        """

        """
        headers2 = {

            'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:93.0) Gecko/20100101 Firefox/93.0',
            'Accept': '*/*',
            'Accept-Language': 'en-US,en;q=0.9,pl;q=0.8',
        }
        stream_url = self.session.get(str_url, headers=headers2, verify=False).url
        stream_url = re.sub('(\?token.+?)$', '/manifest', stream_url)

        return stream_url

    def get_certificate(self):
        """

        """
        response = self.session.get(
            'https://secure-webtv-static.canal-plus.com/widevine/cert/cert_license_widevine_com.bin'
        )

        certificate = base64.b64encode(response.content).decode('utf-8')
        return certificate

    def get_cms_token(self):
        """

        """

        headers = {
            'accept': '*/*',
            'accept-language': 'fr-FR,fr;q=0.9',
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

        params = (
            ('abTestingPopulation', '1'),
            ('pdsNormal',
             '[19,26,30,47,64,83,101,142,154,177,198,228,252,259,268,270,274,282,289,290,292,294,296,301,302,310,311,312,313,322,324,352,356,362,378,381,384,396,398,436,440,450,451,470,480,481,484,487,503,504,505,513,516,518,520,521,525,526,531,532,533,534,535,540,543,544,545,549,550,551,552,553,554,556,557,560,568,569,570,571,576,577,580,581,582,583,584,585,586,587,588,589,591,592,593,595,596,597,598,599,603,604,605,611,612,613,620,628,632,633,635,636,637,638,645,650,651,652,653,654,670,675,678,680,681,692,693,696,723,726,728,806,813,815,819,822,872,899,900,920,921,922,923,924,925,926,927,928,929,930,931,932,933,934,935,936,937,938,939,940,941,942,943,970,971,972,973,974,975,998,1067,1068,1069,1070,1071,1074,1076,1077,1079,1080,1092,1093,1094,1102,1105,1106,1107,1108,1109,1110,1111,1112,1113,1114,1115,1116,1117,1118,1119,1120,1121,1122,1123,1124,1125,1126,1127,1128,1135,1136,1137,1138,1139,1140,1141,1142,1143,1144,1145,1146,1147,1148,1149,1150,1151,1152,1153,1154,1155,1156,1157,1158,21120]'),
            ('isAuthenticated', '1'),
            ('isKidsProfile', '0'),
            ('collectUserData', '1'),
            ('language', 'fr-fr'),
            ('macros', 'ALD_CNL,ALD_CP,ALD_CS,ALD_TVGRAT,EAD_TR,OFFER,SERVICES,TV_CP'),
            ('micros',
             'ACCESS_CRITERIA:[AC_UEFA123,AC_FOOT,AC_RUGBY,AC_SPORT,AC_UNION123,AC_UNION418],ALD_CNL:[RALD_CNL_ACC_TV],ALD_CP:[],ALD_CS:[RALD_CS_ACC_TV,RMUS,RSEC,RABM,RBOR,RDCH,RDJU,REQL,RESP,RPCH,RACT,RPLA,RCI,RPPM,RTVA,RAB1,RGAM,RJ1,RMTV,RRTL,RDEU,RCAJ,RMGA,RMCM,RMZZ,RNGW,RNGE,RNIC,RPLAE,RPLCI,RTJI,RTUR,RTVB,RUTV,RHIS,RBET,RBEI,RSBA,RM6M,RN4T,RNJU,RNOV,RSEA,RC8,RCST,RMEL,RGUM,RCNW,RIFS,RCPS,RCSE,RALD_CP_ACC_TV,RDISNC,RTLT,RCMD,ROLY,RPWI,RPOL,RTLH,RBFM,RPAP,RCPFT,RCPST,RCPG,RCPD,RCPE,RCPC,RCPP,RCSE,RPUS,RPD,RCPK,RCPB,RDAZ,RUEFA],ALD_TVGRAT:[RALD_TNT_GRAT,RGLI,RTF1,RHD1,RNT1,RTMC,RM6,RW9,R6TER,RART,RMCD,RFR2,RFR3,RFR4,RFR5,RMCS,ROKO,RFTV,RSLA,RCBX,RNRJ,RCHR,RFR24,REQP],APP_PARTNER:[MAUG,PARP,ASST],CATCHUP:[-1],CPL_INF:[RCPL_INF_TV,RCPL_TVOD,RFPL],EAD_TR:[-1],LIVE:[-1],L_GRAT:[-1],MYCANAL:[RMC_FLX2,RMC_D2G,RMC_TV,RMC_FLX3],OFFER:[OAE,O_ABO,DISN,CP,TV,PANO,BEIN,NNO,PARP,PDE,RPD,OCI,UEFA,DAZ],PARTNER:[FREE],PRESSE:[PRSMA],SERVICES:[READ_TR,RMULTI_ECR_CP,RMULTI_ECR_CS,U_CNL,STZ],TV_CP:[],TV_CS:[-1],VOD:[-1],V_GRAT:[-1],ZONE:[]'),
            ('offerLocation', 'fr'),
            ('offerZone', 'cpfra'),
        )

        response = self.session.get('https://hodor.canalplus.pro/api/v2/mycanal/authenticate.json/webapp/6.0',
                                    headers=headers, params=params)

        print(response)
        data = response.json()
        cms_token = data.get('token', '')

        return cms_token

    def get_page(self, url, cms_token):
        """

        """
        response = requests.get(url.format(cms_token))

        page = response.json()
        # xbmc.log(str(page), 1)

        items = []
        seasons = page.get('detail', {}).get('seasons', [])
        episodes = page.get('episodes', {}).get('contents', [])

        for season in seasons:
            title = page.get('detail', {}).get('informations', {}).get('title', '')
            season_number = season.get('seasonNumber', -1)

            if season_number != -1:
                title = f"{title} {season_number}"

            items.append({
                'title': title,
                'url': season.get('onClick', {}).get('URLPage', ''),
                'type': 'folder',
                'image': page.get('detail', {}).get('informations', {}).get('URLImage', '')
            })

        for episode in episodes:
            items.append({
                'title': episode.get('title', ''),
                'url': episode.get('URLPage', ''),
                'type': 'VoD',
                'content_id': episode.get('contentID', ''),
                'image': episode.get('URLImage', ''),
            })

        return items

    def get_on_going(self, cms_token, pass_token):
        """

        """
        url = self.on_going_url.format(cms_token)
        xbmc.log(str(url), 1)
        xbmc.log(str(pass_token), 1)
        headers = {
            'accept': '*/*',
            'accept-language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7',
            'origin': 'https://www.canalplus.com',
            'priority': 'u=1, i',
            'referer': 'https://www.canalplus.com/',
            'sec-ch-ua': '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'cross-site',
            'tokenpass': pass_token,
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36',
            'xx-profile-id': '0',
        }

        params = {
            'dsp': 'detailPage',
            'imageRatio': '169',
            'titleDisplayMode': 'all',
            'displayLogo': 'true',
            'maxContentRemaining': '15',
            'discoverMode': 'true',
            'displayNBOLogo': 'true',
            'distmodes': 'catchup,svod,pretvod,tvod,posttvod',
        }
        response = self.session.get(url, params=params, headers=headers)
        page = response.json()
        xbmc.log(str(page), 1)

        contents = []
        for content in page.get('contents', []):
            title = content.get('title', '')
            subtitle = content.get('subtitle', '')

            if subtitle:
                title = f"{title} - {subtitle}"
            contents.append({
                'title': title,
                'url': content.get('onClick', {}).get('URLPage', ''),
                'type': content.get('type'),
                'content_id': content.get('contentID', ''),
                'image': content.get('URLImage', ''),
            })

        xbmc.log(str(contents), 1)
        return contents

    def search_query(self, query, cms_token):
        """

        """
        url = f'https://hodor.canalplus.pro/api/v2/mycanal/search/mycanal_channel_discover_deduplicate/{cms_token}/query/{urllib.parse.quote(query)}'
        xbmc.log(str(url), 1)
        headers = {
            'accept': '*/*',
            'accept-language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7',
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

        payload = (
            ('distmodes', '["tvod","catchup","svod"]'),
            ('channelImageColor', 'white'),
            ('displayNBOLogo', 'true')
        )
        response = self.session.get(url, params=payload, headers=headers)
        page = response.json()
        xbmc.log(str(page), 1)

        contents = []
        for content in page.get('contents', []):
            title = content.get('title', '')
            subtitle = content.get('subtitle', '')

            if subtitle:
                title = f"{title} - {subtitle}"
            contents.append({
                'title': title,
                'url': content.get('onClick', {}).get('URLPage', ''),
                'type': content.get('type'),
                'content_id': content.get('contentID', ''),
                'image': content.get('URLImage', ''),
            })

        xbmc.log(str(contents), 1)
        return contents

    def get_stream_url_ex(self, value_pass_token, device_id, video_id):
        """

        """
        HAPI_BASE_URL = 'https://secure-gen-hapi.canal-plus.com'

        URL_STREAM_DATAS = 'https://secure-gen-hapi.canal-plus.com/conso/view'
        URL_VIDEO_DATAS2 = 'https://secure-gen-hapi.canal-plus.com/conso/playset/unit/%s' % video_id

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:93.0) Gecko/20100101 Firefox/93.0',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'fr,fr-FR',
            'XX-DOMAIN': 'cpfra',
            'XX-OZ': 'cpfra',
            'XX-OL': 'fr',
            'XX-SERVICE': 'mycanal',
            'XX-OPERATOR': 'pc',
            'XX-API-VERSION': '3.0',
            'XX-SPYRO-VERSION': '3.0',

            'Authorization': value_pass_token,
            'XX-Profile-Id': '0',
            'XX-DEVICE': 'pc %s' % device_id,
            'Origin': 'https://www.canalplus.com',
            'Connection': 'keep-alive'
        }

        value_datas_json = self.session.get(URL_VIDEO_DATAS2, headers=headers, verify=False)
        xbmc.log('value_datas_json = %s' % str(value_datas_json), 1)
        xbmc.log('value_datas_json = %s' % str(value_datas_json.text), 1)

        value_datas_jsonparser = json.loads(value_datas_json.text)

        xbmc.log(str(value_datas_json), 1)

        comMode_value = ''
        contentId_value = ''
        distMode_value = ''
        distTechnology_value = ''
        drmType_value = ''
        functionalType_value = ''
        hash_value = ''
        idKey_value = ''
        quality_value = ''

        for stream_datas in value_datas_jsonparser["available"]:
            if 'DRM_MKPC_WIDEVINE_DASH' in stream_datas["drmType"]:
                comMode_value = stream_datas['comMode']
                contentId_value = stream_datas['contentId']
                distMode_value = stream_datas['distMode']
                distTechnology_value = stream_datas['distTechnology']
                drmType_value = stream_datas['drmType']
                functionalType_value = stream_datas['functionalType']
                hash_value = stream_datas['hash']
                idKey_value = stream_datas['idKey']
                quality_value = stream_datas['quality']

        payload = {
            'comMode': comMode_value,
            'contentId': contentId_value,
            'distMode': distMode_value,
            'distTechnology': distTechnology_value,
            'drmType': drmType_value,
            'functionalType': functionalType_value,
            'hash': hash_value,
            'idKey': idKey_value,
            'quality': quality_value,
            'contentType': distMode_value
        }

        resp_stream_datas = self.session.put(URL_STREAM_DATAS, json=payload, headers=headers, verify=False)
        jsonparser_stream_datas = json.loads(resp_stream_datas.text)
        resp_real_stream_datas = self.session.get(
            HAPI_BASE_URL + jsonparser_stream_datas['@medias'],
            headers=headers,
            verify=False
        )
        jsonparser_real_stream_datas = json.loads(resp_real_stream_datas.text)

        stream_urls = jsonparser_real_stream_datas[0]['files']
        stream_url = ''
        for st_url in stream_urls:
            if '.mpd' in st_url["distribURL"]:
                stream_url = st_url["distribURL"] + '/manifest'
            else:
                continue

        xbmc.log(str("stream_url"), 1)
        xbmc.log(str(stream_url), 1)
        return stream_url, jsonparser_stream_datas
