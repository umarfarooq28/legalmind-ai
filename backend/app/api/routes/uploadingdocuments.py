from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
import os
import uuid
from rag.ingestation import ingest
from db.postgres import UploadDocuments, Session_Local

router2 = APIRouter()

upload_folder = ("uploads")

os.makedirs(upload_folder, exist_ok=True)

job_status = {}

@router2.post("/upload")
async def uploadfolder(file: UploadFile = File(),
                       backGroundTasks : BackgroundTasks = BackgroundTasks()):
    
    if not file.filename.endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT is allowed"
        )
    
    job_id = str(uuid.uuid4())

    job_status[job_id] = "processing"

    content = await file.read()
    save_upload = os.path.join(upload_folder, file.filename)
    with open (save_upload, "wb") as f:
        f.write(content)

    # ✅ save to PostgreSQL
    db = Session_Local()
    doc = UploadDocuments(
        job_id = job_id,
        filename = file.filename,
        file_path = save_upload,
        file_size = round(len(content)/1024, 2),
        status = "processing"
    )

    db.add(doc)
    db.commit()
    db.refresh(doc)
    doc_id = doc.id
    db.close()

    backGroundTasks.add_task(runingest,save_upload,job_id,doc_id)

    return{
         "job_id"  : job_id,
         "doc_id"  : doc_id,
        "message" : "Ingestion started",
        "filename": file.filename,
        "size_kb"  : round(len(content) / 1024, 2)  # convert bytes to KB
    }

    
def runingest(file_path : str , job_id : str, doc_id : int):
    try:
        job_status[job_id] = "processing"
        ingest(file_path)
        job_status[job_id] = "done"

        db = Session_Local()
        doc = db.query(UploadDocuments).filter(UploadDocuments.id == doc_id).first()
        if doc:
            doc.status = "done"
            db.commit()
        db.close()

    except Exception as e:
        job_status[job_id] = f"failed: {str(e)}"
        db = Session_Local()
        doc = db.query(UploadDocuments).filter(UploadDocuments.id==doc_id).first()
        if doc:
            doc.status = "failed"
            db.commit()
        db.close


    

    
