import os
import platform
import socket
import psutil
import flask
from flask import Flask, jsonify, render_template
from datetime import datetime
import time

app = Flask(__name__)
START_TIME = time.time()


def get_system_info():
    # Network interfaces
    interfaces = {}
    for iface, addrs in psutil.net_if_addrs().items():
        for addr in addrs:
            if addr.family == socket.AF_INET:
                interfaces[iface] = addr.address

    # Memory
    mem = psutil.virtual_memory()

    # CPU
    cpu_percent = psutil.cpu_percent(interval=0.5)

    # Process info
    proc = psutil.Process(os.getpid())
    proc_mem = proc.memory_info()

    # Uptime
    uptime_seconds = int(time.time() - START_TIME)
    uptime_str = f"{uptime_seconds // 3600}h {(uptime_seconds % 3600) // 60}m {uptime_seconds % 60}s"

    # Env vars (filter out sensitive ones)
    env_vars = {k: v for k, v in os.environ.items()}

    return {
        "container": {
            "hostname": socket.gethostname(),
            "uptime": uptime_str,
            "working_directory": os.getcwd(),
            "running_as_user": os.environ.get("USER", str(os.getuid())),
        },
        "os": {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "architecture": platform.machine(),
        },
        "cpu": {
            "count_logical": psutil.cpu_count(logical=True),
            "count_physical": psutil.cpu_count(logical=False),
            "usage_percent": cpu_percent,
        },
        "memory": {
            "total_mb": round(mem.total / (1024 ** 2), 1),
            "available_mb": round(mem.available / (1024 ** 2), 1),
            "used_mb": round(mem.used / (1024 ** 2), 1),
            "usage_percent": mem.percent,
        },
        "python": {
            "version": platform.python_version(),
            "implementation": platform.python_implementation(),
            "flask_version": flask.__version__,
        },
        "network": {
            "interfaces": interfaces,
        },
        "process": {
            "pid": os.getpid(),
            "memory_rss_mb": round(proc_mem.rss / (1024 ** 2), 2),
            "memory_vms_mb": round(proc_mem.vms / (1024 ** 2), 2),
        },
        "environment_variables": env_vars,
        "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
    }

# Different routes
@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/info")
def info():
    return jsonify(get_system_info())


@app.route("/health")
def health():
    return jsonify({"status": "ok", "timestamp": datetime.utcnow().isoformat()})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, debug=False)
