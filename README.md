# Retro-Gaming Vault (Gestor de Colección de Videojuegos)

Proyecto MVP para gestionar inventario de videojuegos físicos/digitales.

## 1. Estructura del Proyecto

```
retro-gaming-vault/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── tests/
│       └── test_games.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── package.json
└── README.md
```

## 2. Backend (FastAPI)

### Instalación

```bash
python -m pip install fastapi uvicorn sqlalchemy pydantic pytest pandas
```

### Carga de datos desde CSV

- Asegúrate de tener el archivo `csv/vgsales.csv`.
- Ejecuta:

```bash
python -m backend.load_vgsales
```

El script:
- lee el CSV (acepta encabezados en inglés o español: Name/Nombre, Platform/Plataforma, Year/Año, Genre/Género, Publisher)
- descarta Rank, NA_Sales, EU_Sales, JP_Sales, Other_Sales, Global_Sales
- guarda Name/Nombre → `name`, Platform/Plataforma → `platform`, Year/Año → `year`, Genre/Género → `genre`, Publisher → `publisher` en SQLite
- muestra `head()` de los datos con pandas

### Ejecución del API

```bash
npm run start
```

Visitar: `http://localhost:8000/docs` para Swagger UI.

### Endpoints implementados

- `POST /games/` - crea juego
- `GET /games/` - lista juegos
- `PUT /games/{id}` - actualiza juego
- `DELETE /games/{id}` - borra juego

## 3. Frontend

### Ejecutar

```bash
npm run frontend
``` 

Abrir `http://localhost:5500`.

### Funcionalidades

- Formulario agrega juego (Name, Platform, Year, Genre, Publisher)
- Galería muestra listado con los campos del CSV
- Se usa `fetch` (async/await) contra API en puerto 8000

## 4. Pruebas

```bash
# Opción en Windows PowerShell/Command Prompt
set PYTHONPATH=. && pytest -q

# Opción en Linux/macOS
PYTHONPATH=. pytest -q
```

Incluye validación de datos, campos obligatorios y valores inválidos.

> Si ves `ModuleNotFoundError: No module named 'backend'`, asegúrate de ejecutar el comando desde la raíz del proyecto (`gaming-vault/`) y de que exista `backend/__init__.py`.

## 5. Recomendaciones

- Colocar `frontend/index.html` con redireccionamiento a backend en caso de CORS 
- Pasar datos a modo persistente con SQLite
- Exportar colección de Postman desde `http://localhost:8000/docs` con ejemplos
