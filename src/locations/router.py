from fastapi import APIRouter, Response, BackgroundTasks, Depends
from src.core.database import get_db
from src.locations.schemas import CoordsIn
from src.locations.service import process_coords
from starlette.concurrency import run_in_threadpool
from src.auth.dependencies import require_admin

router = APIRouter(prefix="/locations", tags=["Locations"])

async def save_request_log(entry: dict):
    db = get_db()
    await run_in_threadpool(lambda: db["logs"].insert_one(entry))

@router.post("/from-coords", response_class=Response)
async def from_coords(payload: CoordsIn, background_tasks: BackgroundTasks):
    zipped, location = await process_coords(payload.lat, payload.lon)

    # сохраняем лог в фоне
    background_tasks.add_task(save_request_log, {
        "coords": payload.dict(),
        "location": location
    })

    return Response(
        content=zipped,
        media_type="application/zip",
        headers={"Content-Disposition": "attachment; filename=location.zip"}
    )
@router.delete("/clear-logs")
async def clear_logs(user=Depends(require_admin)):
    db = get_db()
    db["logs"].delete_many({})
    return {"message": "Logs cleared"}
