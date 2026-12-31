import requests

url = ('https://skyserver.sdss.org/dr20/'
       'SkyServerWS/ImgCutout/getjpeg')
params = dict(ra=179.68929, dec=-0.45438, scale=0.2,
              width=400, height=400)
response = requests.get(url, params=params, timeout=120)
with open('galaxy.jpg', 'wb') as f:
    f.write(response.content)
