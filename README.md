# Práctica Final DevOps: CI/CD

Aplicación Hola Mundo en Python. El workflow de GitHub Actions instala las
dependencias de prueba, ejecuta las pruebas unitarias y, solo si pasan, publica
la imagen en Docker Hub y despliega ese digest en Render.

## Probar localmente

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest -q
docker build -t lorelvis/hola-mundo-web-final:latest .
docker run --rm -p 8080:8080 lorelvis/hola-mundo-web-final:latest
```

Abre <http://localhost:8080>; el endpoint de salud es
<http://localhost:8080/health>.

## GitHub Actions, Docker Hub y Render

En Docker Hub crea el repositorio público `hola-mundo-web-final` bajo el
usuario `lorelvis` y genera un Access Token con permiso de lectura y escritura.
En GitHub agrega estos valores en **Settings → Secrets and variables → Actions**:

| Tipo | Nombre | Valor |
| --- | --- | --- |
| Secret | `DOCKERHUB_TOKEN` | Access Token de Docker Hub |
| Secret | `RENDER_API_KEY` | Render API key con permiso **Deploys: Run** |
| Variable o secret | `RENDER_SERVICE_ID` | ID del servicio Render (`srv-...`) |

Al hacer push a `main` o `master`, el workflow
`.github/workflows/ci-dockerhub.yml` ejecuta las pruebas, publica estas etiquetas
y pide a Render que despliegue la imagen por digest:

- `docker.io/lorelvis/hola-mundo-web-final:latest`
- `docker.io/lorelvis/hola-mundo-web-final:<SHA-del-commit>`

URL del repositorio Docker Hub:
<https://hub.docker.com/r/lorelvis/hola-mundo-web-final>.

El servicio de Render debe existir como **Web Service → Existing Image**,
usando `docker.io/lorelvis/hola-mundo-web-final:latest`. El repositorio de
Docker Hub debe ser público para que Render pueda descargarlo sin credenciales
adicionales.

## Publicar en GitHub

Configura `DOCKERHUB_TOKEN` antes del primer push. Luego, desde esta carpeta:

```bash
git add .
git commit -m "Agregar pruebas y pipeline Docker"
git push -u origin main
```

Al terminar el despliegue, copia la URL pública `https://<servicio>.onrender.com`
para la entrega. Nunca subas tokens o contraseñas al repositorio.
