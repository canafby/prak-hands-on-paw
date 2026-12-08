
"use client";

import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const BATAS_SKS = 23;

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [diambil, setDiambil] = useState([]);
  const [memuat, setMemuat] = useState(true);
  const [error, setError] = useState("");
  const [form, setForm] = useState({
    kode: "",
    nama: "",
    sks: "",
  });
  const [fieldErrors, setFieldErrors] = useState({});
  const [submitError, setSubmitError] = useState("");

  const totalSKS = diambil.reduce(
    (total, item) => total + item.sks,
    0
  );

  useEffect(() => {
    fetch("http://127.0.0.1:8000/matkul")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Gagal mengambil data mata kuliah");
        }
        return response.json();
      })
      .then((hasil) => {
        setMatkul(hasil.data);
        setMemuat(false);
      })
      .catch((error) => {
        setError(error.message);
        setMemuat(false);
      });
  }, []);

  function ambilMatkul(item) {
    if (diambil.some((m) => m.kode === item.kode)) {
      alert("Mata kuliah sudah diambil!");
      return;
    }

    if (totalSKS + item.sks > BATAS_SKS) {
      alert("Pengambilan melebihi batas 23 SKS!");
      return;
    }

    setDiambil([...diambil, item]);
  }

  async function tambahMatkul(event) {
    event.preventDefault();

    setFieldErrors({});
    setSubmitError("");

    try {
      const response = await fetch("http://127.0.0.1:8000/matkul", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          kode: form.kode,
          nama: form.nama,
          sks: Number(form.sks),
        }),
      });

      const hasil = await response.json();

      if (response.status === 422) {
        const errors = {};

        hasil.detail.forEach((item) => {
          const field = item.loc[item.loc.length - 1];
          errors[field] = item.msg;
        });

        setFieldErrors(errors);
        return;
      }

      if (!response.ok) {
        setSubmitError(
          typeof hasil.detail === "string"
            ? hasil.detail
            : "Gagal menambahkan mata kuliah"
        );
        return;
      }

      setMatkul((sebelumnya) => [...sebelumnya, hasil]);
      setForm({ kode: "", nama: "", sks: "" });
      setFieldErrors({});
      setSubmitError("");
    } catch (err) {
      setSubmitError("Tidak dapat terhubung ke server FastAPI");
    }
  }

  return (
    <main>
      <h1>Mata kuliah</h1>

      <h3>Total SKS: {totalSKS} / {BATAS_SKS}</h3>

      <h2>Daftar Mata Kuliah</h2>

      {memuat && <p>Memuat data mata kuliah...</p>}
      {error && <p role="alert">{error}</p>}

      {!memuat && !error &&
        matkul.map((item) => (
          <KartuMatkul
            key={item.kode}
            kode={item.kode}
            nama={item.nama}
            sks={item.sks}
            onAmbil={ambilMatkul}
          />
        ))}

      <h2>Tambah Mata Kuliah</h2>

      <form onSubmit={tambahMatkul}>
        <div>
          <label htmlFor="kode">Kode Mata Kuliah</label>
          <input
            id="kode"
            type="text"
            value={form.kode}
            onChange={(e) =>
              setForm({ ...form, kode: e.target.value })
            }
          />
          {fieldErrors.kode && (
            <p role="alert">{fieldErrors.kode}</p>
          )}
        </div>

        <div>
          <label htmlFor="nama">Nama Mata Kuliah</label>
          <input
            id="nama"
            type="text"
            value={form.nama}
            onChange={(e) =>
              setForm({ ...form, nama: e.target.value })
            }
          />
          {fieldErrors.nama && (
            <p role="alert">{fieldErrors.nama}</p>
          )}
        </div>

        <div>
          <label htmlFor="sks">Jumlah SKS</label>
          <input
            id="sks"
            type="number"
            value={form.sks}
            onChange={(e) =>
              setForm({ ...form, sks: e.target.value })
            }
          />
          {fieldErrors.sks && (
            <p role="alert">{fieldErrors.sks}</p>
          )}
        </div>

        <button type="submit">Tambah Mata Kuliah</button>

        {submitError && (
          <p role="alert">{submitError}</p>
        )}
      </form>
    </main>
  );
}
