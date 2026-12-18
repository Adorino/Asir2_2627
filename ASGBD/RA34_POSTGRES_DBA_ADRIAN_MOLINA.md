# RA34_POSTGRES_DBA

## ENUNCIADO

PostgreSQL: gestión de información de equitación en la DB `EquitacionSuave`.

## Finalidad

Se va a trabajar con comandos SQL para instalar PostgreSQL, crear tablas, gestionar usuarios, insertar y modificar datos, y a utilizar pgAdmin para la administración visual.

## 1. Instalación de PostgreSQL en Linux

1. Actualiza los repositorios del sistema e instala PostgreSQL.

<img width="661" height="523" alt="image" src="https://github.com/user-attachments/assets/cfa3ec29-6d16-4185-9212-c3fbc6d8c76c" />

3. Inicia el servicio de PostgreSQL y configura el servicio para que se inicie automáticamente cada vez que se arranque el sistema.

<img width="669" height="234" alt="image" src="https://github.com/user-attachments/assets/a663d717-d2af-4fc3-b448-18f8f82b4694" />

4. Cambia al usuario `postgres` y abre la consola de PostgreSQL.

<img width="475" height="96" alt="image" src="https://github.com/user-attachments/assets/bd96a812-82e0-4bdf-849d-b595c36864d8" />

## 2. Creación de la base de datos y tablas

### Paso 1: crear la base de datos

1. Conéctate a la consola de PostgreSQL como el usuario `postgres`.
2. Crea una base de datos llamada `EquitacionSuave` y conéctate a ella.

<img width="598" height="166" alt="image" src="https://github.com/user-attachments/assets/091653b3-f400-401b-8174-b8ea7d6ad44a" />

### Paso 2: crear las tablas principales

1. Crea una tabla llamada `jinetes` que incluya los siguientes campos:
   - `id`: un identificador único autoincrementado para cada jinete.
   - `nombre`: el nombre del jinete.
   - `apellido`: el apellido del jinete.
   - `categoria`: una cadena que representa el nivel de habilidad (e.g., Avanzado, Intermedio, Principiante).
   - `experiencia_años`: un número entero que indica los años de experiencia.

2. Crea una tabla llamada `caballos` que incluya los siguientes campos:
   - `id`: un identificador único autoincrementado para cada caballo.
   - `nombre`: el nombre del caballo.
   - `raza`: la raza del caballo.
   - `edad`: un número entero que representa la edad del caballo.
   - `jinete_id`: una referencia al `id` de la tabla `jinetes`, para indicar quién es el jinete actual del caballo.

<img width="670" height="281" alt="image" src="https://github.com/user-attachments/assets/25cf7d65-fa42-459e-ac09-ab9551a660a4" />

## 3. Gestión de usuarios y roles

### Ejercicio 1: crear usuarios con distintos niveles de permisos

1. Crea un usuario `admin_equitacion` con permisos para iniciar sesión en PostgreSQL y con la capacidad de crear bases de datos.

<img width="671" height="149" alt="image" src="https://github.com/user-attachments/assets/63a46bdc-cf01-4152-b66c-4bfd96d5fb67" />

3. Crea un usuario `user_consultas` que solo pueda realizar consultas en la base de datos.

<img width="668" height="161" alt="image" src="https://github.com/user-attachments/assets/e66d000c-f07c-46ef-9519-84b21f6a70d8" />

4. Crea un usuario `user_lectura` que pueda ver datos en la base de datos pero no modificarlos.

<img width="650" height="160" alt="image" src="https://github.com/user-attachments/assets/f1a6a419-c08f-4d27-bd7d-8af01bbbb332" />

### Ejercicio 2: asignar permisos

1. Conéctate a la base de datos `EquitacionSuave`.
2. Asigna permisos de consulta (SELECT) a `user_consultas` en las tablas `jinetes` y `caballos`.
3. Configura permisos para `user_lectura` para que solo pueda ver datos y no modificarlos en ambas tablas.
4. Da permisos completos (SELECT, INSERT, UPDATE, DELETE) al usuario `admin_equitacion` en las tablas `jinetes` y `caballos`.

