from src.utils.geo import coords_to_location
from src.utils.zipper import zip_location_json

async def process_coords(lat: float, lon: float):
    """Преобразует координаты в локацию и упаковывает результат в zip."""
    location = await coords_to_location(lat, lon)
    zipped = await zip_location_json(location)
    return zipped, location
