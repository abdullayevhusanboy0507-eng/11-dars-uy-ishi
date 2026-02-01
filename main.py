import uvicorn
import crud

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import FastAPI, Depends, Form, UploadFile
from fastapi.staticfiles import StaticFiles

from database import Base, engine, get_db, MEDIA_DIR
from schemas import  *

app = FastAPI()
app.mount(f"/{MEDIA_DIR}", StaticFiles(directory="media"), name= "media")

async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def startup_event():
    await init_db()

@app.post("/company", response_model=CompanyResponse)
async def create_company_end(company: CompanyResponse, db: AsyncSession = Depends(get_db)):
    return await crud.create_company(company, db)

@app.get("/company",response_model=list[CompanyResponse])
async def reads(db:AsyncSession = Depends(get_db)):
    return await crud.reads_company(db)

@app.post("/building", response_model=BuildingResponse)
async def  create_building_end(
        name:str = Form(...), address: str = Form(...),
        company_id: int = Form(...), image: UploadFile = None, sertificate: UploadFile = None,
        db: AsyncSession = Depends(get_db)):
    building = BuildingCreate(name=name, address=address, company_id=company_id)
    return await crud.create_building(building, db, image, sertificate)

@app.get("/building",response_model=list[BuildingResponse])
async def reads(db:AsyncSession = Depends(get_db)):
    return await crud.reads_buildings(db)


if __name__ == "__main__":
    uvicorn.run(app)