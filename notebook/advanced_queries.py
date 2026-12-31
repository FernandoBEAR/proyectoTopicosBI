# notebook/advanced_queries.py
from connect import db
libros = db.libros

# $and implícito
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)

# $or
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)

# $not
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)

# $nor
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}] } ):
    print(doc)


# Consultas en arrays y documentos embebidos
# Usan los datos de data/sample_data.json: ejecutar antes load_sample_data.py
def mostrar(descripcion, cursor):
    print('\n' + descripcion)
    for doc in cursor:
        print(' -', doc['titulo'], doc['anio'])


# $all — contiene todas las categorías dadas
mostrar('$all (novela e historia):', libros.find({'categorias': {'$all': ['novela', 'historia']}}))

# $size — arrays con longitud exacta
mostrar('$size (2 categorías):', libros.find({'categorias': {'$size': 2}}))

# $elemMatch — un mismo elemento del array cumple todas las condiciones
mostrar('$elemMatch (juan puntuó con 4 o más):',
        libros.find({'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}}))

# Documentos embebidos — campo dentro del subdocumento 'editor'
mostrar('editor.nombre (Santillana):', libros.find({'editor.nombre': 'Santillana'}))

# Expresiones regulares — títulos que empiezan con "La"
mostrar('$regex (empieza con La):', libros.find({'titulo': {'$regex': '^La', '$options': 'i'}}))

# Ordenar por año descendente, saltar 2 y limitar a 5
mostrar('sort + skip(2) + limit(5):', libros.find().sort('anio', -1).skip(2).limit(5))

# Contar documentos
count = libros.count_documents({'anio': {'$gte': 1900}})
print('\nCantidad de libros desde 1900:', count)
