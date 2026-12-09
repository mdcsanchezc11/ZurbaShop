# Estado actual — ZurbarShop (ZS-05: validación funcional completa)

Microfase **ZS-05** cerrada en local. La validación se ejecutó sobre SQLite aislada (`data/zs05-*`), con migraciones aplicadas en la comprobación HTTP y directorios temporales retirados al terminar. La SQLite de trabajo solo se consultó en modo lectura: siguen las cinco cuentas (`admin` activo con `must_change_password=0`; `grupo1`…`grupo4` activos con `must_change_password=1`) y 0 sesiones. No se han usado, impreso ni registrado contraseñas en esta fase, y no se ha tocado Neon.

Comprobaciones de ZS-05: suite `python -m pytest -q` sobre base y adjuntos aislados (**24 passed, 2 skipped, 1 warning**); `alembic upgrade head` en una SQLite aislada hasta `0008_force_password_change`; `/` respondió 200 y `/health` devolvió `{"status": "ok"}` sin información sensible. Se corrigieron duplicidades de `PROJECT_CANONICAL_CONTEXT.md`: estados de fase no repetidos, entrega centralizada en `SALIDA_PROMPT.md`, una sola descripción del estado demo y roles coherentes con `admin`. Sin commit ni push; la siguiente fase no se inicia.

## Registro anterior — ZS-04: cuentas iniciales y cambio obligatorio

Microfase **ZS-04** cerrada en local sobre la SQLite de trabajo `data/taller_abierto.db`. Aplicadas `0007_admin_role` y la nueva `0008_force_password_change` mediante `alembic upgrade head`; `alembic_version` queda en `0008_force_password_change`. El esquema de `users` incorpora `must_change_password`; la copia de seguridad de ZS-03 y las migraciones se conservan. No se ha tocado Neon.

Se crearon cinco cuentas activas: `admin` (rol `ADMIN`) y `grupo1`, `grupo2`, `grupo3`, `grupo4` (rol `STUDENT`). Las contraseñas se solicitaron de forma privada y se almacenaron solo como hashes PBKDF2; los cuatro grupos comparten una contraseña provisional y tienen `must_change_password=1`, mientras que `admin` no la exige. No se registraron contraseñas en Git ni en `SALIDA_PROMPT.md`.

El primer acceso obliga a cambiar la contraseña: `/entrar` redirige a los grupos a `/panel/clave`; `/panel` y `/panel/cuentas` responden 403 hasta el cambio; `change_own_password` limpia el indicador y revoca la sesión. Verificado en local: `admin` entra a `/panel` y gestiona cuentas; los cuatro grupos llegan al formulario de cambio y no gestionan cuentas; una contraseña incorrecta devuelve 401; `allowed_new_roles` solo permite a `ADMIN` crear `teacher` y `student`, y a `STUDENT` ningún rol.

Comprobaciones de ZS-04: `python -m pytest -q` (**24 passed, 2 skipped, 1 warning**); `/` y `/health` responden 200 con `{"status": "ok"}`; `git diff --check` sin errores. Las sesiones creadas durante la verificación se retiraron. Sin commit ni push; **ZS-05** queda pendiente de autorización. El resultado se entrega en `SALIDA_PROMPT.md`.

## Registro anterior — ZS-03: limpieza de datos locales

Microfase **ZS-03** cerrada en local sobre la SQLite de trabajo `data/taller_abierto.db` (`DATABASE_URL=sqlite:///./data/taller_abierto.db`). Se confirmó que es SQLite local y que no estaba en uso: apertura exclusiva correcta, sin procesos `uvicorn`/`alembic`/app ni archivos `-wal`, `-shm` o `-journal`. No se ha conectado, migrado ni modificado Neon.

