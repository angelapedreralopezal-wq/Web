# Backend Tienda de Ropa con IA

Este es el backend para una tienda de ropa con búsqueda de prendas por similitud visual usando IA (CLIP via Hugging Face).

## Instalación

1. Clona o descarga el proyecto.
2. Crea un entorno virtual: `python -m venv venv`
3. Activa el entorno: `source venv/bin/activate` (Linux/Mac) o `venv\Scripts\activate` (Windows)
4. Instala dependencias: `pip install -r requirements.txt`
5. Configura la API key de Hugging Face en `.env`: `HUGGINGFACE_API_KEY=tu_clave_aqui`
6. Ejecuta: `python app.py`

## Endpoints

### Productos
- `GET /products` - Listado con filtros opcionales: ?category=tops&color=Blanco&price_min=10&price_max=50
- `GET /products/<id>` - Detalle de producto
- `POST /products` - Añadir producto (JSON: name, description, sizes[], colors[], price, image_url, category)

### Búsqueda
- `POST /search/similar` - Búsqueda por similitud (JSON: product_id o image)
- `GET /search/filter` - Filtro general (igual que /products)

### Outfits
- `POST /outfits/suggest` - Sugerir outfits (JSON: product_id)

### Carrito
- `POST /cart` - Añadir al carrito (JSON: session_id, product_id, quantity)
- `GET /cart/<session_id>` - Obtener carrito
- `DELETE /cart/<session_id>/<product_id>` - Eliminar producto

## Notas
- Los embeddings se calculan al añadir productos con image_url.
- Para búsqueda, solo productos con embeddings son considerados.
- Base de datos: SQLite en data/products.db
- CORS habilitado para frontend local.