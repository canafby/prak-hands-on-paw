
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


class MatkulIn(BaseModel):
    kode: str = Field(min_length=1)
    nama: str = Field(min_length=1)
    sks: int = Field(gt=0)

class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int = 8):
    hasil = DATA

    if sks is not None:
        hasil = [matkul for matkul in hasil if matkul["sks"] == sks]

    hasil = [matkul for matkul in hasil if matkul["sks"] <= batas]

    return {"data": hasil}

@app.get("/matkul/{kode}")
def cari_matkul(kode: str):
    for matkul in DATA:
        if matkul["kode"] == kode:
            return matkul
    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")


@app.post("/matkul", status_code=201)
def tambah_matkul(matkul: MatkulIn):
    if any(item["kode"] == matkul.kode for item in DATA):
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    DATA.append(matkul.model_dump())
    return matkul


@app.put("/matkul/{kode}", status_code=204)
def ubah_matkul(kode: str, matkul: MatkulIn):
    for index, item in enumerate(DATA):
        if item["kode"] == kode:
            DATA[index] = matkul.model_dump()
            return Response(status_code=204)
    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for index, item in enumerate(DATA):
        if item["kode"] == kode:
            DATA.pop(index)
            return Response(status_code=204)
    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}