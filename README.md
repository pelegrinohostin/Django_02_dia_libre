# Django_02_dia_libre

Proyecto web modular con **Django 6.1.3** y **Python 3.14**, plantilla **Bethany**, idioma `es` y zona horaria `America/Montevideo`.

## Stack base
- Python 3.14 y Django 6.1.3
- Base de datos local: SQLite (`db.sqlite3`)
- Configuracion principal: `core/settings.py` y `core/urls.py`
- Apps: `apps.pages`, `apps.portfolio`, `apps.services`

## Reglas del proyecto
1. Mantener vistas, rutas y plantillas separadas por app (`pages`, `portfolio`, `services`) y parciales en `templates/partials/`.
2. Conservar el comentario de ruta relativa en la primera linea cuando corresponda.
3. Respetar `.gitignore` para excluir `venv/`, `__pycache__/`, `*.sqlite3`, estaticos recolectados y secretos.
4. Usar SSH con `~/.ssh/id_ed25519_pelegrino` hacia `git@github.com:pelegrinohostin/Django_02_dia_libre.git`.
5. Validar con `python manage.py check` y migraciones antes de cerrar cambios.

## Uso local
- Activar entorno: `source venv/bin/activate`
- Revisar y migrar: `python manage.py check && python manage.py migrate`
- Servidor: `python manage.py runserver`
