from fastapi import FastAPI, Depends
import uvicorn

from api.routes.query import router
from api.routes.documents import router1
from api.routes.uploadingdocuments import router2
from api.routes.job_status import router3
from api.routes.feedback import route4
from api.routes.audit_logs import route5
from api.routes.register_page import router6
from api.routes.loginpage import route7
from api.routes.protected import rounter8

from db.postgres import init_db

from api.routes.protected import get_current_user

app = FastAPI()

app.include_router(router, dependencies=[Depends(get_current_user)])
app.include_router(router1, dependencies=[Depends(get_current_user)])
app.include_router(router2, dependencies=[Depends(get_current_user)])
app.include_router(router3, dependencies=[Depends(get_current_user)])
app.include_router(route4, dependencies=[Depends(get_current_user)])
app.include_router(route5, dependencies=[Depends(get_current_user)])
app.include_router(router6)
app.include_router(route7)
app.include_router(rounter8)


from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)


@app.on_event("startup")
def startup():
    init_db()
    print("[App] Database tables initialized")

@app.get("/")
def home():

    return ("""Welcome to AI- legal document Assisant""")


if __name__ == "__main__":
    uvicorn.run("main:app")