Se creó la copia de seguridad `data/copia-zs03-20261127-121015.db` con `sqlite3.backup`; integridad `ok` y recuentos idénticos a los previos a la limpieza. La base de trabajo ya estaba vacía al iniciar la fase; la copia histórica `data/copia-antes-zs03-20261127-1116.db` (15 cuentas, 5 productos, 5 encargos, 14 mensajes y 5 sesiones) se conserva sin cambios. Se ejecutaron `DELETE` idempotentes, en orden seguro para claves foráneas, sobre `login_sessions`, `recovery_tokens`, `order_reads`, `attachments`, `photo_consents`, `messages`, `orders`, `products` y `users`. Tras la limpieza hay 0 filas en esas nueve tablas; se conservan el esquema, las migraciones y `alembic_version` en `0006_order_reads`. No se crearon cuentas.

La carga automática de demostración queda impedida: `app/main.py` no invoca seeds en el arranque, `scripts/start_render.sh` solo aplica migraciones y arranca Uvicorn, y `python -m app.seed` no escribe salvo `--demo` explícito. Se ajustaron `README.md` y `docs/despliegue-opcion.md` para reflejarlo.

Comprobaciones de ZS-03: `python -m pytest -q` con el entorno virtual (**24 passed, 2 skipped, 1 warning**); `alembic upgrade head` en una SQLite aislada hasta `0007_admin_role` con 0 usuarios (base de verificación retirada); `python -m app.seed` sin `--demo` dejó 0 filas; `/` respondió 200 con marca `ZurbarShop` y `/health` devolvió `{"status": "ok"}` con la base vacía; `git diff --check` sin errores y `node --check app/static/notifications.js` correcto. No se han creado secretos ni bases versionables, no se hizo commit ni push. **ZS-03 queda cerrada**; **ZS-04** sigue pendiente de autorización. El resultado final se registra en `SALIDA_PROMPT.md`, archivo que se usará para entregar cada intervención posterior.

## Registro anterior — ZS-02: adaptación de artesanos a grupos

Microfase **ZS-02** implementada en local. Se han sustituido las referencias visibles a artesanos, artesanas y creadores por **grupos** en navegación/pie (`Conoce a los grupos`), portada, catálogo, listado de grupos (`/creadores`), fichas de producto, formulario de figura personalizada, acceso, paneles (`Grupo`), tarjetas y detalle/asignación de encargos, gestión de cuentas (`accounts.html`) y mensajes de `accounts_service.py`, `import_products.py`, `provision.py` y `seed.py`. Se mantienen intactos el diseño, `cartel.jpg`, las rutas existentes, los roles internos (`visitor`, `student`, `teacher`, `admin`), permisos, autenticación, esquema de base de datos, migraciones y datos reales o de ejemplo, así como los cambios previos ajenos a esta microfase.

Comprobaciones de ZS-02 en local: suite `pytest` completa en SQLite aislada (**23 correctas, 2 omitidas y 1 advertencia** — `23 passed, 2 skipped, 1 warning`, omitiendo los dos casos de PostgreSQL sin URL explícita), con aserciones actualizadas en `tests/test_photo_form_regression.py`, `tests/test_photos.py`, `tests/test_import_products.py` y `tests/test_catalog.py`; comprobación de rutas públicas y privadas en base aislada sin restos de textos visibles de `artesano/a` o `creador` (salvo los datos seed de ejemplo conservados sin modificar); `git diff --check` sin errores. No se ha modificado Neon, no se ha desplegado y no se ha realizado commit ni push. En su momento quedó pendiente la validación visual de Paco y Nadiuska antes de iniciar ZS-03.

## Registro anterior — ZS-01: cambio de identidad a ZurbarShop

Etapa **ZurbarShop** iniciada en local con la microfase **ZS-01** (cerrada localmente en el commit `fc01519`, etiqueta anotada `zurbarshop-zs01`). Se ha sustituido `Taller Abierto` por `ZurbarShop` en todos los textos visibles de la aplicación: `app_name` por defecto en `app/config.py`, wordmark (`Zurbar<span>Shop</span>`) y pie de página en `app/templates/base.html`, plantilla `.env.example` y `.env` local. Se mantienen intactos el diseño, `cartel.jpg`, las funcionalidades existentes, los roles internos (`visitor`, `student`, `teacher`, `admin`), permisos, autenticación, esquema, migraciones y datos, sin nuevas dependencias.

