# RA2_PHP_HACKED

## ENUNCIADO

Seguridad en aplicaciones web con PHP y MariaDB: se desarrolla **una única aplicación web deliberadamente vulnerable**, con un módulo por cada fallo, se demuestra en un laboratorio aislado que cada fallo se puede aprovechar y después se corrige aplicando las medidas de seguridad adecuadas. Toda la aplicación se programa en **PHP** y guarda sus datos en **MariaDB/MySQL**.

**Requisitos previos:** máquina virtual aislada (red solo-anfitrión o sin red externa) con Apache, PHP y MariaDB (pila LAMP). Todas las pruebas se hacen **únicamente sobre tu propia aplicación, dentro de tu laboratorio**: está terminantemente prohibido probar estas técnicas sobre sistemas ajenos.

## Parte 0 · Preparación: entorno y base de datos

**0.1. Entorno.** Instala y arranca Apache, PHP y MariaDB. Comprueba que Apache sirve una página PHP de prueba.

Para comprobar que tengo todo instalado usé el comando de sudo apt install apache2 mariadb-server php libapache2-mod-php php-mysql php-cli -y para instalar lo que me falte, no sin antes usar sudo apt update.

<img width="660" height="200" alt="image" src="https://github.com/user-attachments/assets/86f85bac-1402-431e-8dfb-b0b65b2e7545" />

<img width="660" height="170" alt="image" src="https://github.com/user-attachments/assets/49290326-f868-4c1b-85f1-cbcd6bed80bf" />

<img width="664" height="338" alt="image" src="https://github.com/user-attachments/assets/9e693c3d-6fdd-4cff-8411-85219ee7c816" />

<img width="659" height="437" alt="image" src="https://github.com/user-attachments/assets/fcc5c80f-8d23-4c18-b738-da27aae13aad" />

**0.2. Base de datos.** Crea la base de datos `hacked` con, al menos, estas tablas: `users` (usuarios y contraseñas), `comentarios` (libro de visitas) y `productos`. Inserta al menos dos usuarios de ejemplo y varios productos.

<img width="660" height="468" alt="image" src="https://github.com/user-attachments/assets/a3a5af5c-4056-46f3-b6d5-6dd4953971d2" />

<img width="661" height="292" alt="image" src="https://github.com/user-attachments/assets/438092c0-7eaa-4eba-8c07-8e1c21ee6881" />

**0.3. Usuario de la aplicación.** Crea un usuario de MariaDB propio para la aplicación (`app_hacked`) con **los privilegios mínimos necesarios** sobre la base `hacked` (por ejemplo, `SELECT` e `INSERT` donde haga falta), y úsalo en la conexión de PHP. No se debe usar `root` en la aplicación.

<img width="667" height="395" alt="image" src="https://github.com/user-attachments/assets/27496e34-ce4c-4df7-891e-a029f86f0d2d" />

## Parte A · Inyección SQL (login y buscador)

**A1. Versión vulnerable.** Crea un formulario de inicio de sesión (`login.php`) cuya consulta se construya por **concatenación de cadenas**, sin parámetros, y un buscador de productos (`productos.php`) que use un parámetro de la URL dentro de la consulta de la misma forma. La aplicación debe indicar si el acceso es correcto o incorrecto.

<img width="611" height="48" alt="image" src="https://github.com/user-attachments/assets/a8a19c3e-d319-4468-aff1-0378bc8241ea" />

<img width="645" height="435" alt="image" src="https://github.com/user-attachments/assets/6cbbe2d7-70c5-4062-99a0-c8d920fbc131" />

<img width="662" height="319" alt="image" src="https://github.com/user-attachments/assets/f8d86bee-3f8b-4e78-8041-e82d86ac5e5e" />

<img width="596" height="495" alt="image" src="https://github.com/user-attachments/assets/7b4bd83d-c5e2-40d4-b017-5062b6e4f1fc" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php
<?php
require 'config.php';

\$mensaje = '';

if (\$_SERVER['REQUEST_METHOD'] === 'POST') {

    usuario = _POST['username'] ?? '';
    password = _POST['password'] ?? '';

    stmt = pdo->prepare(
        "SELECT id, username, password
         FROM users
         WHERE username = ?"
    );

    \(stmt->execute([\)usuario]);

    user = stmt->fetch();

    if (\(user && password_verify(\)password, \(user['password'])) {\)mensaje = "Acceso correcto";
    } else {
        \$mensaje = "Acceso incorrecto";
    }
}
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Login</title>
</head>
<body>

