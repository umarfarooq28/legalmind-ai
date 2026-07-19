from fastapi import APIRouter, Query
from rag.store_vector import load_the_vector

from db.postgres import Session_Local, UploadDocuments

router1 = APIRouter() 

@router1.get("/documents")
def documents(page : int = Query(default=1, ge=1, description="page number"),
              page_size : int = Query(default=10, ge=10 , le= 50, description="page size")):
     """
    Get paginated list of all ingested documents with metadata from ChromaDB.
    """
     vectorstore = load_the_vector()
     collection = vectorstore._collection

     total = collection.count

     if total == 0:
          return {
               "total": 0,
               "page": page,
               "page_size": page_size,
               "total_pages": 0,
               "documents": []
        }
     
     # Calculate pagination offset
     offset = (page - 1) * page_size
     
     result = collection.get(
          limit=page_size,
          offset= offset,
          include=["documents","metadatas"]
     )
     documents = []
     for i in range(len(result["documents"])):
          metadata = result["metadatas"][i]
          documents.append(
               {
                    "content" : result["documents"][i][:300],
                    "source"  : metadata.get("source", "Unknown"),
                    "page" : metadata.get("page", "N/A"),
                    "total_pages" : metadata.get("total_pages", "N/A"),
                    "created_at" : metadata.get("creationdate", "N/A")

               }
          )

          return {
               "total"       : total,
               "page"        : page,
               "page_size"   : page_size,
               #"total_pages" : -(-total // page_size),  # ceiling division
               "documents"   : documents
          }

@router1.get("/documentlist")
def documentlist():

     db = Session_Local()
     doc = db.query(UploadDocuments).all()

     return doc
