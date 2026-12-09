# Contexto canónico

## Etapa actual: ZURBASHOP

- **ZS-01 (Cambio de identidad)**: El proyecto inicia la etapa **ZURBASHOP**, sustituyendo `Taller Abierto` por `ZURBASHOP` en los textos visibles de la aplicación (título por defecto `APP_NAME`, marca en cabecera, pie de página y `.env.example`), manteniendo el diseño visual, la wordmark bicolor (`ZURBA` + `SHOP` con punto naranja) y las funcionalidades existentes.
- **ZS-02 (Adaptación de artesanos a grupos)**: Se sustituyen las referencias visibles a artesanos, artesanas y creadores por **grupos** en pie/navegación (`Conoce a los grupos`), portada, catálogo, página `/creadores` («Grupos»), fichas de producto, formulario de figura personalizada, acceso, paneles (`Grupo`), tarjetas y detalle/asignación de encargos, gestión de cuentas y mensajes de servicio o CLI (`accounts_service.py`, `import_products.py`, `provision.py`, `seed.py`).
- **ZS-03 (Limpieza de datos locales)**: La SQLite de trabajo `data/taller_abierto.db` quedó vacía tras copia de seguridad y `DELETE` idempotentes de cuentas, grupos, productos, solicitudes, mensajes, sesiones y tablas dependientes. Se conservan esquema y migraciones; no hay carga automática de demostración (`python -m app.seed` requiere `--demo`). No se crearon cuentas ni se tocó Neon en esa fase.
- **ZS-04 (Cuentas iniciales)**: Aplicadas `0007_admin_role` y `0008_force_password_change` en SQLite local; creadas `admin` (`ADMIN`) y `grupo1`…`grupo4` (`STUDENT`) con contraseñas privadas hasheadas y cambio obligatorio en el primer acceso para los cuatro grupos. Verificados accesos y permisos; sin Neon, sin commit ni push.
- **ZS-05 (Validación funcional)**: Suite completa ejecutada sobre SQLite aislada, sin modificar las cinco cuentas locales; se corrigen duplicidades de este contexto. Sin Neon, sin commit ni push.
- Se conservan `cartel.jpg`, las rutas actuales (incluido `/creadores`), los roles internos (`visitor`, `student`, `teacher`, `admin`), permisos, autenticación, esquema de base de datos y migraciones sin añadir nuevas dependencias. El resultado de cada intervención se entrega en `SALIDA_PROMPT.md`.

## Arquitectura y dominio

- Una aplicación FastAPI con Jinja2, CSS/JavaScript local, SQLAlchemy, Alembic y SQLite local; Python 3.12. `cartel.jpg` es referencia visual y se conserva. Los ocho creadores y cinco productos ficticios solo se crean con `python -m app.seed --demo`; tras ZS-03 no hay datos demo y ZS-04 añadió cinco cuentas sin productos ni encargos.
- Una solicitud de producto se dirige al creador obtenido en el servidor. Una figura personalizada queda sin destinatario hasta que el docente la asigna manualmente; puede reasignarla. La solicitud y su primer mensaje se guardan juntos. Las ofertas son céntimos enteros y no implican pago.
- Roles `visitor`, `student`, `teacher` y `admin`; alias visible no acredita identidad. Creadores, docente y administración usan credenciales individuales con hash y sesiones revocables. Visitante usa sesión y enlace privado de recuperación de un solo uso. Las solicitudes anteriores a la identificación siguen sin acceso recuperable para el visitante y no se reclaman por alias.
- El docente y la administración ven todos los encargos; el creador solo los asignados; el visitante solo los propios recuperables. Toda lectura, respuesta y asignación comprueba permiso en el servidor. Los POST tienen CSRF. Los mensajes tienen autor y fecha. Una respuesta puede pasar el estado interno de `received` a `in_conversation`; la lectura no cambia el estado. Los demás estados previstos (`accepted`, `completed`, `cancelled`) no tienen todavía flujo de interfaz.

## Avisos y lectura

- La migración `0006_order_reads` conserva el historial e inicializa un corte técnico de mensajes previos como leídos para quienes ya tenían acceso, sin inventar fecha histórica ni reasignar encargos. `order_reads` guarda por usuario y encargo último ID mostrado y versión de asignación vista.
- El servidor entrega un corte firmado, ligado a usuario, encargo y mensaje efectivamente entregado. El navegador lo confirma por POST con CSRF; si falla, puede repetir el mismo corte aunque los mensajes ya estén en pantalla. Un mensaje posterior no queda leído por ese intento. Mensajes propios no generan novedad. El docente recibe un solo aviso por conversación para figuras sin asignar o mensajes ajenos; el creador recibe «Nueva para ti» por asignación sin que todo el historial cuente como nuevo.
- El panel y el sondeo comparten la plantilla de tarjeta. El endpoint privado devuelve todos los encargos autorizados y sus avisos; el cliente añade o retira tarjetas sin recarga. Sondeo cada 10 s configurable, solo en pestaña visible y con sesión; no hay WebSockets, correo ni push.

## Fotografías: función retirada

La microfase 4 permitió subir fotografías, pero la decisión vigente retira por completo controles, vistas y rutas de subida, lectura y eliminación. Los adjuntos y aceptaciones previos, sus archivos privados fuera de `static` y todas las migraciones se conservan sin acceso desde la aplicación. El formulario de figura pide solo alias y descripción. Después de asignar al creador, las partes acordarán por otro canal la entrega de imágenes. La web recuerda que se requieren derechos o autorización de uso y permiso expreso de la persona representada; para menores interviene su representante legal. No se solicitan documentos de identidad.

La apariencia fue aprobada por el usuario. También confirmó manualmente el intercambio de mensajes, asignación/reasignación y pérdida de acceso del creador anterior. Esto es distinto de las pruebas automatizadas y de la posterior revisión en Chrome con datos aislados. Punto de control previo: `6f5116c`, etiqueta `v0.1.0-demo-local`.

## Pendientes

Antes de uso público: endurecer acceso (incluida limitación de intentos), política de retención y tratamiento de datos históricos, gestión operativa de credenciales y recuperación, HTTPS y pruebas con PostgreSQL real. Se preparó el destino GitHub → Render + Neon: Psycopg 3, Python 3.12, URL por entorno para Alembic, guardas de TLS y secreto en producción, y arranque con migración, sin carga de demostración automática. Render Free no ofrece predeploy; el script lo hace antes de iniciar Uvicorn. No se ha desplegado ni probado contra Neon. Cuentas, encargos, mensajes y sesiones deben permanecer en PostgreSQL, nunca en el disco temporal de Render. Véase [docs/despliegue-opcion.md](docs/despliegue-opcion.md).
