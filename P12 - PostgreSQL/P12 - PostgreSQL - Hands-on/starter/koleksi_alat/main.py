from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, String, Integer, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))
Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class Kategori(Base):
    __tablename__ = "kategori"
    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(100), unique=True)
    items = relationship("Item", back_populates="kategori")

class Item(Base):
    __tablename__ = "item"
    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(150))
    kodeAlat: Mapped[str] = mapped_column(String(30), unique=True)
    jumlah: Mapped[int] = mapped_column(Integer)
    kondisi: Mapped[str] = mapped_column(String(50))
    kategori_id: Mapped[int] = mapped_column(ForeignKey("kategori.id"))
    kategori = relationship("Kategori", back_populates="items")

Base.metadata.create_all(engine)

app = FastAPI(title="API Koleksi Alat")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ItemInput(BaseModel):
    judul: str
    kategori: str
    kodeAlat: str
    jumlah: int
    kondisi: str

def hasil(item):
    return {
        "id": str(item.id),
        "judul": item.judul,
        "kategori": item.kategori.nama,
        "kodeAlat": item.kodeAlat,
        "jumlah": item.jumlah,
        "kondisi": item.kondisi
    }

@app.get("/items")
def daftar_item():
    with Session() as db:
        return [hasil(i) for i in db.query(Item).all()]

@app.post("/items")
def tambah_item(data: ItemInput):
    with Session() as db:
        if db.query(Item).filter_by(kodeAlat=data.kodeAlat).first():
            raise HTTPException(400, "Kode alat sudah digunakan")
        kategori = db.query(Kategori).filter_by(nama=data.kategori).first()
        if not kategori:
            kategori = Kategori(nama=data.kategori)
            db.add(kategori)
            db.flush()
        item = Item(**data.model_dump(exclude={"kategori"}), kategori=kategori)
        db.add(item)
        db.commit()
        db.refresh(item)
        return hasil(item)

@app.put("/items/{item_id}")
def ubah_item(item_id: int, data: ItemInput):
    with Session() as db:
        item = db.get(Item, item_id)
        if not item:
            raise HTTPException(404, "Item tidak ditemukan")
        kategori = db.query(Kategori).filter_by(nama=data.kategori).first()
        if not kategori:
            kategori = Kategori(nama=data.kategori)
            db.add(kategori)
            db.flush()
        for key, value in data.model_dump(exclude={"kategori"}).items():
            setattr(item, key, value)
        item.kategori = kategori
        db.commit()
        db.refresh(item)
        return hasil(item)

@app.delete("/items/{item_id}")
def hapus_item(item_id: int):
    with Session() as db:
        item = db.get(Item, item_id)
        if not item:
            raise HTTPException(404, "Item tidak ditemukan")
        db.delete(item)
        db.commit()
        return {"pesan": "Item berhasil dihapus"}
