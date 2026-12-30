# Cloud Engineer Portfolio — Digital Skola

Kumpulan proyek dan praktik Cloud Engineering oleh **Pramadhita Arfiamanda** (**Cloud Engineer Bootcamp Batch 8 — Digital Skola**).

## Daftar Proyek

| Folder | Proyek | Topik Utama |
| --- | --- | --- |
| [`mini-project-1-rds-mysql/`](mini-project-1-rds-mysql/) | **Mini Project 1: Database in the Cloud** | Amazon RDS MySQL, hak akses least-privilege, `schema.sql`, automated backup & restore runbook, serta cleanup resource |
| [`sesi-11-serverless-docker/`](sesi-11-serverless-docker/) | **Tugas Sesi 11: Serverless & Container Management** | AWS Lambda (Python 3.12) + API Gateway HTTP API, Docker (`python:3.10-slim`), Docker Hub ([`pandamanaaja/item-todo:latest`](https://hub.docker.com/r/pandamanaaja/item-todo)), dan Docker Compose (network `skola-net`, volume `todos.json`, port `7000:5000`) |

## Struktur Repository

```text
cloud-engineer-portfolio/
├── mini-project-1-rds-mysql/
│   ├── README.md
│   ├── backup-runbook.md
│   └── schema.sql
├── sesi-11-serverless-docker/
│   ├── README.md
│   ├── lambda_function.py
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── app.py
│   ├── todos.json
│   ├── templates/
│   └── static/
├── .gitignore
└── README.md
```

## Keamanan & Sanitasi

Semua kredensial, password, AWS Account ID, IP pribadi, dan endpoint aktif sengaja disanitasi atau menggunakan placeholder (`YOUR_*` / `<api-id>`). Dokumen PDF laporan dan screenshot tidak disimpan di repository publik ini.
