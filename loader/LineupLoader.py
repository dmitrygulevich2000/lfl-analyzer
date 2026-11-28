from .LflDataLoader import LflDataLoader


class LineupLoader(LflDataLoader):
    def __init__(self, match):
        super().__init__()
        self.match = match

    def _get_cache_key(self):
        return f"protocol_lineup_{self.match}.json"

    def get_url(self):
        return f"{LflDataLoader.BASE_LFL_API_URL}/matches/{self.match}/players"

    def _load_from_api(self):
        url = self.get_url()
        params = {"per_page": 100}

        return LflDataLoader.query_url(url, params)["data"]
