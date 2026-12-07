import socket

with socket.create_connection(("127.0.0.1", 6000)) as client:
    with client.makefile("r", encoding="utf-8") as flux:
        while True:
            ligne = flux.readline()
            if not ligne:
                break

            if ligne.rstrip("\r\n").endswith(" >"):
                print(ligne.rstrip("\r\n"), end="")
                try:
                    reponse = input()
                except (EOFError, KeyboardInterrupt):
                    break
                client.sendall((reponse + "\n").encode("utf-8"))
            else:
                print(ligne, end="")
