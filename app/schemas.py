from pydantic import BaseModel



class User(BaseModel):
    id: int
    profession: str

    class Config:
        from_attributes = True