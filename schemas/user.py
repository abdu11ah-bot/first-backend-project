from pydantic import BaseModel
from typing import Optional

class CreateUser(BaseModel):
    username: str
    email: str
    password: str
    role: Optional[str] = "user"
    
    
class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: Optional[str] = "user"
    
    class Config:
        orm_mode = True
        
