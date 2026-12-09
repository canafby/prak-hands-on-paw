
-- BAGIAN 1: BASIS DATA DAN POSTGRESQL
-- NIM: 124140153
-- Nama: Cania Febriyanti

-- Nomor 1
-- Database krs_124140153 sudah dibuat.
-- schema.sql dan seed.sql sudah dijalankan.

-- Nomor 2: Menambahkan mahasiswa
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140153', 'Cania Febriyanti');

-- Memasukkan tiga mata kuliah ke KRS semester 3
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
(4, 1, 3),
(4, 2, 3),
(4, 3, 3);

-- Nomor 3: Menampilkan KRS semester 3
SELECT
    mahasiswa.nim,
    mahasiswa.nama AS nama_mahasiswa,
    matkul.kode,
    matkul.nama AS nama_matkul,
    matkul.sks,
    krs.semester
FROM krs
JOIN mahasiswa ON krs.mahasiswa_id = mahasiswa.id
JOIN matkul ON krs.matkul_id = matkul.id
WHERE mahasiswa.nim = '124140153'
AND krs.semester = 3;

-- Nomor 4: Menghitung total SKS lebih dari 6
SELECT
    mahasiswa.nim,
    mahasiswa.nama,
    SUM(matkul.sks) AS total_sks
FROM krs
JOIN mahasiswa ON krs.mahasiswa_id = mahasiswa.id
JOIN matkul ON krs.matkul_id = matkul.id
GROUP BY mahasiswa.id, mahasiswa.nim, mahasiswa.nama
HAVING SUM(matkul.sks) > 6;
