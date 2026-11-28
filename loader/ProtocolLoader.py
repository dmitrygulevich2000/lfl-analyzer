from .LflDataLoader import LflDataLoader
from .LineupLoader import LineupLoader


class ProtocolLoader(LflDataLoader):
    def __init__(self, build_id, match):
        super().__init__()
        self.match = match
        self.build_id = build_id

    def _get_cache_key(self):
        return f"protocol_{self.match}.json"

    def get_url(self):
        return f"{LflDataLoader.page_lfl_url(self.build_id)}/protocols/{self.match}.json"

    def _load_from_api(self):
        url = self.get_url()
        params = {"id": self.match}
        protocol = LflDataLoader.query_url(url, params)["pageProps"]

        lineup = LineupLoader(self.match).load_json()
        protocol["lineup"] = lineup
        return protocol
