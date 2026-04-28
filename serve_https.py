import http.server
import ssl
import os

# Configuration
PORT = 8000
CERT_FILE = "cert.pem"
KEY_FILE = "key.pem"

# Vérification de la présence du certificat
if not (os.path.exists(CERT_FILE) and os.path.exists(KEY_FILE)):
    raise FileNotFoundError(
        f"Fichiers {CERT_FILE} et/ou {KEY_FILE} introuvables.\n"
        "Générez-les avec OpenSSL et placez-les dans le même dossier que ce script."
    )

# Création du serveur
handler = http.server.SimpleHTTPRequestHandler
httpd = http.server.HTTPServer(("0.0.0.0", PORT), handler)

# Contexte SSL moderne
ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ssl_context.load_cert_chain(certfile=CERT_FILE, keyfile=KEY_FILE)
httpd.socket = ssl_context.wrap_socket(httpd.socket, server_side=True)

print(f"Serveur HTTPS en ligne sur https://localhost:{PORT}")
print("Appuyez sur Ctrl+C pour arrêter.")
httpd.serve_forever()