<h1>Inicio de sesión</h1>

<form method="POST">
    <label>Usuario:</label>
    <input type="text" name="username" required>

    <label>Contraseña:</label>
    <input type="password" name="password" required>

    <button type="submit">Entrar</button>
</form>

<p><?= htmlspecialchars(\$mensaje, ENT_QUOTES, 'UTF-8') ?></p>

</body>
</html>
```

</details>

<img width="670" height="234" alt="image" src="https://github.com/user-attachments/assets/ee99e36d-f26c-4be9-81eb-e338494071e6" />

<img width="677" height="262" alt="image" src="https://github.com/user-attachments/assets/7d79f82e-8def-4b6e-a438-dd02cb80b303" />

<img width="673" height="343" alt="image" src="https://github.com/user-attachments/assets/d46ec70f-b3a2-4501-a61b-e8576b226fc3" />

**A2. Explotación.** Consigue iniciar sesión sin conocer la contraseña de un usuario, por ejemplo con:

```
' OR 1=1 -- 
admin' -- 
```
<img width="587" height="486" alt="image" src="https://github.com/user-attachments/assets/5778a34c-becf-4896-ad6c-46068fbe6ce2" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php

<?php
$conexion = new mysqli(
    'localhost',
    'app_hacked',
    'hack',
    'hacked'
);

if ($conexion->connect_error) {
    die("Error de conexión");
}

$mensaje = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $usuario = $_POST['username'];
    $password = $_POST['password'];

    // CONSULTA VULNERABLE:
    // Los datos se concatenan directamente.

    $sql = "SELECT * FROM users
            WHERE username = '$usuario'
            AND password = '$password'";

    $resultado = $conexion->query($sql);

    if ($resultado && $resultado->num_rows > 0) {
        $mensaje = "Acceso correcto";
    } else {
        $mensaje = "Acceso incorrecto";
    }
}
?>

<h1>Login vulnerable</h1>

<form method="POST">
    Usuario:
    <input type="text" name="username">

    Contraseña:
    <input type="password" name="password">

    <button type="submit">Entrar</button>
</form>

<p><?= htmlspecialchars($mensaje, ENT_QUOTES, 'UTF-8') ?></p>

```

</details>

(En MariaDB/MySQL el comentario `--` necesita un espacio detrás.) Explica por qué funciona y qué parte de la consulta controla el atacante.

<img width="578" height="244" alt="image" src="https://github.com/user-attachments/assets/be37d3c1-5605-4b34-960a-ada1cf4f46ff" />

<img width="673" height="281" alt="image" src="https://github.com/user-attachments/assets/46014ba4-a027-4dc3-97f2-7cd3a5de3c31" />

**A3. Corrección.** Sustituye la concatenación por **consultas preparadas con PDO** y guarda las contraseñas con `password_hash()`, comprobándolas con `password_verify()`. Repite las mismas pruebas y comprueba que ya no producen acceso.

<img width="661" height="512" alt="image" src="https://github.com/user-attachments/assets/54c08b51-78ef-433f-8947-8cc52621a9aa" />

<img width="604" height="489" alt="image" src="https://github.com/user-attachments/assets/357af144-3e7b-471e-9738-def7f6f6e6eb" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php


<?php

require 'config.php';

$mensaje = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $usuario = $_POST['username'] ?? '';
    $password = $_POST['password'] ?? '';

    // Consulta preparada
    $sql = "SELECT id, username, password
            FROM users
            WHERE username = :usuario";

    $stmt = $pdo->prepare($sql);

    $stmt->execute([
        ':usuario' => $usuario
    ]);

    $user = $stmt->fetch();

    // Comprobar contraseña
    if ($user && password_verify($password, $user['password'])) {

        $mensaje = "Acceso correcto";

    } else {

        $mensaje = "Acceso incorrecto";
    }
}
?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Login seguro</title>
</head>

<body>

<h1>Login corregido</h1>

<form method="POST">

    Usuario:
    <input type="text" name="username" required>

    Contraseña:
    <input type="password" name="password" required>

    <button type="submit">Entrar</button>

</form>

<p>
<?= htmlspecialchars($mensaje, ENT_QUOTES, 'UTF-8') ?>
</p>

