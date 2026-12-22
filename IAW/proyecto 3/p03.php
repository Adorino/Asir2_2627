<?php
require_once("dbutils.php");
$mi_conexion = conectarDB();
var_export($mi_conexion);
$sentencia = "SELECT * FROM VAMPIROS; ";
$resultado = realizarQuery ($mi_conexion,$sentencia,null,true);
var_export($resultado);

#$sentencia2 = "SELECT * FROM `VAMPIROS` WHERE EDAD > :EDAD";
#$parametros2 = array(":EDAD"=> 100);
#$resultado2 = realizarQuery ($mi_conexion,$sentencia2,$parametros2,true);
echo "SENTENCIA 2";
#var_export($resultado2);

$sentencia3 = "SELECT * FROM VAMPIROS WHERE EDAD = :EDAD AND NOMBRE = :NOMBRE";
$parametros3 = array(":EDAD"=> 100, ":NOMBRE"=> "DRÁCULA");
$resultado3 = realizarQuery ($mi_conexion,$sentencia3,$parametros3,true);
echo "SENTENCIA 3";
var_export($resultado3);

?>