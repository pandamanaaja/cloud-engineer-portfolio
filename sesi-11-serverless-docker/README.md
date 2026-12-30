# Tugas Sesi 11 — Serverless & Container Management

Portofolio proyek **Cloud Engineer Bootcamp Batch 8 — Digital Skola** oleh **Pramadhita Arfiamanda**, mencakup dua bagian utama:

1. **Serverless Function** menggunakan AWS Lambda + API Gateway (HTTP API).
2. **Container Management** untuk aplikasi web ToDo berbasis Python & Flask menggunakan Docker dan Docker Compose.

## Struktur Proyek

```text
.
├── lambda_function.py   # Handler AWS Lambda (Python 3.12)
├── Dockerfile           # Konfigurasi build image aplikasi Flask ToDo
├── docker-compose.yml   # Orkestrasi container dengan custom network & volume
├── app.py               # Aplikasi web ToDo berbasis Flask (port 5000)
├── todos.json           # Penyimpanan data lokal JSON (bind-mount)
├── templates/           # Template HTML
├── static/              # Stylesheet CSS
└── .gitignore
```

## Bagian 1: Serverless Function (AWS Lambda + API Gateway)

- **Runtime:** Python 3.12 (`lambda_function.py`)
- **Trigger:** Amazon API Gateway (HTTP API)
- **Region:** `ap-southeast-3` (Jakarta)
- **Perilaku:** Menerima parameter `name` dari query string, JSON body, atau payload event langsung (nilai default `"World"` jika tidak diberikan) dan mengembalikan respons JSON.

Contoh pemanggilan endpoint (ganti `<api-id>` dengan API Gateway ID Anda):

```http
GET https://<api-id>.execute-api.ap-southeast-3.amazonaws.com/default/hello-skola-lambda?name=Pramadhita
```

Contoh respons JSON (`200 OK`):

```json
{
  "message": "Hello, Pramadhita!"
}
```

## Bagian 2: Container Management dengan Docker

- **Base image:** `python:3.10-slim`
- **Port internal aplikasi (`app.py`):** `5000` (tidak diubah)
- **Port mapping:** Host `7000` → Container `5000`
- **Custom network:** `skola-net` (driver `bridge`)
- **Volume mount:** `./todos.json:/app/todos.json` (data persisten)
- **Docker Hub image:** https://hub.docker.com/r/pandamanaaja/item-todo (`pandamanaaja/item-todo:latest`)

### Build, Push, dan Jalankan

```bash
# 1. Build image
docker build -t pandamanaaja/item-todo:latest .

# 2. Push image ke Docker Hub
docker push pandamanaaja/item-todo:latest

# 3. Jalankan dengan Docker Compose
docker compose up -d

# 4. Verifikasi container & network
docker ps --filter "name=pandamanaaja-todo-task"
docker network ls --filter "name=skola-net"
```

Akses aplikasi web ToDo melalui browser di `http://localhost:7000`.

> **Catatan teknis penamaan container:** Instruksi tugas mencontohkan format `yourusername/todo-task`, namun Docker tidak mengizinkan karakter `/` pada `container_name` (hanya `[a-zA-Z0-9_.-]`). Karena itu `container_name` disesuaikan menjadi `pandamanaaja-todo-task`.

## Referensi Source Code Awal

- https://github.com/maliqpotter/cloud-engineer-digital-skola/tree/sesi-11
