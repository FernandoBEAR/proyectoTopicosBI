# TopicosBI - Proyecto MongoDB

Laboratorio 6 de Tópicos de BI: conexión, operaciones CRUD, consultas avanzadas, índices y agregaciones con Python (pymongo) sobre una base de datos MongoDB local llamada `biblioteca27`.

## Requisitos

- Python 3
- MongoDB en `localhost:27017`
- Git

## Pasos rápidos (Windows PowerShell)

1. Clonar el repositorio:

```powershell
git clone https://github.com/FernandoBEAR/proyectoTopicosBI.git
cd proyectoTopicosBI
```

2. Crear y activar el entorno virtual:

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

3. Instalar las dependencias:

```powershell
pip install -r requirements.txt
```

4. Crear el archivo `.env` a partir del ejemplo:

```powershell
Copy-Item .env.example .env
```

5. Probar la conexión:

```powershell
python notebook/connect.py
```

6. Insertar los datos (una sola vez, porque cada ejecución agrega otros 23 libros):

```powershell
python notebook/inserts.py
```

7. Cargar los datos de ejemplo (se puede repetir sin duplicarlos):

```powershell
python notebook/load_sample_data.py
```

## Contenido de `notebook/`

| Archivo | Qué hace |
|---|---|
| `connect.py` | Conecta con MongoDB y lista las colecciones |
| `inserts.py` | Inserta 23 libros con `insert_one` e `insert_many` |
| `reads.py` | Consultas básicas y filtros |
| `updates.py` | `update_one`, `update_many`, `replace_one` y `bulk_write` |
| `deletes.py` | `delete_one` y `delete_many`; **al final vacía la colección** |
| `load_sample_data.py` | Carga los 6 libros y 5 editores de `data/sample_data.json` |
| `advanced_queries.py` | Operadores lógicos, arrays, documentos embebidos, expresiones regulares, ordenamiento y conteo |
| `indexes_and_perf.py` | Creación y eliminación de índices |
| `aggregation_examples.py` | Agregaciones con `$group`, `$unwind` y `$lookup` |
| `tutorial_mongodb.ipynb` | Recorrido completo con tablas y gráficos en pandas |

Después de `deletes.py` hay que repetir los pasos 6 y 7 para que las consultas avanzadas, las agregaciones y el tutorial tengan datos.

## Jenkins

El `Jenkinsfile` define un pipeline para Jenkins en Windows: descarga el repositorio, instala las dependencias y prueba la conexión con MongoDB. La variable `PYTHON` del archivo contiene la ruta de Python del equipo; hay que cambiarla si está instalado en otra carpeta.

## Evidencias

La carpeta `jenkins file/` contiene las capturas de las ejecuciones en Jenkins y de los scripts.
