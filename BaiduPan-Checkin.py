'''
Author: Ewithome 1104094894@qq.com
Date: 2026-05-25 16:53:42
LastEditors: Ewithome 1104094894@qq.com
LastEditTime: 2026-05-27 16:34:38
FilePath: \BaiduPanCheck\BaiduPan-Checkin.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import requests
import time
import re
import os
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

cookie_file_path = os.path.join(os.path.dirname(__file__), 'cookies.txt')
if os.path.exists(cookie_file_path):
    with open(cookie_file_path, 'r', encoding='utf-8') as cookie_file:
        COOKIES = cookie_file.read().strip()
else:
    # Fallback to env var or built-in default if cookies.txt is missing.
    COOKIES = os.environ.get('BAIDU_COOKIE', 'XFI=f6b017eb-ffe2-999c-f751-00244b17d4bb; XFCS=84619A420ACC94FAD05CE3A9241922543EC4B9C978152C7CC74844FF4DD72327; BDUSS=xZUzBEcnhpb3lzRUxXa1VqaFNiTzhXbXc0Vkl1RnJhY2NnQWl4d2NjaGRYZTFwRVFBQUFBJCQAAAAAAQAAAAEAAABgrA6E1qrKtr~i1cXAz8qmAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAF3QxWld0MVpbk; BDUSS_BFESS=xZUzBEcnhpb3lzRUxXa1VqaFNiTzhXbXc0Vkl1RnJhY2NnQWl4d2NjaGRYZTFwRVFBQUFBJCQAAAAAAQAAAAEAAABgrA6E1qrKtr~i1cXAz8qmAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAF3QxWld0MVpbk; BIDUPSID=A23EE720E863DC34C42FF582ECE1EC03; PSTM=1774590261; BAIDUID=C58F8005C21C40E2397F5199BDBDF530:FG=1; STOKEN=ad5c87465526e04d3918d014590d23361bf5987ea8a2d026b66c3f6802ff34a3; PANWEB=1; MAWEBCUID=web_mukibIIlJsOjmtkYUtxTKbCKEzBNBRqPwzcgHUYFNzOtnBktsi; MCITY=-153%3A; BAIDUID_BFESS=C58F8005C21C40E2397F5199BDBDF530:FG=1; ZFY=Y3xO2yhwvID19oXjsuJ13OraJBgGPqBVF2JNQ9Lfwo0:C; newlogin=1; Hm_lvt_fa0277816200010a74ab7d2895df481b=1779696875; H_PS_PSSID=63145_67861_68165_69004_69200_69294_69586_69617_69677_69684_69763_69799_69778_69846_69917_69908_69961_70043_70093_70037_70117_70152_70162_70221_70188_70240_70200_70294_70281_70321_70142_70356_70392_70439_70419_70448_70465_70477_70475_70473_70370; H_WISE_SIDS=63145_67861_68165_69004_69200_69294_69586_69617_69677_69684_69763_69799_69778_69846_69917_69908_69961_70043_70093_70037_70117_70152_70162_70221_70188_70240_70200_70281_70321_70142_70356_70392_70439_70419_70448_70465_70477_70475_70473_70370; BAIDU_WISE_UID=wapp_1779765995839_280; H_WISE_SIDS_BFESS=63145_67861_68165_69004_69200_69294_69586_69617_69677_69684_69763_69799_69778_69846_69917_69908_69961_70043_70093_70037_70117_70152_70162_70221_70188_70240_70200_70281_70321_70142_70356_70392_70439_70419_70448_70465_70477_70475_70473_70370; __bid_n=19e6256dcc96864a5e6c50; in_source=; RT="z=1&dm=baidu.com&si=74e35691-b007-41f9-9b01-af3b21d38d66&ss=mpnmv2tb&sl=2&tt=75h&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=59a0&ul=5hyo&hd=5hz2"; Hm_lvt_7a3960b6f067eb0085b7f96ff5e660b0=1777340427,1779696732,1779860786; BDCLND=Hh%2Fkxdry13PFWAiRtvz%2B2cnj5ECUT1d2%2F8khejE4vXA%3D; csrfToken=XVVSQDsLjs9T_-Q89wtHT4rY; Hm_lvt_182d6d59474cf78db37e0b2248640ea5=1779696861,1779870844; Hm_lpvt_182d6d59474cf78db37e0b2248640ea5=1779870844; PANPSC=16284511210200199914%3AN%2BPEInrc9NUD7fzXFGkmtVcS2d9ns3O5C61tf8CKQkgPQ%2B2hXPQu63Ay8T66GFwAnR2SrT9COgt9lg%2FQWnWGxipPymoB8yIZ0omANRMj2FyheM9XoyN764rLI9jGOZo3RCIWqklzkEfiLaLUl0KD5NBMgIS%2FR7Sv6%2FTXSY4Y8pqj8E5ezcMFGN%2FZNxYqB%2FwKgNYKmSb4sdK5qiawDgpSnF9K9yVk1uvAIeyF%2FPchmo%2B3fxql7kjipCFIrhGXxK4jXop35tvz9t8gEpNoksJSz70PmZDOnyh1H0oa8fE7LOtUr0jTCutBeI6FdtEtbJvID70b0UDn6r8FGSuwxf9X01V%2BQcH%2B3l7QRv0cazOZ1fty45GLnXTRC5KxVlqrIDxM; ndut_fmt=9B73918394094F1C56D8E6C1DA15FAB2FA2E1313F0D5EA428E29E81AF98B2209')

HEADERS = {
    'Connection': 'keep-alive',
    'Accept': 'application/json, text/plain, */*',
    'User-Agent': 'Mozilla/5.0 (Linux; Android 11; Pixel 5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.91 Mobile Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Dest': 'empty',
    'Referer': 'https://pan.baidu.com/wap/svip/growth/task',
    'Accept-Encoding': 'gzip, deflate',
    'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7',
    'Cookie': COOKIES
}

TIMEOUT = 15


def get_proxy_env():
    proxy_keys = ["HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"]
    return {k: os.environ.get(k) for k in proxy_keys if os.environ.get(k)}


def print_proxy_hint():
    proxy_env = get_proxy_env()
    print("检测到网络链路异常，疑似代理导致 TLS 握手失败。")
    if proxy_env:
        print("当前代理环境变量：")
        for key in proxy_env:
            print(f"  - {key}")
    else:
        print("未检测到 HTTP(S)_PROXY 环境变量，但系统代理/抓包工具仍可能影响连接。")
    print("请先关闭代理工具后重试。")


def build_session():
    session = requests.Session()
    # 避免读取系统 HTTP(S)_PROXY，某些代理会导致 TLS 握手 EOF。
    session.trust_env = False
    retry = Retry(
        total=3,
        connect=3,
        read=3,
        status=3,
        backoff_factor=0.8,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["HEAD", "GET", "OPTIONS"]
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session


SESSION = build_session()


def safe_get(url):
    try:
        return SESSION.get(url, headers=HEADERS, timeout=TIMEOUT)
    except requests.exceptions.SSLError as exc:
        print(f"网络 SSL 握手失败: {exc}")
        print_proxy_hint()
    except requests.exceptions.ProxyError as exc:
        print(f"代理连接失败: {exc}")
        print_proxy_hint()
    except requests.exceptions.RequestException as exc:
        print(f"网络请求失败: {exc}")
    return None

def signin():
    url = 'https://pan.baidu.com/rest/2.0/membership/level?app_id=250528&web=5&method=signin'
    response = safe_get(url)
    if response is None:
        return
    if response.status_code == 200:
        sign_point = re.search(r'points":(\d+)', response.text)
        signin_error_msg = re.search(r'"error_msg":"(.*?)"', response.text)
        print(f"签到成功, 获得积分: {sign_point.group(1) if sign_point else '未知'}")
        if signin_error_msg:
            print(f"签到错误信息: {signin_error_msg.group(1)}")
    else:
        print("签到失败")

def delay(seconds):
    time.sleep(seconds)

def get_daily_question():
    url = 'https://pan.baidu.com/act/v2/membergrowv2/getdailyquestion?app_id=250528&web=5'
    response = safe_get(url)
    if response is None:
        return None, None
    if response.status_code == 200:
        answer = re.search(r'"answer":(\d+)', response.text)
        ask_id = re.search(r'"ask_id":(\d+)', response.text)
        if answer and ask_id:
            return answer.group(1), ask_id.group(1)
    return None, None

def answer_question(answer, ask_id):
    url = f'https://pan.baidu.com/act/v2/membergrowv2/answerquestion?app_id=250528&web=5&ask_id={ask_id}&answer={answer}'
    response = safe_get(url)
    if response is None:
        return
    if response.status_code == 200:
        answer_msg = re.search(r'"show_msg":"(.*?)"', response.text)
        answer_score = re.search(r'"score":(\d+)', response.text)
        print(f"答题成功, 获得积分: {answer_score.group(1) if answer_score else '未知'}")
        if answer_msg:
            print(f"答题信息: {answer_msg.group(1)}")
    else:
        print("答题失败")

def get_user_info():
    url = 'https://pan.baidu.com/rest/2.0/membership/user?app_id=250528&web=5&method=query'
    response = safe_get(url)
    if response is None:
        return
    if response.status_code == 200:
        error_code = re.search(r'"error_code":(\d+)', response.text)
        error_msg = re.search(r'"error_msg":"(.*?)"', response.text)
        if error_code and error_code.group(1) != '0':
            print("获取用户信息失败，可能 cookie 已过期，请更新 cookie")
            if error_msg:
                print(f"错误信息: {error_msg.group(1)}")
            return
        current_value = re.search(r'current_value":(\d+)', response.text)
        current_level = re.search(r'current_level":(\d+)', response.text)
        if current_value or current_level:
            print(f"当前会员等级: {current_level.group(1) if current_level else '未知'}, 成长值: {current_value.group(1) if current_value else '未知'}")
        else:
            print("获取用户信息失败，可能 cookie 已过期，请更新 cookie")
    else:
        print("获取用户信息失败，可能 cookie 已过期，请更新 cookie")

def main():
    signin()
    delay(3)
    answer, ask_id = get_daily_question()
    if answer and ask_id:
        answer_question(answer, ask_id)
    get_user_info()

if __name__ == "__main__":
    main()

# 云函数入口
def handler(event, context):
    main()
