# Documentación y Trazabilidad — Guía 3.4.2 (OCY1102)

Proyecto de ejemplo para la *Actividad Documentación* de la asignatura
**Ciberseguridad en desarrollo (OCY1102)**, Experiencia de Aprendizaje 3.

**Estudiante:** Martina Norambuena

## Objetivo

Integrar la generación de documentación y su trazabilidad dentro de un pipeline
de CI/CD usando **Jenkins**, **Git** y **Doxygen**. La documentación nace de los
comentarios del código (`app.py` y `tests/test_app.py`) y se publica
automáticamente en el repositorio en cada ejecución del pipeline.

## Estructura

| Archivo | Descripción |
|---|---|
| `app.py` | Servicio Flask con comentarios Doxygen (`@file`, `@brief`, `@param`, `@return`). |
| `tests/test_app.py` | Seis pruebas unitarias ejecutadas con pytest. |
| `Doxyfile` | Configuración de Doxygen: HTML, log de advertencias y código fuente. |
| `Dockerfile` | Imagen `python:3.13-slim` que expone la app en el puerto 5000. |
| `Jenkinsfile` | Pipeline declarativo con las cinco etapas exigidas. |
| `docs/html/` | Documentación generada (se versiona automáticamente). |
| `notificacion_build.txt` | Resumen de la ejecución usado como notificación/artefacto. |

## Pipeline en Jenkins

```
Build → Test → Generate Documentation → Version Control → Deploy
```

1. **Build:** compila `app.py` (`py_compile`) y construye la imagen Docker.
2. **Test:** ejecuta `pytest -v` y guarda `reports/test-results.xml`.
3. **Generate Documentation:** ejecuta `doxygen Doxyfile` y valida `docs/html/index.html`.
4. **Version Control:** hace commit y push de la documentación generada a GitHub
   usando la credencial `github-doc-342` almacenada en Jenkins.
5. **Deploy:** levanta el contenedor en `http://localhost:5001` y verifica
   `/health` y `/saludo?nombre=Martina`.

En la sección `post` se archivan los artefactos y se emite la notificación del
resultado del build.

## Ejecución local

```bash
python3 -m pytest -v tests/
doxygen Doxyfile
python3 app.py
```

> Proyecto académico de laboratorio. Sin fines de producción.
