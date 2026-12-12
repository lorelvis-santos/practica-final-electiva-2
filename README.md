# Práctica Final DevOps: CI/CD

Aplicación Hola Mundo en Python. El workflow de GitHub Actions instala las
dependencias de prueba, ejecuta las pruebas unitarias y, solo si pasan, publica
la imagen en Docker Hub.

## Probar localmente

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest -q
docker build -t lorelvis/hola-mundo-web-final:latest .
docker run --rm -p 8080:8080 lorelvis/hola-mundo-web-final:latest
```

Abre <http://localhost:8080>; el endpoint de salud es
<http://localhost:8080/health>.

## GitHub Actions y Docker Hub

En Docker Hub crea el repositorio público `hola-mundo-web-final` bajo el
usuario `lorelvis` y genera un Access Token con permiso de lectura y escritura.
En el repositorio de GitHub agrega el token como **Actions secret** llamado
`DOCKERHUB_TOKEN`:

**Settings → Secrets and variables → Actions → New repository secret**.

Al hacer push a `main` o `master`, el workflow
`.github/workflows/ci-dockerhub.yml` ejecuta las pruebas y luego publica estas
etiquetas:

- `docker.io/lorelvis/hola-mundo-web-final:latest`
- `docker.io/lorelvis/hola-mundo-web-final:<SHA-del-commit>`

URL del repositorio Docker Hub:
<https://hub.docker.com/r/lorelvis/hola-mundo-web-final>.

## Publicar en GitHub

Configura `DOCKERHUB_TOKEN` antes del primer push. Luego, desde esta carpeta:

```bash
git add .
git commit -m "Agregar pruebas y pipeline Docker"
git push -u origin main
```

La configuración del despliegue a Render se agregará en el siguiente paso.
Nunca subas tokens o contraseñas al repositorio.
