import os
import webbrowser
from pathlib import Path
from threading import Thread
from time import monotonic, sleep
from urllib.error import URLError
from urllib.request import urlopen

import flet as ft
import uvicorn
from flet.utils.network import get_free_tcp_port

from frontend.interface import build_page


def main(page: ft.Page):
    build_page(page)


def open_when_ready(url: str) -> None:
    print(f"TechStore: {url}", flush=True)
    deadline = monotonic() + 15
    while monotonic() < deadline:
        try:
            with urlopen(url, timeout=1):
                break
        except (URLError, TimeoutError):
            sleep(0.2)
    else:
        print("TechStore no respondió a tiempo. Revisa los mensajes de la terminal.", flush=True)
        return

    if not webbrowser.open(url, new=2):
        print(f"Abre esta dirección en tu navegador: {url}", flush=True)


if __name__ == "__main__":
    host = os.getenv("FLET_SERVER_IP") or "127.0.0.1"
    port = int(os.getenv("FLET_SERVER_PORT") or 0) or get_free_tcp_port()
    url_host = "127.0.0.1" if host == "0.0.0.0" else host
    app = ft.run(
        main,
        assets_dir=str(Path(__file__).resolve().parent / "assets"),
        export_asgi_app=True,
    )
    Thread(target=open_when_ready, args=(f"http://{url_host}:{port}/",), daemon=True).start()
    uvicorn.run(app, host=host, port=port, ws="websockets-sansio")
