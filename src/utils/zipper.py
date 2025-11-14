import io
import json
import zipfile

async def zip_location_json(location: dict) -> bytes:
    """Упаковывает JSON с локацией в zip-архив и возвращает байты."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
        zipf.writestr("location.json", json.dumps(location, indent=2, ensure_ascii=False))
    return buffer.getvalue()