</body>
</html>

```

</details>

<img width="642" height="353" alt="image" src="https://github.com/user-attachments/assets/28585de6-89b4-423b-a21c-118ae3a9fdef" />

## Parte B · XSS reflejado

**B1. Versión vulnerable.** Crea `buscar.php`, que muestre en pantalla el valor del parámetro GET `q` sin ningún tratamiento, e incluye un formulario de búsqueda. Prueba con:

<img width="630" height="470" alt="image" src="https://github.com/user-attachments/assets/89559927-c658-4ebc-9493-9fea4e2d8e95" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php

<?php
$q = $_GET['q'] ?? '';

$q_seguro = htmlspecialchars(
    $q,
    ENT_QUOTES,
    'UTF-8'
);
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Buscador</title>
</head>
<body>

<h1>Buscador</h1>

<form method="GET">
    <input type="text" name="q">
    <button type="submit">Buscar</button>
</form>

<p>Resultado de búsqueda: <?= $q_seguro ?></p>

</body>
</html>

```

</details>

```
http://tu_servidor/buscar.php?q=<script>alert('XSS');</script>
```

<img width="519" height="263" alt="image" src="https://github.com/user-attachments/assets/15884f64-4c91-4db5-af8b-e8fd358f6846" />

**B2. Corrección.** Aplica `htmlspecialchars($valor, ENT_QUOTES, 'UTF-8')` a todo lo que provenga del usuario. Repite la prueba y comprueba que el texto se muestra como contenido literal y no se ejecuta.

<img width="601" height="475" alt="image" src="https://github.com/user-attachments/assets/1c11792d-26cb-48cc-bb7c-39b42abeef94" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php


<?php

$q = $_GET['q'] ?? '';

// Codificar el contenido recibido del usuario
$q_seguro = htmlspecialchars(
    $q,
    ENT_QUOTES,
    'UTF-8'
);

?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Buscador seguro</title>
</head>

<body>

<h1>Buscador de productos</h1>

<form method="GET" action="buscar.php">

    <input
        type="text"
        name="q"
        placeholder="Escribe lo que quieres buscar"
    >

    <button type="submit">Buscar</button>

</form>

<h2>Resultado:</h2>

<p>
    <?= $q_seguro ?>
</p>

</body>
</html>

```

</details>

La función utilizada es:
htmlspecialchars($q, ENT_QUOTES, 'UTF-8');

<img width="590" height="349" alt="image" src="https://github.com/user-attachments/assets/8446fc9a-7dff-4539-94dc-0bcad004fbfd" />

<img width="565" height="402" alt="image" src="https://github.com/user-attachments/assets/a80e2103-0f5a-443a-945a-5c27e5152c0e" />

## Parte C · XSS persistente

**C1. Versión vulnerable.** Crea un libro de visitas (`comentarios.php`) que guarde en la tabla `comentarios` el texto enviado y lo muestre a todos los visitantes sin codificar. Comprueba que un comentario con código JavaScript se ejecuta cada vez que se abre la página.

<img width="577" height="479" alt="image" src="https://github.com/user-attachments/assets/abb3fe2f-e735-4a15-9d3f-9da7a390f310" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php

<?php
require 'config.php';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $nombre = $_POST['nombre'] ?? '';
    $comentario = $_POST['comentario'] ?? '';

    $stmt = $pdo->prepare(
        "INSERT INTO comentarios (nombre, comentario)
         VALUES (?, ?)"
    );

    $stmt->execute([$nombre, $comentario]);
}

$stmt = $pdo->query(
    "SELECT nombre, comentario, fecha
     FROM comentarios
     ORDER BY id DESC"
);

$comentarios = $stmt->fetchAll();
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Libro de visitas</title>
</head>
<body>

<h1>Libro de visitas</h1>

<form method="POST">
    <input name="nombre" placeholder="Tu nombre" required>

    <textarea name="comentario"
              placeholder="Escribe un comentario"
              required></textarea>

    <button type="submit">Enviar</button>
</form>

<h2>Comentarios</h2>

<?php foreach ($comentarios as $c): ?>

    <p>
        <strong>
            <?= htmlspecialchars($c['nombre'], ENT_QUOTES, 'UTF-8') ?>
        </strong>
    </p>

    <p>
        <?= htmlspecialchars($c['comentario'], ENT_QUOTES, 'UTF-8') ?>
    </p>

    <small>
        <?= htmlspecialchars($c['fecha'], ENT_QUOTES, 'UTF-8') ?>
    </small>

<?php endforeach; ?>

</body>
</html>


```

