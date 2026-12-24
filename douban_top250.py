
# from bs4 import BeautifulSoup
# page = """<div class="list">
# <article class="item"><h2><a href="/a">Python 入门</a></h2><span class="price">29</span></article>
# <article class="item"><h2><a href="/b">数据分析</a></h2><span class="price">49</span></article></div>"""
# soup = BeautifulSoup(page, "html.parser")
# for item in soup.select("article.item"):
#     a = item.select_one("h2 a")
#     print(a.get_text(strip=True), a["href"], int(item.select_one("span.price").get_text(strip=True)))

import requests
import csv
from lxml import etree

def bao(url):
    headers={'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36 Edg/155.0.0.0'
        ,'cookie': 'bid=91k2S3L647s; _pk_id.100001.4cf6=78996610cff35437.1774442377.; ll="118267"; __utmc=30149280; __utmc=223695111; _vwo_uuid_v2=D6F5A2A6B9FC01D8972B55F706AEE09F3|4fada4ed860b50ad67811002787af382; ap_v=0,6.0; __utma=30149280.1506520969.1774442378.1792669926.1792673342.7; __utmb=30149280.0.10.1792673342; __utmz=30149280.1792673342.7.4.utmcsr=sec.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; __utma=223695111.2121543596.1774442378.1792669934.1792673342.7; __utmb=223695111.0.10.1792673342; __utmz=223695111.1792673342.7.5.utmcsr=sec.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1792673342%2C%22https%3A%2F%2Fsec.douban.com%2F%22%5D; _pk_ses.100001.4cf6=1'
        , 'referer': 'https://movie.douban.com/chart'
            }
    res=requests.get(url,headers=headers)
    page=res.content.decode(encoding='utf-8')
    html=etree.HTML(page)
    list_data=html.xpath('//ol//li')
    for li in list_data:
        title=li.xpath('.//a/span[1]/text()')
        person=li.xpath('.//div/span[4]/text()')
        score=li.xpath('.//div/span[2]/text()')
        person=person[0].replace('人评价','').strip()  if person else ''
        writer.writerow({'标题':title[0],
                         '人数':person,
                         '评分':score[0], })

if __name__=="__main__":
    field=['标题','人数','评分']
    with open('doubao_top250.csv','w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=field    )
        writer.writeheader()

        for i in range(11):
            pg=i*25
            url=f'https://movie.douban.com/top250?start={pg}'
            print(f'====正在爬取第{i + 1}页，start={pg}====')

            bao(url)
