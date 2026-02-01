from pydantic import BaseModel

class CompanyCreate(BaseModel):
    name: str
    info: str
    address: str
    phone_number: str


class CompanyResponse(CompanyCreate):
    id: int

    class Config:
        from_attributes = True


class BuildingCreate(BaseModel):
    name: str
    address: str
    company_id: int
    image: str
    sertificate: str

class BuildingResponse(BuildingCreate):
    id: int

    class Config:
        from_attributes = True
