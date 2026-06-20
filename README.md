# flask-sysinfo 🐳

A Flask app that exposes live container system info — OS, CPU, memory, network interfaces, environment variables, and process details — via an HTML dashboard and a JSON API.

Built for Docker learning.

---

## Project Structure

```
flask-sysinfo/
├── app.py              # Flask app — 3 routes: /, /info, /health
├── requirements.txt    # flask + psutil
├── Dockerfile
├── .dockerignore
└── templates/
    └── index.html      # Dashboard (polls /info every 5s)
```

---

## Commands

### Build the image
```bash
docker build -t flask-sysinfo .
```

### Run the container
```bash
docker run -p 5000:5000 flask-sysinfo
```

### Run with a custom env var (watch it appear in the dashboard)
```bash
docker run -p 5000:5000 -e MY_NAME=Siddhesh -e ENV=production flask-sysinfo
```

### Run detached (background)
```bash
docker run -d -p 5000:5000 --name sysinfo flask-sysinfo
```

### Check logs
```bash
docker logs sysinfo
```

### Stop and remove
```bash
docker stop sysinfo && docker rm sysinfo
```

---

## Endpoints

| Route     | Description                          |
|-----------|--------------------------------------|
| `/`       | HTML dashboard — live, auto-refreshes |
| `/info`   | Raw JSON — all system info           |
| `/health` | Health check — `{"status": "ok"}`   |

---

## What to observe

- **Hostname** on the dashboard = your container ID
- Pass `-e` flags and watch env vars appear live
- Run two containers on different ports — notice different hostnames
- Use `docker stats` in another terminal to see resource usage
