from sqlalchemy.orm import Session
from app.models.company import Company


class CompanyRepository:

    def create(self, db: Session, name: str, website: str):

        company = Company(name=name, website=website)

        db.add(company)
        db.commit()
        db.refresh(company)

        return company

    def get_all(self, db: Session):

        return db.query(Company).all()

    def get_by_website(self, db: Session, website: str):

        return db.query(Company).filter(Company.website == website).first()
