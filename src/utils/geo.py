from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderServiceError
import asyncio
from starlette.concurrency import run_in_threadpool

geolocator = Nominatim(user_agent="geoapp")

async def coords_to_location(lat: float, lon: float) -> dict:
    """
    Преобразует координаты в реальную локацию с помощью OpenStreetMap (Nominatim).
    """
    try:
        location = await _get_location(lat, lon)
        if location:
            address = location.raw.get("address", {})
            return {
                "country": address.get("country"),
                "city": address.get("city") or address.get("town") or address.get("village"),
                "region": address.get("state"),
                "display_name": location.address
            }
        else:
            return {"country": None, "city": None, "region": None, "display_name": None}
    except (GeocoderTimedOut, GeocoderServiceError) as e:
        return {"error": str(e)}

# вспомогательная функция — синхронный вызов в отдельном потоке

async def _get_location(lat: float, lon: float):
    return await run_in_threadpool(lambda: geolocator.reverse((lat, lon), language="en"))
