# notebook/load_sample_data.py
# Carga data/sample_data.json en las colecciones 'editores' y 'libros'
import json
from pathlib import Path

from connect import db

ARCHIVO = Path(__file__).resolve().parent.parent / 'data' / 'sample_data.json'

with open(ARCHIVO, encoding='utf-8') as f:
    datos = json.load(f)

for coleccion, documentos in datos.items():
    # Quitar solo estos mismos ejemplos, para poder ejecutar el script varias veces sin duplicarlos
    ids = [doc['_id'] for doc in documentos]
    db[coleccion].delete_many({'_id': {'$in': ids}})
    res = db[coleccion].insert_many(documentos)
    print(f'{coleccion}: {len(res.inserted_ids)} documentos cargados')
