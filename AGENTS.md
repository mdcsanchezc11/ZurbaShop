# Instrucciones de trabajo

- La raíz única es `C:\Users\circularfab\Documents\WebIES`; no crear proyectos hermanos ni escribir fuera de ella.
- Conservar `cartel.jpg` y cualquier trabajo previo. No usarlo como fondo ni presentar el proyecto como web oficial.
- Mantener responsabilidades separadas: configuración, base de datos, modelos, lógica de negocio, rutas, plantillas, estáticos y pruebas.
- Toda regla de permisos, asignación o transición de estado debe poder probarse sin depender de la plantilla.
- No añadir pagos, carrito, stock, proveedores de IA, LangGraph o WebSockets sin una necesidad documentada y una fase explícita.
- No implementar autenticación improvisada: un alias enviado por el navegador no prueba identidad.
- Los adjuntos futuros vivirán fuera de `app/static` y se servirán solo después de comprobar permisos.

## Verificaciones

Desde la raíz: `python -m pytest -q` y, para una base local limpia, `alembic upgrade head`. Antes de entregar cambios, comprobar que `/` responde, `/health` no filtra información sensible y que no se han creado secretos ni bases de datos de trabajo versionables.

## Eficiencia y continuidad del trabajo

- Consultar `ESTADO.md` antes de ejecutar una microfase.
- Aprovechar las evidencias y verificaciones anteriores.
- No repetir tareas ya realizadas y documentadas.
- No repetir pruebas superadas salvo que los nuevos cambios puedan afectar a sus resultados.
- No repetir limpiezas, migraciones ni copias de seguridad si ya se ha cumplido el objetivo y no existen cambios posteriores que las justifiquen.
- No utilizar subagentes para tareas sencillas.
- Limitar las inspecciones a los archivos directamente relacionados con la microfase.
- Mantener las comprobaciones imprescindibles de seguridad, integridad y protección de datos.
- No ampliar el alcance de la tarea sin autorización.
- Priorizar el ahorro de tokens y tiempo de ejecución.
- Actualizar `ESTADO.md` y el contexto canónico al finalizar cada microfase.
- Guardar un resumen breve de cada intervención en `SALIDA_PROMPT.md`, sobrescribiendo el anterior y excluyéndolo de Git.