Comprobaciones de ZS-01 en local: `alembic upgrade head` y `app.seed` sobre SQLite aislada completados; suite de pruebas en SQLite aislada (**23 correctas, 2 omitidas y 1 advertencia** — `23 passed, 2 skipped, 1 warning`, omitiendo los dos casos de PostgreSQL sin URL explícita), con verificación en `tests/test_phase0.py` de `ZurbarShop` y ausencia de `Taller Abierto` en la portada; comprobación de portada (`/`), rutas públicas y `/health` (`{"status": "ok"}`); `node --check app/static/notifications.js` correcto; arranque local de la aplicación comprobado en el puerto `8001`. Sin cambios en Neon, sin despliegue ni push a GitHub y sin iniciar todavía `ZS-02`. Siguiente paso pendiente: iniciar `ZS-02` cuando se autorice.

## Registro anterior — organización de cuentas del Taller Abierto

Microfase implementada y autorizada para publicación. Se conserva `STUDENT` como rol interno de artesano/a y `TEACHER` como responsable de tienda para mantener las cuentas y relaciones existentes. Se añade `ADMIN` mediante la revisión 0007, sin promover automáticamente a ningún docente. La promoción de la cuenta concreta de la persona administradora requiere un comando local con confirmación del alias y el ID; no se ha ejecutado sobre datos reales.

El panel permite al administrador dar de alta responsables y artesanos, y a cada responsable dar de alta solo artesanos. Puede vincular perfiles de artesano existentes sin duplicarlos, crear perfiles nuevos con alias único, restablecer accesos con contraseñas aleatorias mostradas una vez, activar/desactivar cuentas gestionables y cambiar la contraseña propia. Los permisos se validan en `accounts_service.py` además de en las rutas; no se guardan contraseñas en texto plano. El administrador conserva la vista y asignación de encargos de un responsable. El cliente del aula será el docente en ventanas privadas; no hay cuentas de cliente para alumnos.

Comprobaciones: **20 passed, 2 skipped, 1 warning** en la suite completa con SQLite y directorios aislados; tras un ajuste de texto, los cinco casos afectados volvieron a pasar. Las dos omisiones son casos PostgreSQL que requieren URL explícita. La revisión 0007 se ejecutó también en una base PostgreSQL vacía de la rama Neon temporal `regression-boolean-20261104` (**1 passed**); se comprobó que una cuenta `TEACHER` conserva su rol y que el enum acepta `ADMIN`. Chrome real abrió los paneles de administrador y responsable con una SQLite nueva, creó una cuenta artesana ficticia desde el responsable, mostró la credencial provisional una sola vez y no encontró desbordamiento horizontal en móvil. Con esa base aislada, `/` y `/health` respondieron 200 y la respuesta de salud no expuso detalles de conexión. Se revisaron los cambios para evitar credenciales o bases versionables y `git diff --check` pasó. No se ha migrado `production` desde este entorno, ni se han creado cuentas reales ni tocado la SQLite de trabajo. Pendientes: identificar la cuenta administradora real, revisión manual y despliegue autorizado. [Guía de preparación de cuentas y variantes futuras](docs/organizacion-aula.md).

## Registro anterior — reparación de la migración 0006 para PostgreSQL

Fecha: 4 de noviembre de 2026. El repositorio está en GitHub (`main`) y el proyecto Neon `taller-abierto` ya estaba vinculado. El primer despliegue de Render llegó a Alembic, pero la migración `0006_order_reads` falló en PostgreSQL: comparaba la columna booleana `visitor_access_enabled` con el entero `1`. La consulta usa ahora `= TRUE`, válido en PostgreSQL y SQLite. Se revisaron las demás migraciones y no se encontró otra comparación de un booleano con `0` o `1`.

