import urllib.request
from http.cookiejar import MozillaCookieJar

cookie_jar = MozillaCookieJar('youtube_dl/cookies.txt')

opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))

opener.open('https://youtube.com')

cookie_jar.save(ignore_discard=True, ignore_expires=True)

with open('youtube_dl/cookies.txt', 'r', encoding='utf-8') as f:
    print(f.read())
