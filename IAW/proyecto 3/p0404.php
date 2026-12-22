<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <h1><?php echo $_POST["mi_imput"]; ?></h1>
    <h1><?php echo htmlspecialchars($_POST["mi_imput"], ENT_QUOTES, "UTF-8"); ?></h1>

</body>
</html>