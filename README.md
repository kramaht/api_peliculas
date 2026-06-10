# 🎬 API REST - Gestión de Películas

API REST desarrollada con **Python + Flask + SQLAlchemy** y base de datos **SQLite**.

---

## 🚀 Instalación y ejecución

```bash
# 1. Clonar / descargar el proyecto
# 2. Crear entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar la aplicación
python app.py
```

La API estará disponible en: `http://localhost:5000`  
La base de datos `peliculas.db` se crea automáticamente en el proyecto.

---

## 📋 Endpoints

| Método | URL                   | Descripción               |
|--------|-----------------------|---------------------------|
| GET    | /peliculas            | Listar todas las películas |
| GET    | /peliculas/\<id\>     | Obtener una película       |
| POST   | /peliculas            | Crear nueva película       |
| PUT    | /peliculas/\<id\>     | Actualizar película completa |
| PATCH  | /peliculas/\<id\>     | Actualizar campos parciales |
| DELETE | /peliculas/\<id\>     | Eliminar una película      |

---

## 🧪 Ejemplos de uso

### Crear película (POST)
```http
POST /peliculas
Content-Type: application/json

{
  "titulo": "Inception",
  "genero": "Ciencia ficción",
  "calificacion": 8.8
}
```

### Listar todas (GET)
```http
GET /peliculas
```

### Obtener una (GET)
```http
GET /peliculas/1
```

### Actualizar completa (PUT)
```http
PUT /peliculas/1
Content-Type: application/json

{
  "titulo": "Inception",
  "genero": "Thriller",
  "calificacion": 9.0
}
```

### Actualizar parcial (PATCH)
```http
PATCH /peliculas/1
Content-Type: application/json

{
  "calificacion": 9.5
}
```

### Eliminar (DELETE)
```http
DELETE /peliculas/1
```

---

## 📁 Estructura del proyecto

```
peliculas_api/
├── app.py            ← Aplicación principal
├── requirements.txt  ← Dependencias
├── peliculas.db      ← Base de datos SQLite (se genera al ejecutar)
└── README.md
```

---

## ✅ Validaciones

- Todos los campos (`titulo`, `genero`, `calificacion`) son obligatorios al crear/actualizar.
- La `calificacion` debe ser un número entre **0 y 10**.
- Se devuelven mensajes de error claros con código HTTP apropiado.