</details>

<img width="615" height="354" alt="image" src="https://github.com/user-attachments/assets/7fa83023-8d11-4d5c-abd3-bb1f9aa7a85a" />

**C2. Corrección.** Guarda el dato tal cual en la base de datos pero **codifícalo siempre al mostrarlo**, y usa consultas preparadas también para el `INSERT`.

<img width="622" height="462" alt="image" src="https://github.com/user-attachments/assets/fbd7fd00-1635-4379-a97c-c8f36804b0ba" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php

<?php

require 'config.php';

// Insertar comentarios
if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $nombre = $_POST['nombre'] ?? '';
    $comentario = $_POST['comentario'] ?? '';

    // Consulta preparada
    $sql = "INSERT INTO comentarios (nombre, comentario)
            VALUES (:nombre, :comentario)";

    $stmt = $pdo->prepare($sql);

    $stmt->execute([
        ':nombre' => $nombre,
        ':comentario' => $comentario
    ]);
}

// Obtener comentarios
$sql = "SELECT nombre, comentario, fecha
        FROM comentarios
        ORDER BY id DESC";

$stmt = $pdo->query($sql);

$comentarios = $stmt->fetchAll();

?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Libro de visitas seguro</title>
</head>

<body>

<h1>Libro de visitas</h1>

<form method="POST">

    <label>Nombre:</label>

    <input
        type="text"
        name="nombre"
        required
    >

    <br><br>

    <label>Comentario:</label>

    <textarea
        name="comentario"
        required
    ></textarea>

    <br><br>

    <button type="submit">Enviar comentario</button>

</form>

<hr>

<h2>Comentarios publicados</h2>

<?php foreach ($comentarios as $c): ?>

    <div>

        <h3>
            <?= htmlspecialchars(
                $c['nombre'],
                ENT_QUOTES,
                'UTF-8'
            ) ?>
        </h3>

        <p>
            <?= htmlspecialchars(
                $c['comentario'],
                ENT_QUOTES,
                'UTF-8'
            ) ?>
        </p>

        <small>
            <?= htmlspecialchars(
                $c['fecha'],
                ENT_QUOTES,
                'UTF-8'
            ) ?>
        </small>

        <hr>

    </div>

<?php endforeach; ?>

</body>
</html>


```

</details>

<img width="512" height="453" alt="image" src="https://github.com/user-attachments/assets/10b9b0a8-331d-4d5c-ab4b-33013c742ad4" />

<img width="533" height="524" alt="image" src="https://github.com/user-attachments/assets/37ab8609-989f-43fc-8689-3c1d7485d146" />

<img width="659" height="349" alt="image" src="https://github.com/user-attachments/assets/83dba26f-dc86-4d8f-88b9-21dcbe064e9a" />

1. Consultas preparadas
$stmt = $pdo->prepare(
    "INSERT INTO comentarios (nombre, comentario)
     VALUES (:nombre, :comentario)"
);


Los datos se envían separados de la consulta SQL. Esto evita que puedan modificar la estructura de la instrucción.

2. Codificación de salida
htmlspecialchars($c['comentario'], ENT_QUOTES, 'UTF-8');


Evita que el navegador interprete el contenido almacenado como código HTML ejecutable.

## Parte D · Inyección de comandos

**D1. Versión vulnerable.** Crea una pequeña herramienta de diagnóstico (`diagnostico.php`) que haga un `ping` a la dirección que escriba el usuario, construyendo el comando del sistema a partir del texto recibido sin validarlo.

<img width="614" height="473" alt="image" src="https://github.com/user-attachments/assets/9cd19d4b-289a-45a6-9cab-f2ce510ed9ab" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php

<?php

$resultado = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $ip = $_POST['ip'] ?? '';

    // VULNERABLE:
    // Se concatena directamente la entrada del usuario.
    $comando = "ping -c 1 " . $ip;

    $resultado = shell_exec($comando);
}

?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Diagnóstico vulnerable</title>
</head>

<body>

<h1>Herramienta de diagnóstico</h1>

<form method="POST">

    <label>Introduce una dirección:</label>

    <input type="text" name="ip" required>

    <button type="submit">Ejecutar ping</button>

</form>

<h2>Resultado:</h2>

<pre><?= htmlspecialchars($resultado ?? '', ENT_QUOTES, 'UTF-8') ?></pre>

</body>
</html>


```

