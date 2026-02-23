#!/usr/bin/env python3
import socket

host = input("Ziel-IP/Hostname: ").strip()
port = int(input("Port (z.B. 22 oder 80): ").strip())

timeout = 1.0
payload = b"HEAD / HTTP/1.0\r\nHost: x\r\n\r\n"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.settimeout(timeout)
    try:
        s.connect((host, port))

        # Manche Dienste senden sofort ein Banner (z.B. SSH).
        try:
            data = s.recv(1024)
            if data:
                print("\n--- Banner (sofort) ---")
                print(data.decode(errors="replace"))
        except socket.timeout:
            pass

        # Für HTTP schicken wir einen HEAD-Request, damit eine Antwort kommt.
        try:
            s.sendall(payload)
            data2 = s.recv(4096)
            if data2:
                print("\n--- Antwort (Request) ---")
                print(data2.decode(errors="replace"))
        except Exception:
            pass

    except Exception as e:
        print("Fehler:", e)