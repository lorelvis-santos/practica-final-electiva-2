# Práctica 13: CI/CD con GitHub Actions, Docker Hub y Render

Esta práctica reutiliza la app Hola Mundo de la práctica anterior. Al hacer
push a `main` o `master`, GitHub Actions construye la imagen, publica `latest`
y el SHA del commit en Docker Hub y, si Render ya está configurado, despliega
esa imagen. También se puede iniciar desde **Actions → Build, publish and
deploy → Run workflow**.

## Probar la aplicación

```bash
docker build -t hola-mundo-web:1.0 .
docker run --rm -p 8080:8080 hola-mundo-web:1.0
```

Abre <http://localhost:8080>. Para comprobar el endpoint de salud, usa
<http://localhost:8080/health>.

## 1. Preparar Docker Hub

1. Crea el repositorio público `hola-mundo-web` en Docker Hub.
2. Crea un Access Token con permisos de lectura y escritura. No uses ni publiques
   tu contraseña.

## 2. Configurar GitHub

En el repositorio de GitHub abre **Settings → Secrets and variables → Actions**.

Agrega estas **variables**:

| Nombre | Valor |
| --- | --- |
| `DOCKERHUB_USERNAME` | Tu Docker ID |

Agrega este **secret**:

| Nombre | Valor |
| --- | --- |
| `DOCKERHUB_TOKEN` | El Access Token de Docker Hub |

Sube el workflow `.github/workflows/publish-and-deploy.yml` a la rama `main` o
`master`. El primer workflow publicará la imagen; el despliegue a Render se
omitirá hasta que configures `RENDER_SERVICE_ID`.

## 3. Crear el servicio en Render

Después de que la imagen aparezca en Docker Hub:

1. En Render, crea un servicio web seleccionando **Existing Image**.
2. Usa como imagen
   `docker.io/TU_DOCKER_ID/hola-mundo-web:latest` y realiza el primer deploy.
   El repositorio debe ser público para que Render pueda descargar la imagen
   sin credenciales adicionales.
3. Copia el ID del servicio, que normalmente comienza con `srv-`.
4. Crea una Render API key con permiso **Deploys: Run** para el servicio.

## 4. Configurar el despliegue automático

En **Settings → Secrets and variables → Actions** agrega:

| Tipo | Nombre | Valor |
| --- | --- | --- |
| Variable | `RENDER_SERVICE_ID` | ID del servicio Render (`srv-...`) |
| Secret | `RENDER_API_KEY` | Render API key |

En el siguiente push a `main` o `master`, Actions publicará la imagen y llamará
a la API de Render para desplegar exactamente el digest recién publicado.

## 5. Verificar y entregar

- En GitHub, revisa **Actions** y confirma que los jobs de publicación y
  despliegue terminaron correctamente.
- En Render, abre el servicio y copia su URL pública, por ejemplo
  `https://nombre-del-servicio.onrender.com`.
- Verifica la app abriendo esa URL y su ruta `/health`.

**No guardes API keys ni tokens en archivos del repositorio.** Deben permanecer
en GitHub Secrets. `RENDER_SERVICE_ID` no es una credencial y se guarda como
variable.
