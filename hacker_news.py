import requests
from bs4 import BeautifulSoup
import pprint


res = requests.get("https://news.ycombinator.com/news")
res2 = requests.get("https://news.ycombinator.com/news?p=2")
soup = BeautifulSoup(res.text, "html.parser")
soup2 = BeautifulSoup(res2.text, "html.parser")

links = soup.select(".titleline")
subtext = soup.select(".subtext")
links2 = soup2.select(".titleline")
subtext2 = soup2.select(".subtext")

mega_linkes = links + links2
mega_subtext = subtext + subtext2


def sort_stories_by_votes(hnlist):
    return sorted(hnlist, key=lambda k: k['votes'], reverse=True)


def hacker_news(links, subtext):
    hn = []
    for idx, item in enumerate(links):
        title = links[idx].get_text()
        href = links[idx].find('a').get('href', None)
        vote = subtext[idx].select(".score")
        if len(vote) :
            points = int(vote[0].get_text().replace(' points', ''))
            if points > 99:
                hn.append({"title": title, "link": href, "votes": points})
    return sort_stories_by_votes(hn)



pprint.pprint(hacker_news(mega_linkes, mega_subtext))