<img width="670" height="191" alt="image" src="https://github.com/user-attachments/assets/d4dbd68b-aae1-4d00-8942-477f48d99c18" />

<img width="789" height="150" alt="image" src="https://github.com/user-attachments/assets/7c78cc25-57ee-4e46-9e8e-6d2c88f0df4f" />

## 4. Inserción de datos en las tablas

1. Inserta varios registros en la tabla `jinetes` con diferentes valores de nombres, apellidos, categorías y años de experiencia.
2. Inserta varios registros en la tabla `caballos`, especificando el nombre, raza, edad, y el `jinete_id` correspondiente.

<img width="684" height="195" alt="image" src="https://github.com/user-attachments/assets/16793514-e74e-4fd4-99d5-24c0c9bd9792" />

<img width="559" height="316" alt="image" src="https://github.com/user-attachments/assets/2ca65a26-d0ba-49c7-811f-cb94bd88f510" />

## 5. Consultas de datos

1. Realiza una consulta para obtener todos los registros de la tabla `jinetes`.

<img width="556" height="147" alt="image" src="https://github.com/user-attachments/assets/f1a62b88-42ac-4dbe-8805-d4a0c9f1f140" />

3. Realiza una consulta que muestre solo los jinetes con más de dos años de experiencia.

<img width="607" height="127" alt="image" src="https://github.com/user-attachments/assets/9e36bc12-863b-40ab-ba5f-1a315d2c2d0c" />

5. Realiza una consulta para obtener los nombres de los caballos junto con los nombres de sus respectivos jinetes.

Fallaba porque tenia que usar '; para salir de un comando que no se había terminado de ejecutar.

<img width="543" height="358" alt="image" src="https://github.com/user-attachments/assets/4a729f94-a1e3-4961-9fce-119196119558" />

## 6. Actualización y eliminación de datos

1. Realiza una actualización en la tabla `jinetes` para cambiar la categoría de un jinete.
2. Realiza una eliminación en la tabla `jinetes` para borrar un registro específico.

<img width="631" height="367" alt="image" src="https://github.com/user-attachments/assets/92edd7f4-ec4e-4b19-89df-1a7b3cc7b8d2" />

Este era el valor anterior.

<img width="532" height="162" alt="image" src="https://github.com/user-attachments/assets/5e1c4c41-ac76-4e35-868b-b61aa96f3cb9" />

## 7. Uso de pgAdmin para administración visual

### Paso 1: acceso a pgAdmin y conexión al servidor PostgreSQL

1. Abre pgAdmin y conéctate al servidor PostgreSQL usando las credenciales de `postgres`.

Lo instalamos con sudo apt install pgadmin4-desktop.

<img width="675" height="591" alt="image" src="https://github.com/user-attachments/assets/17776001-127b-4146-89a3-1162475b653c" />

Para instalarlo, primero se tendrá que actualizar los repositorios, usar sudo apr update, y por ultimo usar el comando de sudo apt install pgadmin4-desktop para comenzar la instalación.

<img width="628" height="520" alt="image" src="https://github.com/user-attachments/assets/f10f01ae-5874-4add-83d6-7d73864b682f" />

3. Verifica la conexión y accede a la lista de bases de datos.

Tuve que añadir un nuevo servidor de esta forma.

<img width="673" height="521" alt="image" src="https://github.com/user-attachments/assets/989deb32-d233-4dbd-b568-def1af22ce7f" />

<img width="678" height="569" alt="image" src="https://github.com/user-attachments/assets/e00ef6d1-5027-4fd3-9394-211b9c626aee" />

<img width="671" height="570" alt="image" src="https://github.com/user-attachments/assets/68d241d6-6424-4d5a-9933-9f19111ab075" />

### Paso 2: crear la base de datos EquitacionSuave

1. En pgAdmin, crea la base de datos `EquitacionSuave` con `postgres` como propietario.

