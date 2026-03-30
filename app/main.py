from fastapi import FastAPI 
from app.routers import task
from app.database import engine
from app.models import task as task_model

app = FastAPI()
app.include_router(task.router)

@app.get("/")
def root():
    return {"message": "This is the Task manager API,running on FastAPI!"}

#create the database tables
task_model.Base.metadata.create_all(bind=engine)

