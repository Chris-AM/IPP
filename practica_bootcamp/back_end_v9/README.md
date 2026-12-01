# Back End Development and APIs (v9) — proyectos de certificación

Cinco laboratorios integrados de FreeCodeCamp, validados en local contra las pruebas
reales del curso (45/45) con Node 24.

| Carpeta | Laboratorio FCC | Puerto | Pruebas |
|---|---|---|---|
| `prime_number_checker_module/` | Build a Prime Number Checker Module | — | 6 |
| `personal_profile_app/` | Build a Personal Profile App | 3000 | 9 |
| `timestamp_microservice/` | Build a Timestamp Microservice | 8000 | 7 |
| `chat_app/` | Build a Chat App | 3001 | 6 |
| `family_movie_watchlist_api/` | Build a Family Movie Watchlist API | 3000 | 17 |

## Réplica en GitHub Codespaces (entrega oficial)

1. En la página del laboratorio en FCC: **Generate User Token** → **Copy User Token**.
2. **Start the project** → se crea un Codespace sobre `freeCodeCamp/back-end-development-and-apis`
   (un solo Codespace sirve para los cinco laboratorios).
3. `Cmd+Shift+P` → `freeCodeCamp: Run Course` → en el Simple Browser elegir el laboratorio.
   La primera vez pide el user token: pegarlo.
4. Copiar el contenido de la carpeta correspondiente de este repo dentro de la carpeta
   `build-a-<nombre>/` del Codespace (respetar la estructura de archivos).
5. En la terminal del Codespace, dentro de la carpeta del laboratorio: `npm install` y `npm start`
   (el módulo prime no tiene servidor ni dependencias).
6. **Run Tests** en el Simple Browser. Con todas las pruebas en verde, la extensión notifica a FCC.
7. En la página del laboratorio en FCC: pegar la URL pública de la carpeta en este repo y
   **I've completed this challenge**.

## Notas por proyecto

- **timestamp_microservice**: las fechas sin zona horaria (`05 October 2011`) se interpretan con la
  zona del sistema. Las pruebas esperan UTC; el Codespace corre en UTC. En local usar `TZ=UTC npm start`.
- **family_movie_watchlist_api**: el servidor exige `JWT_SECRET`. El archivo `.env` no se versiona;
  en el Codespace agregar una línea `JWT_SECRET=<valor largo y aleatorio>` junto a `PORT=3000`.
  Las pruebas escriben en `data/watchlists.json`; restaurar la semilla antes de commitear.
- **chat_app** y **timestamp_microservice** incluyen el front-end provisto por FCC sin cambios.
