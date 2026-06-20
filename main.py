# from fastapi import FastAPI
# from enum import Enum
# from pydantic import BaseModel


# class userStatus (str,Enum):
#     online = "Online"
#     offline = "Offline"
#     notKnown = "Not Known"
#     death = "Death"
    
    
# class User (BaseModel):
#     name : str
#     age : str
#     password : str
#     city : str | None = None
# users = [
# {"full_name": "Alice Johnson", "password": "aB9!xTzQwL", "profile": "User", "city": "Dallas", "hometown": "Miami"},
# {"full_name": "Bob Smith", "password": "Xy7@LmNpQ2", "profile": "Admin", "city": "San Jose", "hometown": "Boston"},
# {"full_name": "Charlie Brown", "password": "Rt8$PwQkZ1", "profile": "Guest", "city": "Chicago", "hometown": "Seattle"},
# {"full_name": "Diana Lopez", "password": "Qw3#ZxTyU9", "profile": "Moderator", "city": "Houston", "hometown": "Cleveland"},
# {"full_name": "Ethan Garcia", "password": "Lm5!TrQxP7", "profile": "User", "city": "Phoenix", "hometown": "Atlanta"},
# {"full_name": "Fiona Davis", "password": "Zp2@MnQwR8", "profile": "Admin", "city": "Philadelphia", "hometown": "Portland"},
# {"full_name": "George Martinez", "password": "Yt6#BcXvN3", "profile": "Guest", "city": "San Antonio", "hometown": "Orlando"},
# {"full_name": "Hannah Lewis", "password": "Kj9$LpQwT1", "profile": "Moderator", "city": "San Diego", "hometown": "Baltimore"},
# {"full_name": "Ian Walker", "password": "Vb4@XnQmZ6", "profile": "User", "city": "Los Angeles", "hometown": "Denver"},
# {"full_name": "Julia Hall", "password": "Nc8!QwZrT5", "profile": "Admin", "city": "New York", "hometown": "Boston"},
# {"full_name": "Kevin Allen", "password": "Tr7#PwXqL2", "profile": "Guest", "city": "Columbus", "hometown": "Seattle"},
# {"full_name": "Laura Young", "password": "Op5@MnQzR9", "profile": "Moderator", "city": "Charlotte", "hometown": "Miami"},
# {"full_name": "Michael King", "password": "Sd3!XvQwT8", "profile": "User", "city": "Fort Worth", "hometown": "Detroit"},
# {"full_name": "Nina Scott", "password": "Jk6#LpQmZ4", "profile": "Admin", "city": "Austin", "hometown": "Portland"},
# {"full_name": "Oscar Green", "password": "Wq9@XnTrP2", "profile": "Guest", "city": "Jacksonville", "hometown": "Orlando"},
# {"full_name": "Paula Baker", "password": "Zt1!QwXrN7", "profile": "Moderator", "city": "San Jose", "hometown": "Cleveland"},
# {"full_name": "Quentin Adams", "password": "Yp8#MnQwT3", "profile": "User", "city": "Houston", "hometown": "Baltimore"},
# {"full_name": "Rachel Nelson", "password": "Kc2@XvQmZ9", "profile": "Admin", "city": "Chicago", "hometown": "Seattle"},
# {"full_name": "Sam Hill", "password": "Vn5!LpQwT6", "profile": "Guest", "city": "Dallas", "hometown": "Miami"},
# {"full_name": "Tina Ramirez", "password": "Op7#XqQwL1", "profile": "Moderator", "city": "Phoenix", "hometown": "Atlanta"},
# {"full_name": "Uma Campbell", "password": "Sd9@MnQzR4", "profile": "User", "city": "Philadelphia", "hometown": "Portland"},
# {"full_name": "Victor Mitchell", "password": "Jk3!XvQwT7", "profile": "Admin", "city": "San Antonio", "hometown": "Orlando"},
# {"full_name": "Wendy Roberts", "password": "Wq6#LpQmZ2", "profile": "Guest", "city": "San Diego", "hometown": "Baltimore"},
# {"full_name": "Xavier Carter", "password": "Zt8@XnQwT5", "profile": "Moderator", "city": "Los Angeles", "hometown": "Denver"},
# {"full_name": "Yara Phillips", "password": "Yp1!QwXrN9", "profile": "User", "city": "New York", "hometown": "Boston"},
# {"full_name": "Zane Evans", "password": "Kc4#MnQwT6", "profile": "Admin", "city": "Columbus", "hometown": "Seattle"},
# {"full_name": "Aaron Smith", "password": "Vn7@XvQmZ3", "profile": "Guest", "city": "Charlotte", "hometown": "Miami"},
# {"full_name": "Bella Johnson", "password": "Op9!LpQwT2", "profile": "Moderator", "city": "Fort Worth", "hometown": "Detroit"},
# {"full_name": "Carl Williams", "password": "Sd1#XqQwL8", "profile": "User", "city": "Austin", "hometown": "Portland"},
# {"full_name": "Dana Brown", "password": "Jk5@MnQzR7", "profile": "Admin", "city": "Jacksonville", "hometown": "Orlando"}
# ]
# app = FastAPI()

# # @app.get("/user/{items }")
# # def main(items):
# #     return "first assignment completed"

# # @app.get("/users/{items}")
# # def main(items):
# #     return{"items" :items}
    

# # @app.get("/post")
# # def main(post):
# #     return {"post" : post}



    
    
# @app.post("/create/user")
# def main(user: User):
#     return{"User" : user}

# @app.get("/")
# def main(skip: int = 0, limit: int = 3):
#     return {"users" : users[skip : skip + limit]}
    
    

    
# @app.get("/userStatus")
# def main(status :userStatus):
#     if status.online:
#         return "Online"
#     elif status.offline:
#         return "Offline"
#     elif status.notKnown:
#         return "Not Known"
#     else:
#         return "Death"


# if __name__ == "__main__":
#         main()


from fastapi import FastAPI,Depends,HTTPException,status
from sqlmodel import SQLModel,Session,Field,select,create_engine
from typing  import Annotated
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str | None

class Product(SQLModel,table=True):
    name: str = Field(index=True, primary_key=True)
    age: int  = Field(index=True)
    price:int = Field()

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

@app.post("/product")
def create_post (product:Product,session:SessionDep):
    session.add(product)
    session.commit()
    session.refresh(product)
    
    
@app.get("/product/{product_name}")
def get_product(product_name:str,session:SessionDep):
    data = session.get(Product,product_name)
    session.add(data)
    session.commit()
    session.refresh(data)
    return data 