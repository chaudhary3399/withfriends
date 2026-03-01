from pydantic import BaseModel

class ContactCreate(BaseModel):
    name: str
    mobile_number: str

class ContactResponse(BaseModel):
    id: int
    name: str
    mobile_number: str

    class Config:
        orm_mode = True