Comprobaciones de esta reparación:

- Migración histórica con datos ficticios en SQLite: encargo con acceso del visitante y encargo sin ese acceso; se crean tres y dos cortes de lectura, respectivamente.
- La misma prueba ejecutó Alembic y el `INSERT ... SELECT` realmente en PostgreSQL, en la base vacía `regression_boolean_20261104` de la rama Neon temporal `regression-boolean-20261104` (solo esquema, caduca el 5 de noviembre de 2026). Resultado: **1 passed**. No se ejecutaron migraciones en la rama `production` desde este entorno.
- Suite local con bases y directorios aislados: **15 passed, 1 skipped, 1 warning**. El caso PostgreSQL se omite si no se proporciona una base de regresión explícita. La advertencia es la deprecación conocida de Starlette/AnyIO.
- `alembic upgrade head` completó todas las revisiones en una SQLite nueva dentro de `.neon-tooling/`; no se modificó la SQLite de trabajo.

En el siguiente despliegue de Render queda por verificar que `0006` avance en la base Neon de `production`, que `app.seed` cargue el catálogo y que `/` y `/health` respondan. Esta reparación no demuestra todavía la conexión ni el arranque desde la infraestructura de Render.

## Registro anterior — microfase 6 corregida

La apariencia de la microfase 5 fue aprobada por el usuario. La demo local tiene catálogo, solicitudes, sesiones por rol, asignación docente, conversación privada y avisos de mensajes nuevos. Sigue en WebIES, sin despliegue, remoto nuevo, commit ni push de estos cambios. El punto de control anterior es `6f5116c` con etiqueta `v0.1.0-demo-local`.

## Decisión vigente sobre fotografías

Se retiró toda la función de fotografías: el formulario de figura solo pide alias y descripción; la conversación no tiene selección, vista previa ni galería. Las rutas HTTP antiguas de subida, lectura y eliminación responden 404. El envío multipart a `/figura-personalizada` se rechaza con 415. Los registros de adjuntos y aceptaciones, los archivos de almacenamiento privado y la migración 0005 permanecen intactos. La web explica que visitante y creador acordarán por otro canal cómo entregar imágenes y recuerda los derechos y permisos necesarios, incluida la intervención del representante legal si la persona es menor.

En la microfase 4 sí existieron fotos privadas. El usuario comunicó entonces una ejecución manual de **9 passed, sin omisiones** y más tarde confirmó manualmente solicitudes, conversación, asignación y reasignación, pérdida de acceso por URL del antiguo creador y fotografías. Esas observaciones corresponden al funcionamiento anterior y no son resultados del arnés actual.

## Lectura y avisos

La migración 0006 ya estaba aplicada a la base de trabajo antes de estas correcciones; inicializó como leído el historial previo para las personas que ya tenían acceso, sin crear fechas de lectura ni cambiar contenido. Se hizo una copia privada antes de migrar. El recuento documentado tras esa migración era 13 usuarios, **4 encargos, 12 mensajes**, 1 adjunto, 1 aceptación y 4 sesiones. No se alteraron esos datos de trabajo para esta reparación.

El servidor entrega un corte firmado y ligado al usuario y al encargo para los mensajes incluidos en cada respuesta. El POST de lectura, protegido por CSRF, solo acepta ese corte; un mensaje posterior continúa pendiente. El navegador distingue el último mensaje incorporado a pantalla del último confirmado. Si falla el POST, mantiene el corte y ofrece «Reintentar lectura». Las tarjetas proceden de una plantilla única compartida por HTML y sondeo. El sondeo incorpora cualquier encargo recién visible y retira los que dejan de estar autorizados, sin recargar ni borrar borradores. «Nueva para ti», «Nueva sin asignar» y «N mensajes nuevos» no cambian el estado del encargo.

## Verificación posterior al arreglo

