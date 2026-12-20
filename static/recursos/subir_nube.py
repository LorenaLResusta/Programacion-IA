"""Sube las lecturas guardadas por el recolector a un almacenamiento de objetos S3,
un fichero JSONL comprimido por día: bicituria/ocupacion/fecha=AAAA-MM-DD/lecturas.jsonl.gz

Las credenciales NO van en el código: boto3 las lee de las variables de entorno o de
~/.aws/credentials (en AWS Academy, cópialas de «AWS Details» del Learner Lab).
Uso: python3 subir_nube.py --cubo NOMBRE [--bd lecturas.db] [--endpoint URL]
     (--endpoint sirve para probar con un S3 local, como moto o MinIO)
"""
import argparse, gzip, io, json, sqlite3
import boto3

ap = argparse.ArgumentParser()
ap.add_argument("--cubo", required=True)
ap.add_argument("--bd", default="lecturas.db")
ap.add_argument("--endpoint")
ap.add_argument("--region", default="us-east-1")
a = ap.parse_args()

s3 = boto3.client("s3", region_name=a.region, endpoint_url=a.endpoint)
bd = sqlite3.connect(a.bd)
dias = [d for (d,) in bd.execute("SELECT DISTINCT substr(ts, 1, 10) FROM lectura ORDER BY 1")]
for dia in dias:
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb") as gz:
        for est, ts, bicis, anclajes, bateria in bd.execute(
                "SELECT * FROM lectura WHERE ts LIKE ? ORDER BY ts, estacion", (dia + "%",)):
            fila = {"estacion": est, "ts": ts, "bicis": bicis, "anclajes": anclajes, "bateria_sensor": bateria}
            gz.write((json.dumps(fila) + "\n").encode())
    clave = f"bicituria/ocupacion/fecha={dia}/lecturas.jsonl.gz"
    s3.put_object(Bucket=a.cubo, Key=clave, Body=buf.getvalue(), ServerSideEncryption="AES256")
    print(f"s3://{a.cubo}/{clave}  {len(buf.getvalue())} bytes")
