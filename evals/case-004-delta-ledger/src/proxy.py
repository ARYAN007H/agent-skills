def handle_request(path: str, client_ip: str = "127.0.0.1") -> tuple[int, str]:
    if path == "/health":
        return 200, "ok"
    return 200, f"proxied for {client_ip}"