</details>

<img width="613" height="442" alt="image" src="https://github.com/user-attachments/assets/7bd41728-6ace-4560-94a8-c8120a583427" />

**D2. Explotación.** Demuestra, en tu laboratorio, que la aplicación puede acabar ejecutando algo distinto del `ping` previsto, y razona **por qué** ocurre y con qué permisos se ejecutaría (usuario del servidor web).

El problema está en esta instrucción:
$comando = "ping -c 1 " . $ip;


La aplicación construye una cadena de texto con el comando del sistema y le añade directamente lo que ha escrito el usuario.

Después, shell_exec() entrega esa cadena al intérprete de comandos del sistema operativo.

Esto es peligroso porque el intérprete no distingue automáticamente entre una dirección IP y otros elementos que puedan formar parte de una instrucción.

<img width="597" height="274" alt="image" src="https://github.com/user-attachments/assets/3c7daa35-c414-4d99-af66-72ed4732b62e" />

<img width="562" height="307" alt="image" src="https://github.com/user-attachments/assets/d2a1807f-0bcf-4cf4-9fd0-8d30f5dd42c8" />

¿Por qué puede ocurrir la inyección?
- PHP concatena la entrada sin validarla.
- shell_exec() entrega la cadena al intérprete de comandos.
- El intérprete puede reconocer separadores y otros caracteres especiales.
- Por tanto, una entrada manipulada puede alterar el comportamiento previsto.

Normalmente, Apache ejecuta los scripts PHP bajo el usuario:
www-data

Se puede comprobar con ps aux | grep apache2

<img width="663" height="324" alt="image" src="https://github.com/user-attachments/assets/257cc0c5-cb94-43ca-8bd3-0c4af32a278c" />

**D3. Corrección.** Valida la entrada con una lista blanca (por ejemplo, que sea una IP válida con `filter_var`) y escapa el argumento con `escapeshellarg()`. Comprueba que las entradas no válidas se rechazan.

<img width="604" height="483" alt="image" src="https://github.com/user-attachments/assets/f3aa1cfc-84c7-452d-9e87-cc13292a0e9e" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php

<?php

$resultado = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $ip = trim($_POST['ip'] ?? '');

    // Validación mediante lista blanca
    if (filter_var($ip, FILTER_VALIDATE_IP)) {

        // Escapar el argumento
        $ip_segura = escapeshellarg($ip);

        // El comando se construye con una estructura fija
        $comando = "ping -c 1 -W 2 " . $ip_segura;

        $salida = [];

        $codigo = 0;

        exec($comando, $salida, $codigo);

        $resultado = implode("\n", $salida);

        if ($codigo !== 0) {
            $resultado .= "\nNo se recibió una respuesta correcta.";
        }

    } else {

        $resultado = "Error: dirección IP no válida.";
    }
}

?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Diagnóstico seguro</title>
</head>

<body>

<h1>Herramienta de diagnóstico segura</h1>

<form method="POST">

    <label>Dirección IP:</label>

    <input
        type="text"
        name="ip"
        placeholder="127.0.0.1"
        required
    >

    <button type="submit">
        Ejecutar ping
    </button>

</form>

<h2>Resultado:</h2>

<pre><?= htmlspecialchars($resultado, ENT_QUOTES, 'UTF-8') ?></pre>

</body>
</html>


