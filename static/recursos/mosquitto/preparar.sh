#!/bin/sh
# Crea la autoridad de certificación, el certificado del broker y el fichero de claves.
# Las claves se piden por teclado: no se escriben en ningún fichero del repositorio.
set -e
cd "$(dirname "$0")/config"
mkdir -p certs
openssl req -x509 -newkey rsa:2048 -nodes -keyout certs/ca.key -out certs/ca.crt -days 365 -subj "/CN=CA BiciTuria"
openssl req -newkey rsa:2048 -nodes -keyout certs/broker.key -out certs/broker.csr -subj "/CN=localhost"
printf "subjectAltName=DNS:localhost,IP:127.0.0.1\n" > certs/ext.cnf
openssl x509 -req -in certs/broker.csr -CA certs/ca.crt -CAkey certs/ca.key -CAcreateserial \
  -out certs/broker.crt -days 365 -extfile certs/ext.cnf
for u in sensores recolector; do
  docker run --rm -it -v "$PWD":/c eclipse-mosquitto:2 sh -c "touch /c/claves && mosquitto_passwd /c/claves $u"
done
# El broker se ejecuta con el usuario mosquitto (uid 1883) dentro del contenedor
sudo chown -R 1883:1883 .
sudo chmod 700 claves
echo "Listo. Arranca con: docker compose up -d"
