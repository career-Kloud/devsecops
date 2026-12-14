from pydantic import BaseModel, ConfigDict, Field

class PortfolioCreate(BaseModel):
    portfolio_id: str = Field(min_length=2, max_length=40, pattern=r"^[A-Za-z0-9_-]+$")
    name: str = Field(min_length=3, max_length=100)
    currency: str = Field(pattern=r"^(GBP|USD|EUR)$")

class PortfolioRead(PortfolioCreate):
    model_config = ConfigDict(from_attributes=True)
