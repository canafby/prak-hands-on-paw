
"use client";
import { useState } from "react";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState(null);
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const [controller, setController] = useState(null);

  async function ringkas() {
    const abort = new AbortController();
    setController(abort);
    setMemuat(true);
    setGalat("");
    setHasil(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/ringkas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: abort.signal,
      });

      if (!response.ok) {
        throw new Error(
          response.status === 502
            ? "Layanan AI gagal memberikan ringkasan."
            : `Terjadi kesalahan (${response.status}). Periksa teks kamu.`
        );
      }

      const data = await response.json();
      setHasil(data);
    } catch (error) {
      if (error.name === "AbortError") {
        setGalat("Proses ringkasan dibatalkan.");
      } else {
        setGalat(error.message || "Tidak dapat terhubung ke server.");
      }
    } finally {
      setMemuat(false);
      setController(null);
    }
  }

  function batal() {
    controller?.abort();
  }

  return (
    <main style={{ maxWidth: 700, margin: "40px auto", padding: 20 }}>
      <h1>Ringkas Pengumuman</h1>
      <p>Masukkan teks yang ingin diringkas (50–4000 karakter).</p>

      <textarea
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        placeholder="Masukkan teks di sini..."
        rows={8}
        maxLength={4000}
        style={{ width: "100%", padding: 12 }}
      />

      <p>{teks.length}/4000 karakter</p>

      <button onClick={ringkas} disabled={memuat || teks.length < 50}>
        {memuat ? "Sedang meringkas..." : "Ringkas"}
      </button>

      {memuat && (
        <div>
          <p>AI sedang memproses teks. Mohon tunggu sekitar 10–30 detik.</p>
          <button onClick={batal}>Batalkan</button>
        </div>
      )}

      {galat && <p style={{ color: "red" }}>{galat}</p>}

      {hasil && (
        <section>
          <h2>Hasil Ringkasan</h2>
          <p><strong>Dibuat AI</strong></p>
          <label>Poin ringkasan (bisa diedit):</label>
          <textarea
            rows={5}
            value={hasil.poin.join("\n")}
            onChange={(e) =>
              setHasil({ ...hasil, poin: e.target.value.split("\n") })
            }
            style={{ width: "100%", padding: 12 }}
          />
          <p>Kategori: {hasil.kategori}</p>
        </section>
      )}
    </main>
  );
}
