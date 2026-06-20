from fastapi import FastAPI,Depends,HTTPException,status
from sqlmodel import SQLModel,Session,Field,select,create_engine
from typing  import Annotated
from pydantic import BaseModel

class students(BaseModel):
    name: str
    description: str | None

class students(SQLModel,table=True):
    name: str = Field(index=True, primary_key=True)
    age: int  = Field(index=True)
    city:int = Field()
    studentId:int = Field(default = None, primary_key =True  )
    email: str = Field()

sqlite_filename = "database.db"
sqlite_db_url = f"sqlite:///{sqlite_filename}"

connect_arg =  {"check_same_thread": False}
# connect our database to the app 
engine =create_engine(sqlite_db_url, connect_args=connect_arg)


def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

def create_db():
     return SQLModel.metadata.create_all(engine)


app = FastAPI()


@app.on_event("startup")
def main():
    create_db()

@app.get("/")
def main():
    return "home page"

@app.post("/register")
def create_post (register :students,session:SessionDep):
    session.add(register)
    session.commit()
    session.refresh(register)
    return register
    
# @app.get("/register/{Students}")
# def get_students(students: str,session:SessionDep):
#     session.add(students)
#     session.commit()
#     session.refresh(students)