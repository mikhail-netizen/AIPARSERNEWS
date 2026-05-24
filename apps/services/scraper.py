import requests

from bs4 import BeautifulSoup

def get_text(url):
    try:
        r = requests.get(url, timeout=5)
        soup = BeautifulSoup(r.text, "html.parser")

        paragraphs = soup.find_all("p")
        text = " ".join(p.get_text() for p in paragraphs)

        return text[:3000]
    except Exception as e:
        print("error",e)
        return ""

