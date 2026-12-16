
class Solution:
    def __init__(self):
        self.url_map = {}
        self.counter = 0

    def encode(self, longUrl: str) -> str:
        if longUrl not in self.url_map:
            self.counter += 1
            self.url_map[longUrl] = str(self.counter)

        return self.url_map[longUrl]

    def decode(self, shortUrl: str) -> str:
        for url, key in self.url_map.items():
            if key == shortUrl:
                return url

        return ""
