
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)


class MatkulCreate(BaseModel):
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


@app.get("/matkul")
def get_matkul(db: Session = Depends(get_db)):
    data = db.scalars(
        select(Matkul).order_by(Matkul.nama)
    ).all()

    return data


@app.post("/matkul", status_code=201)
def tambah_matkul(
    data: MatkulCreate,
    db: Session = Depends(get_db)
):
    sudah_ada = db.scalar(
        select(Matkul).where(Matkul.kode == data.kode)
    )

    if sudah_ada:
        raise HTTPException(
            status_code=409,
            detail="Kode mata kuliah sudah digunakan"
        )

    matkul_baru = Matkul(
        kode=data.kode,
        nama=data.nama,
        sks=data.sks,
        deskripsi=data.deskripsi
    )

    db.add(matkul_baru)
    db.commit()
    db.refresh(matkul_baru)

    return matkul_baru
