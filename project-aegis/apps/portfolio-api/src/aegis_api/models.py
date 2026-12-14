from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from .db import Base

class PortfolioRecord(Base):
    __tablename__ = "portfolios"
    portfolio_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
