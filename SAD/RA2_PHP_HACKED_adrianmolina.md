# RA2_PHP_HACKED

## ENUNCIADO

Seguridad en aplicaciones web con PHP y MariaDB: se desarrolla **una única aplicación web deliberadamente vulnerable**, con un módulo por cada fallo, se demuestra en un laboratorio aislado que cada fallo se puede aprovechar y después se corrige aplicando las medidas de seguridad adecuadas. Toda la aplicación se programa en **PHP** y guarda sus datos en **MariaDB/MySQL**.

**Requisitos previos:** máquina virtual aislada (red solo-anfitrión o sin red externa) con Apache, PHP y MariaDB (pila LAMP). Todas las pruebas se hacen **únicamente sobre tu propia aplicación, dentro de tu laboratorio**: está terminantemente prohibido probar estas técnicas sobre sistemas ajenos.

## Parte 0 · Preparación: entorno y base de datos

**0.1. Entorno.** Instala y arranca Apache, PHP y MariaDB. Comprueba que Apache sirve una página PHP de prueba.

**0.2. Base de datos.** Crea la base de datos `hacked` con, al menos, estas tablas: `users` (usuarios y contraseñas), `comentarios` (libro de visitas) y `productos`. Inserta al menos dos usuarios de ejemplo y varios productos.

**0.3. Usuario de la aplicación.** Crea un usuario de MariaDB propio para la aplicación (`app_hacked`) con **los privilegios mínimos necesarios** sobre la base `hacked` (por ejemplo, `SELECT` e `INSERT` donde haga falta), y úsalo en la conexión de PHP. No se debe usar `root` en la aplicación.

## Parte A · Inyección SQL (login y buscador)

**A1. Versión vulnerable.** Crea un formulario de inicio de sesión (`login.php`) cuya consulta se construya por **concatenación de cadenas**, sin parámetros, y un buscador de productos (`productos.php`) que use un parámetro de la URL dentro de la consulta de la misma forma. La aplicación debe indicar si el acceso es correcto o incorrecto.

**A2. Explotación.** Consigue iniciar sesión sin conocer la contraseña de un usuario, por ejemplo con:

```
' OR 1=1 -- 
admin' -- 
```

(En MariaDB/MySQL el comentario `--` necesita un espacio detrás.) Explica por qué funciona y qué parte de la consulta controla el atacante.

**A3. Corrección.** Sustituye la concatenación por **consultas preparadas con PDO** y guarda las contraseñas con `password_hash()`, comprobándolas con `password_verify()`. Repite las mismas pruebas y comprueba que ya no producen acceso.

## Parte B · XSS reflejado

**B1. Versión vulnerable.** Crea `buscar.php`, que muestre en pantalla el valor del parámetro GET `q` sin ningún tratamiento, e incluye un formulario de búsqueda. Prueba con:

```
http://tu_servidor/buscar.php?q=<script>alert('XSS');</script>
```

**B2. Corrección.** Aplica `htmlspecialchars($valor, ENT_QUOTES, 'UTF-8')` a todo lo que provenga del usuario. Repite la prueba y comprueba que el texto se muestra como contenido literal y no se ejecuta.

## Parte C · XSS persistente

**C1. Versión vulnerable.** Crea un libro de visitas (`comentarios.php`) que guarde en la tabla `comentarios` el texto enviado y lo muestre a todos los visitantes sin codificar. Comprueba que un comentario con código JavaScript se ejecuta cada vez que se abre la página.

**C2. Corrección.** Guarda el dato tal cual en la base de datos pero **codifícalo siempre al mostrarlo**, y usa consultas preparadas también para el `INSERT`.

## Parte D · Inyección de comandos

**D1. Versión vulnerable.** Crea una pequeña herramienta de diagnóstico (`diagnostico.php`) que haga un `ping` a la dirección que escriba el usuario, construyendo el comando del sistema a partir del texto recibido sin validarlo.

**D2. Explotación.** Demuestra, en tu laboratorio, que la aplicación puede acabar ejecutando algo distinto del `ping` previsto, y razona **por qué** ocurre y con qué permisos se ejecutaría (usuario del servidor web).

**D3. Corrección.** Valida la entrada con una lista blanca (por ejemplo, que sea una IP válida con `filter_var`) y escapa el argumento con `escapeshellarg()`. Comprueba que las entradas no válidas se rechazan.

## Parte E · Path traversal / inclusión de ficheros

**E1. Versión vulnerable.** Crea `ver.php`, que muestre un documento de la carpeta `documentos/` a partir del nombre recibido por parámetro, sin comprobar de qué ruta se trata.

**E2. Explotación.** Demuestra que se puede leer un fichero que **no** está en la carpeta `documentos/` (por ejemplo, un fichero de configuración de tu propia aplicación) y explica qué información comprometedora podría contener.

**E3. Corrección.** Aplica una lista blanca de documentos permitidos o, en su defecto, `realpath()` y comprobación de que la ruta resultante sigue dentro de la carpeta permitida. Comprueba que el acceso queda bloqueado.

## Parte F · Subida de archivos insegura

**F1. Versión vulnerable.** Crea un formulario de subida de foto de perfil (`subir.php`) que guarde el fichero con el nombre original, sin comprobar su tipo y dentro de una carpeta accesible desde el navegador.

**F2. Explotación.** Demuestra, en tu laboratorio, el riesgo de aceptar cualquier tipo de fichero en esa carpeta y explica por qué la validación en el navegador y el tipo MIME enviado por el cliente **no** son defensas válidas.

**F3. Corrección.** Aplica: lista blanca de tipos permitidos comprobando el **contenido real** con `finfo`, tamaño máximo, nombre nuevo generado por el servidor y guardado **fuera** de la carpeta pública (o, si no es posible, en una carpeta con la ejecución de PHP desactivada).

## Parte G · Automatización: copia de seguridad

Escribe un script que haga una copia de seguridad de la base de datos `hacked` con `mysqldump`, con la fecha en el nombre del fichero, y prográmalo con `cron` para que se ejecute automáticamente cada día. Restaura la copia en una base de datos nueva para comprobar que funciona.

## Entrega

- Código de la aplicación en su **versión vulnerable** y capturas de cada fallo demostrado (partes A a F).
- Código de la aplicación en su **versión corregida** y capturas que demuestren que cada fallo ha quedado mitigado.
- Sentencias SQL de creación de la base de datos, las tablas y el usuario `app_hacked` con sus permisos.
- Script de copia de seguridad, línea de `cron` y captura de la restauración.
- Documento breve explicando, para cada parte, **qué error de programación provoca la vulnerabilidad y por qué la corrección funciona**.
