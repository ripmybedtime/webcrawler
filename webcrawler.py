
from scrapling.spiders import Response, Spider
from urllib.parse import urljoin
from collections import deque
import coolterminal6000


coolterminal6000.banner()


class Webcrawler(Spider):
    name = "webcrawler"

    def __init__(self, url):
        self.start_urls = [url]
        super().__init__()

    async def parse(self, response: Response):
        links = response.css("a[href]")

        for link in links:
            url = urljoin(response.url, link.attrib.get("href"))
            yield {"url": url}


first_url = input("Enter ur url: ")

urlsfound = {first_url}
visited = set()
queue = deque([first_url])

max_pages = 20
pages_visited = 0

while queue and pages_visited < max_pages:
    current = queue.popleft()

    if current in visited:
        continue

    visited.add(current)

    try:
        result = Webcrawler(current).start()
        pages_visited += 1

        for item in result.items:
            url = item["url"]

            if url not in urlsfound:
                urlsfound.add(url)
                queue.append(url)

    except Exception as e:
        coolterminal6000.error(f"Error visiting {current}: {e}")


coolterminal6000.banner()
coolterminal6000.success(f"Pages visited: {pages_visited}")
coolterminal6000.info(f"URLs discovered: {len(urlsfound)}")
coolterminal6000.info("THE SCRAPED FILE IS SAVED in scraped.txt")

with open("scraped.txt", "w", encoding="utf-8") as f:
    for url in urlsfound:
        f.write(url + "\n")


coolterminal6000.goodbye("THANKS FOR USING MY WEB CRAWLER THIS TOOK ME SO LOOOOOOOOONG TO MAKE")
coolterminal6000.goodbye("PRESS ENTER TO QUIT")
input()
