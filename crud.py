import  shutil

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import UploadFile , HTTPException
from pathlib import Path

from models import *
from schemas import *
from database import MEDIA_DIR


async def create_company(company: CompanyCreate, db: AsyncSession) -> CompanyResponse:
    db_company = Company(**company.model_dump())
    db.add(db_company)
    await db.commit()
    await db.refresh(db_company)

    return CompanyResponse.model_validate(db_company)


async def reads_company(db: AsyncSession) -> list[CompanyResponse]:
    db_company = await db.execute(select(Company))

    return [CompanyResponse.model_validate(company) for company in db_company.scalars().all()]


async def create_building(building: BuildingCreate, db: AsyncSession, image: UploadFile = None, sertificate: UploadFile = None) -> BuildingResponse:
    if image:
        image_extension = image.filename.lower().split(".")[-1]
        if image_extension not in ["jpg", "jpeg", "png"]:
            raise HTTPException(status_code=400, detail="Rasm yuklang")

    if sertificate:
        sertificate_extension = sertificate.filename.lower().split(".")[-1]
        if sertificate_extension not in ["pdf"]:
            raise HTTPException(status_code=400, detail="pdf yuklang")

    db_building = Building(**building.model_dump())
    db.add(db_building)
    await db.commit()
    await db.refresh(db_building)

    if image:
        image_path = Path(MEDIA_DIR) / f"building_{db_building.id}_image.{image_extension}"
        with image_path.open("wb") as buffer:
            shutil.copyfileobj(image.file , buffer)
        db_building.image = str(image_path)

    if sertificate:
        sertificate_path = Path(MEDIA_DIR) / f"building_{db_building.id}_sertificate.{sertificate_extension}"
        with sertificate_path.open("wb") as buffer:
            shutil.copyfileobj(sertificate.file, buffer)
        db_building.sertificate = str(sertificate_path)

    await db.commit()
    await db.refresh(db_building)
    return BuildingResponse.model_validate(db_building)

async def reads_buildings(db: AsyncSession) -> list[BuildingResponse]:
    db_building = await db.execute(select(Building))
    return [BuildingResponse.model_validate(building) for building in db_building.scalars().all()]