- Suite completa con SQLite y directorios temporales: **12 passed, 1 warning**. La advertencia es la deprecación conocida de Starlette/AnyIO. Incluye corte firmado, reintento idempotente, CSRF, permisos, asignación/reasignación, persistencia, migración histórica y rutas de fotografías retiradas. Durante la actualización se detectó y corrigió un fallo de orden de tokens CSRF en una prueba y se aisló también la prueba de portada de la base de trabajo.
- `node --check app/static/notifications.js`: correcto.
- Chrome real, con dos perfiles separados y base ficticia: visitante envió consulta, el creador recibió tarjeta y aviso sin recarga, respondió, el visitante recibió el aviso en móvil y mostró el mensaje conservando el borrador. Se simuló un fallo al confirmar lectura; el botón permitió reintentar y el contador se limpió después. En el formulario móvil se comprobó ausencia de controles de fotos, conservación de la descripción y ausencia de desbordamiento horizontal. Las capturas finales se guardaron en `data/phase6-browser-20261103-164554/` (ignorada por Git).
- No se ha repetido una inspección visual completa de todas las páginas tras esta retirada; el diseño general aprobado se conservó. La revisión de tres roles y selección de archivo registrada antes de la retirada es histórica y no describe el estado vigente.

Las pruebas automáticas y la revisión de Chrome de la microfase 6 están realizadas. **La revisión manual del usuario de esta versión corregida sigue pendiente**; las comprobaciones manuales anteriores corresponden a versiones previas.

Los comandos exactos están en [README.md](README.md) y el detalle de reglas y pruebas en [INFORME_MICROFASE_6.md](INFORME_MICROFASE_6.md).

## Siguiente paso

La web **ya está desplegada**. La prioridad para el viernes es preparar las cuentas del aula y cargar los productos reales que traerá el alumnado, asociados de forma explícita a sus perfiles de artesano. Aún no se han recibido las entregas reales: no se ha importado ningún producto ni fotografía real. Se ha preparado [una plantilla CSV y una guía breve](docs/carga-productos.md), además de `app.import_products`, que valida el lote completo, los alias existentes y las imágenes públicas antes de escribir. Su ejecución por defecto es solo de comprobación; `--apply` crea productos ausentes y omite los idénticos, sin duplicados ni cambios silenciosos. La prueba con datos ficticios comprobó validación, asociación, repetición y rechazo íntegro de lotes con errores; la suite aislada terminó con **23 passed, 2 skipped, 1 warning**. La revisión puntual previa a publicación terminó con **8 passed, 1 skipped** tras añadir la revocación de sesiones al habilitar al administrador. Las fotografías públicas irán en `app/static/products/`; la subida de fotografías privadas de encargos sigue retirada. El panel de cuentas de la microfase actual se conserva sin ampliaciones. La publicación del panel y el importador se ha autorizado; la creación de cuentas de aula y la carga real de productos siguen pendientes.

## Registro anterior — planificación inicial del despliegue

Revisar con el usuario la demo corregida, especialmente avisos y texto sobre entrega externa de imágenes. Se preparó en el árbol de trabajo el futuro despliegue GitHub → Render + Neon: controlador Psycopg, configuración de producción, Alembic por entorno, Python 3.12 y script de arranque. La suite aislada pasó **15/15** tras esos cambios; el esquema compila para el dialecto PostgreSQL y Alembic genera SQL PostgreSQL hasta la revisión 0006, pero no hubo conexión ni migración contra PostgreSQL real. La red del entorno impidió instalar Psycopg aquí. No se crearon servicios ni se hizo push. Sin correo, push, WebSockets, pagos ni IA.

El commit solicitado **no se pudo crear en este entorno**: `git add -A` falló al crear `.git/index.lock` con `Permission denied`. Se comprobó que el archivo de bloqueo no existe; no se cambiaron permisos ni se eliminó nada. La identidad Git ya está configurada. La preparación de despliegue queda también sin commit en el árbol de trabajo. Véase [docs/despliegue-opcion.md](docs/despliegue-opcion.md).