```

</details>

<img width="641" height="322" alt="image" src="https://github.com/user-attachments/assets/297c6114-9ce2-43d4-939f-c72702a17ab4" />

1. filter_var()
filter_var($ip, FILTER_VALIDATE_IP)


Comprueba que el contenido tenga el formato de una dirección IPv4 o IPv6 válida.

2. escapeshellarg()
$ip_segura = escapeshellarg($ip);

## Parte E · Path traversal / inclusión de ficheros

**E1. Versión vulnerable.** Crea `ver.php`, que muestre un documento de la carpeta `documentos/` a partir del nombre recibido por parámetro, sin comprobar de qué ruta se trata.

<img width="541" height="212" alt="image" src="https://github.com/user-attachments/assets/09a8d7fc-f942-4a98-9648-3c72377f34bc" />

<img width="597" height="484" alt="image" src="https://github.com/user-attachments/assets/a1eff45d-d08c-41ac-8c7c-74a7bbcaed2e" />

¿Dónde está el error?

En esta instrucción:
$ruta = __DIR__ . '/documentos/' . $archivo;


La aplicación añade directamente el valor del parámetro archivo a la ruta.
No comprueba que el resultado permanezca dentro de documentos/.

<img width="566" height="272" alt="image" src="https://github.com/user-attachments/assets/dfc98efd-3983-43b8-8faf-1ac8b1be3f5c" />

**E2. Explotación.** Demuestra que se puede leer un fichero que **no** está en la carpeta `documentos/` (por ejemplo, un fichero de configuración de tu propia aplicación) y explica qué información comprometedora podría contener.

<img width="549" height="181" alt="image" src="https://github.com/user-attachments/assets/eacb7693-f825-4167-ba7c-a467716920fb" />

La estructura ahora es:
hacked/
├── config.php
├── prueba_fuera.txt
├── ver_vulnerable.php
└── documentos/
    └── manual.txt

La vulnerabilidad se produce porque PHP construye una ruta utilizando directamente un parámetro proporcionado por el usuario.

Los sistemas de archivos permiten utilizar referencias relativas para navegar entre directorios. Si la aplicación no comprueba la ruta final, puede terminar accediendo a archivos que están fuera de la carpeta autorizada.

¿Qué información podría quedar expuesta?

En una aplicación real, un recorrido de directorios podría permitir acceder a:
- Archivos de configuración.
- Credenciales de bases de datos.
- Rutas internas del servidor.
- Información privada de la aplicación.
- Archivos con datos de usuarios.

**E3. Corrección.** Aplica una lista blanca de documentos permitidos o, en su defecto, `realpath()` y comprobación de que la ruta resultante sigue dentro de la carpeta permitida. Comprueba que el acceso queda bloqueado.

<img width="600" height="485" alt="image" src="https://github.com/user-attachments/assets/f444ceeb-2681-4f75-8898-f3d11fd17282" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php

<?php

// Documentos autorizados
$permitidos = [
    'manual.txt',
    'normas.txt'
];

$archivo = $_GET['archivo'] ?? '';

// Comprobar que el documento está autorizado
if (!in_array($archivo, $permitidos, true)) {

    http_response_code(403);

    exit("Acceso denegado: documento no permitido");
}

// Construir la ruta
$carpeta = realpath(__DIR__ . '/documentos');

$ruta = realpath($carpeta . DIRECTORY_SEPARATOR . $archivo);

// Comprobar que la ruta existe
if ($ruta === false || !is_file($ruta)) {

    http_response_code(404);

    exit("Documento no encontrado");
}

// Comprobar que sigue dentro de documentos
if (dirname($ruta) !== $carpeta) {

    http_response_code(403);

    exit("Acceso denegado");
}

// Leer el documento autorizado
$contenido = file_get_contents($ruta);

?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Visor seguro</title>
</head>

<body>

<h1>Visor de documentos</h1>

<pre><?= htmlspecialchars(
    $contenido,
    ENT_QUOTES,
    'UTF-8'
) ?></pre>

</body>
</html>


```

</details>

<img width="573" height="297" alt="image" src="https://github.com/user-attachments/assets/763f54ac-3163-41e4-b053-d0d7e457fa48" />

<img width="567" height="228" alt="image" src="https://github.com/user-attachments/assets/48c0720a-9697-4388-9655-21fd23339145" />

## Parte F · Subida de archivos insegura

**F1. Versión vulnerable.** Crea un formulario de subida de foto de perfil (`subir.php`) que guarde el fichero con el nombre original, sin comprobar su tipo y dentro de una carpeta accesible desde el navegador.

<img width="660" height="69" alt="image" src="https://github.com/user-attachments/assets/03371870-f726-43c2-b79d-e497385d4808" />

