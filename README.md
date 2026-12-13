# TIEMPO HONDO · Créditos y fuentes

Web estática de créditos de los documentales de TIEMPO HONDO, pensada para GitHub Pages.

**Es un repositorio independiente.** No contiene nada del repositorio privado `CANAL_ENGINE`: solo los créditos públicos (atribuciones, licencias y referencias científicas). Sin analítica, sin cookies y sin recursos externos.

## Estructura
| Ruta | Qué es |
|---|---|
| `datos/epNNN.json` | Datos de un documental (se exportan desde el proyecto) |
| `generar.py` | Genera `index.html` y `epNNN/index.html` desde los JSON |
| `estilo.css` | Estilo común (claro y oscuro automáticos) |
| `.nojekyll` | Para que GitHub Pages sirva los archivos tal cual |

## Añadir un documental
1. Exportar sus créditos a `datos/epNNN.json` con el mismo formato que `datos/ep001.json`.
2. `python3 generar.py`
3. Revisar las páginas en local (abrir `index.html`).
4. Commit.

## Publicar en GitHub Pages (requiere vuestra autorización; lo hacéis vosotros)
1. En GitHub, crear un repositorio **público** nuevo (por ejemplo `creditos`) en la cuenta del canal. GitHub Pages gratuito necesita repositorio público.
2. Subir este repositorio:
   `git remote add origin https://github.com/CUENTA/creditos.git` y `git push -u origin main`
3. En el repositorio: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`**.
4. La dirección será `https://CUENTA.github.io/creditos/ep001/`. Ponerla en la descripción del vídeo.

Antes de publicar, comprobad que el nombre de la cuenta de GitHub es el que queréis mostrar: aparece en la dirección.
