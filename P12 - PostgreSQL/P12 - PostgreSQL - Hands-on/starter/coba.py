from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    baru = Matkul(
        kode="IF25-99998",
        nama="Pemrograman Web Lanjut",
        sks=3
    )
    db.add(baru)
    print("Data ditambahkan ke session, tetapi belum di-commit.")

with Session(engine) as db:
    hasil = db.scalar(
        select(Matkul).where(Matkul.kode == "IF25-99998")
    )

    if hasil is None:
        print("Data tidak ditemukan karena tidak tersimpan di database.")
    else:
        print("Data ditemukan:", hasil.nama)