<img width="565" height="429" alt="image" src="https://github.com/user-attachments/assets/3a438188-dcbd-460d-8788-75473b86a046" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php
<?php
$mensaje = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_FILES['foto'])) {
    if ($_FILES['foto']['error'] === UPLOAD_ERR_OK) {
        $nombre = $_FILES['foto']['name'];
        $destino = __DIR__ . '/uploads/' . $nombre;

        if (move_uploaded_file($_FILES['foto']['tmp_name'], $destino)) {
            $mensaje = "Archivo subido: " . $nombre;
        } else {
            $mensaje = "No se pudo guardar el archivo.";
        }
    } else {
        $mensaje = "Error durante la subida.";
    }
}
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Foto de perfil</title>
</head>
<body>
    <h1>Subir foto de perfil</h1>

    <form method="POST" enctype="multipart/form-data">
        <label>Selecciona un archivo:</label>
        <input type="file" name="foto">
        <button type="submit">Subir</button>
    </form>

    <p><?= htmlspecialchars($mensaje, ENT_QUOTES, 'UTF-8') ?></p>
</body>
</html>

```

</details>

<img width="597" height="265" alt="image" src="https://github.com/user-attachments/assets/48554bca-b54e-42fe-920d-242b9e93768e" />

Archivo de prueba.

<img width="670" height="589" alt="image" src="https://github.com/user-attachments/assets/e8375116-6b9f-4c85-983d-ecd5292a464c" />

<img width="586" height="283" alt="image" src="https://github.com/user-attachments/assets/af152f4f-326d-46f4-b833-2a8587b75468" />

<img width="635" height="256" alt="image" src="https://github.com/user-attachments/assets/8a05050b-a260-424d-89fa-c0ec1e98bd32" />

<img width="523" height="60" alt="image" src="https://github.com/user-attachments/assets/373d464b-d054-4ab6-bf66-8a3165f522fa" />

**F2. Explotación.** Demuestra, en tu laboratorio, el riesgo de aceptar cualquier tipo de fichero en esa carpeta y explica por qué la validación en el navegador y el tipo MIME enviado por el cliente **no** son defensas válidas.

<img width="627" height="574" alt="image" src="https://github.com/user-attachments/assets/b9cbad04-66e0-47f8-8f5f-02a72e54c3ff" />

- Se aceptan archivos que no son fotografías.
- Los archivos quedan en una carpeta pública y se pueden consultar directamente desde el navegador.

Por qué no son válidas las comprobaciones del navegador?
- El atributo HTML accept="image/*" solo orienta al selector de archivos del navegador. No impide que alguien envíe otro tipo de archivo.
- El tipo MIME enviado por el cliente (Content-Type) lo proporciona quien realiza la petición y puede ser falso.
- El nombre y la extensión tampoco demuestran qué contenido tiene realmente el archivo.

**F3. Corrección.** Aplica: lista blanca de tipos permitidos comprobando el **contenido real** con `finfo`, tamaño máximo, nombre nuevo generado por el servidor y guardado **fuera** de la carpeta pública (o, si no es posible, en una carpeta con la ejecución de PHP desactivada).

<img width="652" height="85" alt="image" src="https://github.com/user-attachments/assets/4fcce5b7-df37-478b-b5b8-9afb803dca2f" />

<img width="622" height="460" alt="image" src="https://github.com/user-attachments/assets/194ccedf-7b1e-45da-8b14-e5b97e213f53" />

<details>
<summary>Ver código completo del Login (PHP / HTML)</summary>

```php
<?php
$mensaje = '';
$maximo = 2 * 1024 * 1024; // 2 MB

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    if (!isset($_FILES['foto'])) {
        $mensaje = 'No se ha seleccionado ningún archivo.';

    } elseif ($_FILES['foto']['error'] !== UPLOAD_ERR_OK) {
        $mensaje = 'Error durante la subida.';

    } elseif ($_FILES['foto']['size'] <= 0 ||
              $_FILES['foto']['size'] > $maximo) {
        $mensaje = 'El archivo supera el tamaño permitido.';

    } elseif (!is_uploaded_file($_FILES['foto']['tmp_name'])) {
        $mensaje = 'Archivo no válido.';

    } else {
        // Comprobar el contenido real del archivo
        $finfo = new finfo(FILEINFO_MIME_TYPE);
        $tipo = $finfo->file($_FILES['foto']['tmp_name']);

        // Lista blanca de tipos permitidos
        $tiposPermitidos = [
            'image/jpeg' => 'jpg',
            'image/png'  => 'png'
        ];

        if (!isset($tiposPermitidos[$tipo])) {
            $mensaje = 'Tipo de archivo no permitido.';

        } else {
            // Nombre generado por el servidor
            $nombreNuevo = bin2hex(random_bytes(16))
                         . '.'
                         . $tiposPermitidos[$tipo];

            // Carpeta situada fuera de la web pública
            $destino = '/var/www/hacked_uploads/' . $nombreNuevo;

            if (move_uploaded_file($_FILES['foto']['tmp_name'], $destino)) {
                $mensaje = 'Imagen subida correctamente.';
            } else {
                $mensaje = 'No se pudo guardar la imagen.';
            }
        }
    }
}
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Subida segura</title>
</head>
<body>
    <h1>Subir foto de perfil</h1>

    <form method="POST" enctype="multipart/form-data">
        <label>Selecciona una imagen JPEG o PNG:</label>

        <input
            type="file"
            name="foto"
            accept="image/jpeg,image/png"
            required
        >

        <button type="submit">Subir imagen</button>
    </form>

    <p><?= htmlspecialchars($mensaje, ENT_QUOTES, 'UTF-8') ?></p>
