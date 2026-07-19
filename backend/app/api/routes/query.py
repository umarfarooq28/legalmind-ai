from fastapi import APIRouter
from pydantic import BaseModel

#from rag.Chain import query
from rag.MutipleAgent import query
from datetime import datetime

from db.Mongo import audit_collection

from db.redis_cache import get_cache_answerL, set_cache_answer
router = APIRouter()

class Questionrequest(BaseModel):
    question : str
    top_k : int


def log_query(question: str, answer: str, sources: list, user : str= "anonymous"):
    """Log every query for audit trail"""

    audit_collection.insert_one({
        "question" : question,
        "answer"   : answer[:200],    # preview only
        "sources"  : sources,
        "user"     : user,
        "timestamp": datetime.utcnow().isoformat()
    })

    print(f"[MongoDB] Query logged for user: {user}")


@router.post("/ask_question")
def ask_question(request : Questionrequest):
    
    cached_answer = get_cache_answerL(request.question, request.top_k)
    if cached_answer:
        return cached_answer

    response, answer = query(request.question, request.top_k)  # unpack both

    log_query(
        request.question,
        answer["answer"],      # ← plain string, not the StreamingResponse
        answer["citations"]
    )

    set_cache_answer(request.question, request.top_k, answer)  # ← cache the dict, not the stream

    return response  # ← return the stream to frontend   

