from app.repositories.company_repository import CompanyRepository


class CompanyService:

    def __init__(self):

        self.repo = CompanyRepository()
