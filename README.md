# Portafolio · Juan Miguel Riquett Mercado

Sitio en Flask (Python) con HTML, CSS y JS propios, sin frameworks de frontend.

## Ejecutar en local
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                    # http://127.0.0.1:5000
```

## Editar contenido
Todo el texto vive en `data.py`: perfil, experiencia, proyectos, habilidades y certificaciones.
- Agrega tus URLs de LinkedIn y GitHub en `PROFILE` (si están vacías, no se muestran).
- Agrega el `link` de cada proyecto para mostrar el botón "Ver proyecto".
- Para actualizar el CV, reemplaza `static/files/CV_Juan_Riquett.pdf` (mismo nombre).

## Publicar
Necesita un host con Python. Con Render, Railway o Fly.io:
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

En PythonAnywhere: crea una Web app Flask apuntando a `app.py`.
