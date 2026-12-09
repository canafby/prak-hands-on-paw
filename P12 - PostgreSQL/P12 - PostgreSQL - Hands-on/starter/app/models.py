from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Matkul(Base):
    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    kode: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(String(100), nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(String(255), nullable=True)