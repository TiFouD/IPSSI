import socket
import threading
from datetime import datetime

serveur = socket.create_server(("127.0.0.1", 6000))
print("Serveur en écoute sur 127.0.0.1:6000")
historique = []
utilisateurs = []
verrou = threading.Lock()


def heure():
    return datetime.now().strftime("%H:%M")


def envoyer_ligne(conn, texte):
    conn.sendall((texte + "\n").encode("utf-8"))


def ajouter_conversation(texte):
    with verrou:
        historique.append(texte)
    print(texte)


def gerer_client(conn, adresse):
    pseudo = None
    try:
        with conn:
            with conn.makefile("r", encoding="utf-8") as flux:
                while True:
                    envoyer_ligne(conn, "Choisissez un pseudo >")
                    pseudo = flux.readline()
                    if not pseudo:
                        return
                    pseudo = pseudo.rstrip("\r\n").strip()
                    if pseudo in utilisateurs:
                        envoyer_ligne(conn, "Le pseudo est déjà utilisé")
                        continue
                    if pseudo:
                        break
                    envoyer_ligne(conn, "Pseudo invalide")
                utilisateurs.append(pseudo)
                ajouter_conversation(f"*** {pseudo} s'est connecté(e)")
                envoyer_ligne(conn, f"Bienvenue {pseudo} !")

                while True:
                    envoyer_ligne(conn, "1 : écrire un message   2 : voir la conversation   3 : voir les utilisateurs connectés >")
                    choix = flux.readline()
                    if not choix:
                        break
                    choix = choix.rstrip("\r\n")

                    if choix == "1":
                        envoyer_ligne(conn, "Votre message >")
                        message = flux.readline()
                        if not message:
                            break
                        message = message.rstrip("\r\n").rstrip(" >")
                        if not message:
                            envoyer_ligne(conn, "Message vide")
                            continue
                        ajouter_conversation(f"[{heure()}] {pseudo} : {message}")
                        envoyer_ligne(conn, "Message envoyé.")
                    elif choix == "2":
                        envoyer_ligne(conn, "--- conversation ---")
                        with verrou:
                            copie = list(historique)
                        if copie:
                            for ligne in copie:
                                envoyer_ligne(conn, ligne)
                        else:
                            envoyer_ligne(conn, "(vide)")
                        envoyer_ligne(conn, "--- fin ---")
                    elif choix == "3":
                        envoyer_ligne(conn, "Voici les utilisateurs connectés :")
                        envoyer_ligne(conn, f"{utilisateurs}")
                    else:
                        envoyer_ligne(conn, "Choix invalide")
    finally:
        if pseudo:
            utilisateurs.remove(pseudo)
            ajouter_conversation(f"*** {pseudo} s'est déconnecté(e)")


while True:
    conn, adresse = serveur.accept()
    threading.Thread(target=gerer_client, args=(conn, adresse), daemon=True).start()
