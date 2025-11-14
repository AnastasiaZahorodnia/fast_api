import pytest
from src.utils.geo import get_location_from_coords

@pytest.mark.asyncio
async def test_get_location_from_coords(mocker):
    mocker.patch("src.utils.geo.Nominatim.reverse", return_value=mocker.Mock(
        raw={"address": {"city": "Paris", "country": "France"}}
    ))
    result = await get_location_from_coords(48.85, 2.35)
    assert result.city == "Paris"
    assert result.country == "France"