<img width="666" height="587" alt="image" src="https://github.com/user-attachments/assets/93624815-1c0a-4d58-a2de-eab8602ed52b" />

Como ya existe una con ese nombre, le puse un 2.

<img width="683" height="554" alt="image" src="https://github.com/user-attachments/assets/931e93e6-e249-4a7c-b8fd-9e8046870e5f" />

### Paso 3: crear las tablas jinetes y caballos

1. En la sección Schemas > public > Tables de pgAdmin, crea la tabla `jinetes` con los campos mencionados en el paso 2.

<img width="681" height="606" alt="image" src="https://github.com/user-attachments/assets/a27746ea-3332-4ece-8dec-411ec8b08efc" />

<img width="675" height="631" alt="image" src="https://github.com/user-attachments/assets/479da317-8a08-45f7-8dc3-a940d09ee20a" />

<img width="618" height="580" alt="image" src="https://github.com/user-attachments/assets/aa5047f2-0774-4d4b-be30-a97ca4355c70" />

<img width="682" height="536" alt="image" src="https://github.com/user-attachments/assets/90518228-2a91-465f-afee-e106d8d02d45" />

<img width="1053" height="455" alt="image" src="https://github.com/user-attachments/assets/bc64d0b8-0e1c-422f-8d56-ef91ce2e6857" />

3. Crea también la tabla `caballos` con los campos requeridos y la referencia a la tabla `jinetes`.

<img width="901" height="448" alt="image" src="https://github.com/user-attachments/assets/5269e780-b757-4afa-b461-af618bff928a" />

<img width="882" height="420" alt="image" src="https://github.com/user-attachments/assets/2ff6240f-3f2f-4b15-ae16-81d7a5b06f0c" />

### Paso 4: insertar y consultar datos

1. Utiliza la herramienta de consulta (Query Tool) de pgAdmin para insertar y consultar datos en ambas tablas.

<img width="471" height="590" alt="image" src="https://github.com/user-attachments/assets/51bf263b-aa1c-4ae2-8d0e-54669ff8a418" />

<img width="680" height="617" alt="image" src="https://github.com/user-attachments/assets/ed5228c4-d3d9-423c-a288-e39304a97f5b" />

<img width="854" height="521" alt="image" src="https://github.com/user-attachments/assets/820dac07-5ecc-4251-9e06-42e21fee6fba" />

<img width="870" height="536" alt="image" src="https://github.com/user-attachments/assets/6f9a28ef-1057-46cd-b29f-d08c76337f72" />

<img width="863" height="470" alt="image" src="https://github.com/user-attachments/assets/08a5789f-1da5-4120-96b3-762db18ed9cc" />

<img width="1015" height="555" alt="image" src="https://github.com/user-attachments/assets/f338c7c5-9be5-43df-87b8-90d8205847df" />

### Paso 5: crear y administrar usuarios y roles en pgAdmin

1. En Login/Group Roles de pgAdmin, crea los usuarios `admin_equitacion`, `user_consultas` y `user_lectura`.

<img width="667" height="601" alt="image" src="https://github.com/user-attachments/assets/04789f50-b5ed-4a44-8913-19dca4e0cc38" />

<img width="678" height="592" alt="image" src="https://github.com/user-attachments/assets/0a525728-3366-48d8-914a-c806bbd86c44" />

<img width="675" height="489" alt="image" src="https://github.com/user-attachments/assets/d275499a-96df-4039-b8a0-46ff91565089" />

<img width="657" height="429" alt="image" src="https://github.com/user-attachments/assets/775f1fac-8fbf-4d0f-8a9f-8d574abaf83d" />

<img width="673" height="443" alt="image" src="https://github.com/user-attachments/assets/1a4f511e-0eca-425d-aaba-e92818523bb0" />

<img width="600" height="333" alt="image" src="https://github.com/user-attachments/assets/fcdd6ba2-1efa-4e53-80ed-68f9da0d18ab" />

<img width="638" height="407" alt="image" src="https://github.com/user-attachments/assets/35bb376f-3d17-45af-8d92-87e58bcf2801" />

