from pydantic import BaseModel

class UserSchema(BaseModel):
    name : str
    username : str
    password : str
    email : str

# Public user data; leaves out the password hash so it's never returned
class UserResponseSchema(BaseModel):
    name : str
    username : str
    email : str
    id : int

class LoginSchema(BaseModel):
    username : str
    password : str