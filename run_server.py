import os
import sys
import socket
import webbrowser
import threading
import time
import urllib.request

# Ensure backend directory is in sys.path
backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backend")
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

import uvicorn
from udp_discovery import start_discovery_beacon, get_local_ip

def is_server_already_running(port=8000):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/server-info", timeout=1.5) as r:
            return r.status == 200
    except Exception:
        return False

def can_bind_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind(("0.0.0.0", port))
        return True
    except OSError:
        return False
    finally:
        s.close()

def open_browser(port=8000):
    time.sleep(1.5)
    print(f"\n[+] Launching Police Command Web Dashboard: http://127.0.0.1:{port}/dashboard")
    print(f"[+] Launching Tourist Mobile App:         http://127.0.0.1:{port}/app")
    webbrowser.open(f"http://127.0.0.1:{port}/dashboard")

if __name__ == "__main__":
    os.chdir(backend_dir)
    port = 8000
    local_ip = get_local_ip()

    # Check if an existing instance is already running cleanly (avoids WinError 10013 / 10048)
    if is_server_already_running(port):
        print("=" * 75)
        print("   SMART TOURIST SAFETY SYSTEM IS ALREADY RUNNING!")
        print(f"   Police Console: http://127.0.0.1:{port}/dashboard")
        print(f"   Mobile URL:     http://{local_ip}:{port}")
        print("=" * 75)
        webbrowser.open(f"http://127.0.0.1:{port}/dashboard")
        sys.exit(0)

    # If port 8000 is blocked by another Windows service/exclusion, pick 8080 cleanly
    if not can_bind_port(port):
        print(f"[!] Port {port} is busy or restricted by Windows. Trying fallback port 8080...")
        port = 8080

    # 1. Start UDP Zero-Config Auto-Discovery Beacon
    start_discovery_beacon(http_port=port, udp_port=8001)

    print("=" * 75)
    print("   SMART TOURIST SAFETY MONITORING & INCIDENT RESPONSE SYSTEM")
    print("   JSPM University Pune - Final Year B.Tech CSE Project")
    print("=" * 75)
    print(f"[*] LAPTOP WI-FI IP DETECTED: http://{local_ip}:{port}")
    print("=" * 75)
    print(f"-> 1. Police CAD Command Console:  http://127.0.0.1:{port}/dashboard")
    print(f"-> 2. Tourist Mobile Client App:    http://127.0.0.1:{port}/app")
    print(f"-> 3. Interactive Swagger REST API: http://127.0.0.1:{port}/docs")
    print(f"-> 4. Mobile App Wi-Fi URL:        http://{local_ip}:{port}")
    print("=" * 75)
    print("[*] MOBILE APP ZERO-CONFIG AUTO-DISCOVERY: ACTIVE")
    print("[*] Any Android phone on the same Wi-Fi will connect automatically!")
    print("=" * 75)

    threading.Thread(target=open_browser, args=(port,), daemon=True).start()
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
