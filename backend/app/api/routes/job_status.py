from fastapi import APIRouter, HTTPException
from api.routes.uploadingdocuments import job_status
from db.postgres import Session_Local
from db.postgres import UploadDocuments

router3 = APIRouter()

@router3.get("/job-status/{job_id}")
def job_staus(job_id: str):

    db = Session_Local()
    job = db.query(UploadDocuments).filter(
        UploadDocuments.job_id == job_id).first()

    #status = job_status.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail= "job_id is not found"
        )
    return {
        "job_id" : job_id,
        "status" : job.status
    }





