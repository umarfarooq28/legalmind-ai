from fastapi import APIRouter,Query
from db.Mongo import audit_collection

route5 = APIRouter()

@route5.get("/audit-logs")
def audit_function(
    page : int = Query(default=1, ge= 1),
    page_size : int = Query(default=10, ge=1, le=50)
):
    total = audit_collection.count_documents({})
    offset = (page - 1) * page_size
    logs = list(
        audit_collection.find({}, {"_id": 0})  # exclude MongoDB _id
        .sort("timestamp", -1)
        .skip(offset)
        .limit(page_size)                                      # newest first
    )

    return {
        "total" : total,
        "page" : page,
        "page_size" : page_size,
        "logs" : logs
    }
