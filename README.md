# Cloud Engineer Portfolio — Digital Skola

![AWS](https://img.shields.io/badge/AWS-Cloud-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)
![Amazon RDS](https://img.shields.io/badge/Amazon_RDS-MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![AWS Lambda](https://img.shields.io/badge/AWS_Lambda-Serverless-FF9900?style=flat-square&logo=awslambda&logoColor=white)
![API Gateway](https://img.shields.io/badge/API_Gateway-HTTP_API-8C4FFF?style=flat-square&logo=amazonapigateway&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED?style=flat-square&logo=docker&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker_Compose-v3.8-2496ED?style=flat-square&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-000000?style=flat-square&logo=flask&logoColor=white)

Kumpulan proyek, arsitektur, dan dokumentasi praktik **Cloud Engineering** oleh **Pramadhita Arfiamanda** sebagai bagian dari **Cloud Engineer Bootcamp Batch 8 — Digital Skola**.

Repository ini dirancang sebagai portofolio terpusat yang bersih, mudah ditinjau oleh mentor maupun *recruiter*, dan bebas dari kredensial atau data sensitif.

---

## Daftar Isi

- [Ringkasan & Peta Kompetensi](#ringkasan--peta-kompetensi)
- [Daftar Proyek](#daftar-proyek)
- [Detail Proyek & Diagram Arsitektur](#detail-proyek--diagram-arsitektur)
  - [1. Mini Project 1 — Database in the Cloud](#1-mini-project-1--database-in-the-cloud)
  - [2. Tugas Sesi 11 — Serverless & Container Management](#2-tugas-sesi-11--serverless--container-management)
- [Struktur Repository](#struktur-repository)
- [Prinsip Keamanan & Cost Hygiene](#prinsip-keamanan--cost-hygiene)
- [Roadmap Portofolio](#roadmap-portofolio)

---

## Ringkasan & Peta Kompetensi

| Domain Cloud | Teknologi / Layanan | Implementasi di Repository |
| --- | --- | --- |
| **Managed Database** | Amazon RDS (MySQL Community), SQL, VPC & Security Group | Provisioning instance Free Tier, skema `db_miniproject`, akses *least privilege* (`app_user`), serta runbook *automated backup & restore test* |
| **Serverless Architecture** | AWS Lambda (Python 3.12), Amazon API Gateway (HTTP API) | Fungsi HTTP *stateless* (`hello-skola-lambda`) di region `ap-southeast-3` dengan respons JSON dinamis berbasis parameter `name` |
| **Containerization & Orchestration** | Docker, Docker Hub, Docker Compose (v3.8), Python Flask | Dockerisasi aplikasi web ToDo (`python:3.10-slim`), publikasi image ke Docker Hub, custom bridge network `skola-net`, dan bind-mount `todos.json` |
| **Security & Cost Hygiene** | AWS Secrets Manager, `.gitignore`, AWS Budgets | Sanitasi konfigurasi (`YOUR_*` / `<api-id>`), pemblokiran file sensitif/artefak lokal, pembatasan TCP 3306, serta prosedur *resource cleanup* |

---

## Daftar Proyek

| Proyek | Folder | Ringkasan Deliverable | Image / Registry | Status |
| --- | --- | --- | --- | --- |
| **Mini Project 1: Database in the Cloud** | [`mini-project-1-rds-mysql/`](mini-project-1-rds-mysql/) | Dokumentasi praktik Amazon RDS MySQL, `schema.sql`, dan `backup-runbook.md` | — | Selesai |
| **Tugas Sesi 11: Serverless & Container Management** | [`sesi-11-serverless-docker/`](sesi-11-serverless-docker/) | `lambda_function.py`, `Dockerfile`, `docker-compose.yml`, aplikasi Flask ToDo | [`pandamanaaja/item-todo:latest`](https://hub.docker.com/r/pandamanaaja/item-todo) | Selesai |

---

## Detail Proyek & Diagram Arsitektur

### 1. Mini Project 1 — Database in the Cloud

Folder: [`mini-project-1-rds-mysql/`](mini-project-1-rds-mysql/)

Praktik pengelolaan database relasional terkelola menggunakan **Amazon RDS MySQL** mulai dari provisioning jaringan, inisialisasi skema, pembatasan hak akses aplikasi, pencadangan otomatis, pengujian pemulihan (*restore test*), hingga *cleanup* resource.

```mermaid
flowchart LR
    Admin["Admin / CloudShell (TLS TCP 3306)"] --> SG["Security Group (Restricted IP)"]
    SG --> RDS["Amazon RDS MySQL (db_miniproject)"]
    Secrets["AWS Secrets Manager"] -. "Kredensial app_user" .-> RDS
    RDS --> Backup["Automated Backup"]
    Backup --> Restore["Restore Test (Isolated Instance)"]
```

**Highlight Implementasi:**
- Database aplikasi `db_miniproject` dengan tabel `karyawan` berisi 3 baris data uji (`schema.sql`).
- Prinsip *least privilege*: `app_user` hanya diberi akses ke `db_miniproject.*`, sementara kredensial dikelola di luar source control melalui AWS Secrets Manager.
- Pembatasan jaringan: akses TCP port `3306` dibatasi pada IP admin atau Security Group aplikasi di dalam VPC khusus.
- Runbook backup & pemulihan: memastikan titik pemulihan aktif, prosedur *restore test* ke instance terpisah, dan *cleanup* resource setelah verifikasi.

**Berkas Terkait:**
- [`mini-project-1-rds-mysql/README.md`](mini-project-1-rds-mysql/README.md) — panduan konfigurasi & daftar placeholder
- [`mini-project-1-rds-mysql/schema.sql`](mini-project-1-rds-mysql/schema.sql) — pembuatan database, tabel, data uji, dan hak akses `app_user`
- [`mini-project-1-rds-mysql/backup-runbook.md`](mini-project-1-rds-mysql/backup-runbook.md) — runbook *automated backup*, verifikasi restore, dan cleanup

---

### 2. Tugas Sesi 11 — Serverless & Container Management

Folder: [`sesi-11-serverless-docker/`](sesi-11-serverless-docker/)

Implementasi dua pola komputasi cloud modern: **Serverless Function** berbasis event menggunakan AWS Lambda + API Gateway, serta **Container Management** untuk aplikasi web ToDo berbasis Python & Flask menggunakan Docker dan Docker Compose.

```mermaid
flowchart LR
    subgraph Serverless["1. Serverless Function (AWS)"]
        Client["HTTP Client"] --> APIGW["API Gateway (HTTP API)"]
        APIGW --> Lambda["AWS Lambda (hello-skola-lambda, Python 3.12)"]
        Lambda --> JSON["JSON Response"]
    end

    subgraph Container["2. Container Management (Docker)"]
        Browser["Browser (localhost:7000)"] --> Net["Bridge Network (skola-net)"]
        Net --> App["Container pandamanaaja-todo-task (Flask :5000)"]
        App <--> Vol["Volume Mount (./todos.json:/app/todos.json)"]
    end
```

**Highlight Implementasi:**
- **AWS Lambda (`lambda_function.py`):** Runtime Python 3.12 di region `ap-southeast-3` (Jakarta) dengan trigger API Gateway (HTTP API). Mendukung parameter `name` dari *query string*, *JSON body*, maupun payload event langsung (nilai default `"World"`).
- **Dockerfile:** Base image `python:3.10-slim`, working directory `/app`, instalasi `flask`, `EXPOSE 5000` (port internal `app.py` tidak diubah).
- **Docker Hub Registry:** Image publik tersedia di [`pandamanaaja/item-todo:latest`](https://hub.docker.com/r/pandamanaaja/item-todo).
- **Docker Compose (`docker-compose.yml`):** Versi `3.8`, service `todo`, custom bridge network `skola-net`, port mapping `7000:5000`, dan bind-mount `./todos.json:/app/todos.json` agar data tetap persisten saat container dibuat ulang.
- **Catatan penamaan container:** Docker tidak mengizinkan karakter `/` pada `container_name` (hanya `[a-zA-Z0-9_.-]`), sehingga disesuaikan menjadi `pandamanaaja-todo-task`.

**Contoh Pemanggilan Endpoint Lambda (Placeholder):**

```http
GET https://<api-id>.execute-api.ap-southeast-3.amazonaws.com/default/hello-skola-lambda?name=Pramadhita
```

```json
{
  "message": "Hello, Pramadhita!"
}
```

**Quick Start (Docker Compose):**

```bash
# Clone repository & masuk ke folder proyek Sesi 11
git clone https://github.com/pandamanaaja/cloud-engineer-portfolio.git
cd cloud-engineer-portfolio/sesi-11-serverless-docker

# Jalankan aplikasi menggunakan image publik dari Docker Hub
docker compose up -d

# Verifikasi container dan custom network
docker ps --filter "name=pandamanaaja-todo-task"
docker network ls --filter "name=skola-net"
```

Setelah berjalan, buka aplikasi web ToDo di `http://localhost:7000`.

> Referensi source code awal aplikasi Flask ToDo: [`maliqpotter/cloud-engineer-digital-skola`](https://github.com/maliqpotter/cloud-engineer-digital-skola/tree/sesi-11)

---

## Struktur Repository

```text
cloud-engineer-portfolio/
├── mini-project-1-rds-mysql/
│   ├── README.md              # Panduan lab Amazon RDS MySQL & tabel placeholder
│   ├── backup-runbook.md      # Runbook automated backup, restore test, dan cleanup
│   └── schema.sql             # SQL schema db_miniproject, tabel karyawan, & app_user
├── sesi-11-serverless-docker/
│   ├── README.md              # Dokumentasi teknis Tugas Sesi 11
│   ├── lambda_function.py     # Handler AWS Lambda (Python 3.12)
│   ├── Dockerfile             # Build image aplikasi Flask ToDo (python:3.10-slim)
│   ├── docker-compose.yml     # Orkestrasi service todo, skola-net, & volume todos.json
│   ├── app.py                 # Aplikasi web Flask ToDo (port 5000)
│   ├── todos.json             # Data lokal JSON untuk bind-mount persisten
│   ├── templates/
│   │   └── index.html         # Antarmuka HTML aplikasi ToDo
│   └── static/
│       └── style.css          # Stylesheet aplikasi ToDo
├── .gitignore                 # Blokir .env, .pdf, .rar, .zip, gambar, & cache Python
└── README.md                  # Dokumentasi utama portofolio cloud
```

---

## Prinsip Keamanan & Cost Hygiene

- **Sanitasi Kredensial & Endpoint:** Semua nilai sensitif (password, AWS Account ID, nama user IAM, IP publik pribadi, dan API Gateway URL aktif) sengaja tidak disimpan di repository ini dan diganti placeholder (`YOUR_*` atau `<api-id>`).
- **Manajemen Secret:** Gunakan **AWS Secrets Manager** atau layanan secret store lainnya untuk menyimpan kredensial database dan API key di luar source control.
- **Proteksi Repository (`.gitignore`):** File `.env`, `.env.*`, laporan `.pdf`, arsip `.rar`/`.zip`, screenshot `.png`/`.jpg`, serta cache Python (`__pycache__/`) diblokir secara otomatis agar tidak ikut ter-commit.
- **Kebersihan Biaya Cloud (*Cost Hygiene*):** Hapus instance RDS lab dan snapshot sementara setelah verifikasi selesai. Untuk resource *serverless* (Lambda & HTTP API), manfaatkan *throttling* serta **AWS Budgets (Zero-Spend Budget)** untuk memantau potensi biaya tak terduga.

---

## Roadmap Portofolio

- [x] **Mini Project 1** — Database in the Cloud (Amazon RDS MySQL, backup & restore runbook)
- [x] **Tugas Sesi 11** — Serverless (AWS Lambda + API Gateway) & Container Management (Docker & Docker Compose)
- [ ] **Infrastructure as Code (IaC)** — Provisioning cloud menggunakan Terraform / AWS CloudFormation
- [ ] **CI/CD Pipeline** — Otomasi build, test, dan push Docker image menggunakan GitHub Actions
- [ ] **Container Orchestration** — Deployment workload menggunakan Amazon ECS / Kubernetes
- [ ] **Observability & Monitoring** — Dashboard metrik, alarm, dan log terpusat (CloudWatch / Prometheus & Grafana)
