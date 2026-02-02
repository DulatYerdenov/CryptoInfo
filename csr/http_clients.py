from aiohttp import ClientSession

from async_lru import alru_cache




class HttpClient:
    def __init__(self, base_url: str,api_key: str):
        self._session = ClientSession(
            base_url=base_url,
            headers={"X-CMC_PRO_API_KEY": api_key})



class CMCHttpClient(HttpClient):
    @alru_cache
    async def get_listings(self):
        async with self._session.get("/v1/cryptocurrency/listings/latest") as response:
            result = await response.json()
            return result["data"]



    async def get_currency(self, currency_id: int):
        async with self._session.get(f"/v1/cryptocurrency/quotes/latest?id={currency_id}") as response:
            result = await response.json()
            return result["data"] [ str(currency_id) ]      