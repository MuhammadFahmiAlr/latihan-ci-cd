# Latihan CI/CD - Standarisasi Coding Minggu 12

## Deskripsi

Repository ini berisi hasil praktikum Minggu 12 mata kuliah Standarisasi Coding tentang automasi CI/CD pada proyek Python menggunakan pre-commit hook, Ruff, Black, Pytest, dan GitHub Actions.

## Cara Menjalankan Pemeriksaan Lokal

```bash
ruff check .
black --check .
pytest --cov=. --cov-fail-under=80
```

## Pipeline CI

Workflow di `.github/workflows/ci.yml` berjalan otomatis pada setiap `push` dan `pull_request` ke branch `main`. Tahapan yang dijalankan meliputi instalasi dependensi, linting dengan Ruff, pengecekan format dengan Black, dan pengujian unit dengan Pytest beserta laporan coverage XML.

## Coverage

Batas minimum *code coverage* pada pipeline ditetapkan sebesar **80%** (`--cov-fail-under=80`). Jika cakupan pengujian di bawah 80%, status check di GitHub Actions akan otomatis gagal.

## Identitas

- Nama: Muhammad Fahmi Al Rosyid
- NIM: E41250491
- Golongan: B
- Program Studi: Teknik Informatika, Politeknik Negeri Jember
