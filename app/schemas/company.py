from pydantic import BaseModel


class CompanyCreate(BaseModel):
    name: str
    website: str


class CompanyResponse(BaseModel):
    id: int
    name: str
    website: str
    careers_url: str | None = None

    class Config:
        from_attributes = True