</body>
</html>

```

</details>

Ahora no puedo elegir archivos que no son imagenes.

<img width="658" height="500" alt="image" src="https://github.com/user-attachments/assets/9acfeb12-ddb5-4903-83b5-38cd7ab08986" />

<img width="659" height="93" alt="image" src="https://github.com/user-attachments/assets/082e3c0d-40e5-487c-8d9a-627a2d6562dc" />

## Parte G · Automatización: copia de seguridad

Escribe un script que haga una copia de seguridad de la base de datos `hacked` con `mysqldump`, con la fecha en el nombre del fichero, y prográmalo con `cron` para que se ejecute automáticamente cada día. Restaura la copia en una base de datos nueva para comprobar que funciona.

<img width="564" height="54" alt="image" src="https://github.com/user-attachments/assets/aed0bd8e-fa4c-473f-bab8-81221589c5e3" />

<img width="635" height="433" alt="image" src="https://github.com/user-attachments/assets/71d6baf7-cb2d-45d1-95ed-00d212d0ebe6" />

<img width="619" height="443" alt="image" src="https://github.com/user-attachments/assets/699afaac-ef54-4191-8d5a-e3a1f725d96b" />

<img width="555" height="443" alt="image" src="https://github.com/user-attachments/assets/b8c6761e-49e4-49de-80ec-1217c4b65f29" />

<img width="649" height="139" alt="image" src="https://github.com/user-attachments/assets/849e1c1e-c3d5-4886-8304-c934c6ee2658" />

<img width="662" height="252" alt="image" src="https://github.com/user-attachments/assets/c9c6b1b8-c8dd-4073-acde-39bda7a2a10d" />

<img width="464" height="188" alt="image" src="https://github.com/user-attachments/assets/55eb059e-2a72-4db8-9898-23d0f5f60a86" />

<img width="652" height="458" alt="image" src="https://github.com/user-attachments/assets/730ae9ab-f2a5-4043-bbb7-b5a33325979f" />


| Campo | Valor | Significado |
| :--- | :---: | :--- |
| Minuto | `0` | En el minuto 0 |
| Hora | `2` | A las 02:00 |
| Día del mes | `*` | Todos los días |
| Mes | `*` | Todos los meses |
| Día de la semana | `*` | Cualquier día |

<img width="638" height="444" alt="image" src="https://github.com/user-attachments/assets/a8b3b76f-0c9a-45b2-aa79-3ec1bdca7817" />

<img width="661" height="310" alt="image" src="https://github.com/user-attachments/assets/54a0c92c-0a0c-42b0-8746-1ba448c5a56e" />

<img width="659" height="170" alt="image" src="https://github.com/user-attachments/assets/1445530f-71e8-4a95-802b-fc3698ee978f" />

<img width="614" height="421" alt="image" src="https://github.com/user-attachments/assets/9001df73-61f4-44ce-beae-69fffdc2d80d" />

## Entrega

- Código de la aplicación en su **versión vulnerable** y capturas de cada fallo demostrado (partes A a F).
- Código de la aplicación en su **versión corregida** y capturas que demuestren que cada fallo ha quedado mitigado.
- Sentencias SQL de creación de la base de datos, las tablas y el usuario `app_hacked` con sus permisos.
- Script de copia de seguridad, línea de `cron` y captura de la restauración.
- Documento breve explicando, para cada parte, **qué error de programación provoca la vulnerabilidad y por qué la corrección funciona**.
