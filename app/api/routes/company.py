from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.repositories.company_repository import CompanyRepository

from app.schemas.company import CompanyCreate

router = APIRouter()

repo = CompanyRepository()


@router.post("/companies")
def create_company(company: CompanyCreate, db: Session = Depends(get_db)):

    return repo.create(db, company.name, company.website)


@router.get("/companies")
def get_companies(db: Session = Depends(get_db)):

    return repo.get_all(db)
