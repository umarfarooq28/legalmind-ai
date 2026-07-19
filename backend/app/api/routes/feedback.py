from fastapi import APIRouter,Depends
from typing import Optional
from pydantic import BaseModel
from datetime import datetime

from db.Mongo import feedback_collection


route4 = APIRouter()

class Feedbackrequest(BaseModel):
    query_id : str
    rating : int 
    comment : Optional[str] = None



@route4.patch("/feed-back")
def submit_feedback(request : Feedbackrequest):

    feedback_collection.insert_one({
        "query_id"  : request.query_id,
        "rating"    : request.rating,
        "comment"   : request.comment,
        "timestamp" : datetime.utcnow().isoformat()
    })

    return {
        "Message" : "Feedback submitted successfully",
        "query_id" : request.query_id
    }