3. Asigna los permisos correspondientes a cada usuario en las tablas `jinetes` y `caballos` usando la interfaz gráfica de pgAdmin.

<img width="438" height="522" alt="image" src="https://github.com/user-attachments/assets/87d331c2-95d9-43ba-a808-a552151fdefd" />

<img width="598" height="570" alt="image" src="https://github.com/user-attachments/assets/14f4806e-e56a-4e3a-8acb-329d44ede880" />

<img width="661" height="578" alt="image" src="https://github.com/user-attachments/assets/ab227897-e0bb-47a2-9c61-596bd81f38eb" />

<img width="642" height="527" alt="image" src="https://github.com/user-attachments/assets/36b3602c-d724-4fc6-9f9a-3095ce8d4b7e" />

<img width="650" height="463" alt="image" src="https://github.com/user-attachments/assets/0f080a0d-8c03-4c93-80cb-311027a1abac" />

<img width="640" height="522" alt="image" src="https://github.com/user-attachments/assets/1c1c3de4-30d3-4f77-b9ef-9ae290ee63cd" />

<img width="665" height="430" alt="image" src="https://github.com/user-attachments/assets/e37a9077-34a5-48d0-b9cb-2715047eeabe" />

## 8. Características avanzadas de PostgreSQL

### Ejercicio 1: uso de JSON en la tabla jinetes

1. Añade una columna llamada `detalles_competencias` de tipo JSON en la tabla `jinetes`.

<img width="675" height="616" alt="image" src="https://github.com/user-attachments/assets/c1286e43-11c5-44b3-b591-e9856948284c" />

<img width="1362" height="640" alt="image" src="https://github.com/user-attachments/assets/52295ed1-ef63-4093-a9e3-13f19ad9eacc" />

<img width="1031" height="399" alt="image" src="https://github.com/user-attachments/assets/1ef506e1-d790-428a-b18c-de0e950deb51" />

<img width="1003" height="447" alt="image" src="https://github.com/user-attachments/assets/926395bd-c6cf-471d-9d60-638285b63436" />

3. Inserta un nuevo registro en la tabla `jinetes` y utiliza la columna `detalles_competencias` para almacenar datos en formato JSON que incluyan las competencias y el número de victorias del jinete.

### Ejercicio 2: uso de arreglos (ARRAYS) para certificaciones

1. Añade una columna `certificaciones` de tipo ARRAY en la tabla `jinetes`.

3. Actualiza uno de los registros en `jinetes` para almacenar múltiples certificaciones en la columna `certificaciones`.

<img width="811" height="479" alt="image" src="https://github.com/user-attachments/assets/87340e6b-4d82-4fe6-82cc-34e04d9223b4" />


### Ejercicio 3: creación de vistas materializadas

1. Crea una vista materializada llamada `vista_jinetes_avanzados` que contenga los registros de jinetes cuya categoría sea Avanzado.
2. Realiza una operación para actualizar los datos de la vista materializada.

<img width="576" height="176" alt="image" src="https://github.com/user-attachments/assets/ff43bb5f-4dc4-4e84-aae5-6eebbc92fc6c" />

<img width="960" height="520" alt="image" src="https://github.com/user-attachments/assets/c6229d07-475e-474a-9252-7863581cdbd2" />

### Ejercicio 4: herencia en tablas para gestionar equipos de equitación

1. Crea una tabla base llamada `equipo_base` con los campos `id`, `nombre` y `tipo`.
2. Crea una tabla heredada llamada `equipo_de_salto` que extienda `equipo_base` y añada un campo `altura_maxima` para especificar la altura máxima permitida del equipo.
3. Inserta un registro en la tabla `equipo_de_salto`.

<img width="732" height="382" alt="image" src="https://github.com/user-attachments/assets/0cec49e5-8411-4a2c-885e-8e625c9dec64" />

<img width="773" height="532" alt="image" src="https://github.com/user-attachments/assets/89e50ddf-92cc-40f7-a295-56caacaba944" />



**FIN ENUNCIADO**
