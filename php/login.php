<?php
// Código vulnerável de propósito (teste de SAST)

$conn = mysqli_connect("localhost", "root", "R00tP@ssw0rd!", "app");

// SQL injection: concatenação de entrada do usuário
$usuario = $_POST['usuario'];
$senha = md5($_POST['senha']);
$sql = "SELECT * FROM usuarios WHERE login = '" . $usuario . "' AND senha = '" . $senha . "'";
$resultado = mysqli_query($conn, $sql);

if (mysqli_num_rows($resultado) > 0) {
    // XSS refletido
    echo "Bem-vindo, " . $_GET['nome'];
}

// inclusão de arquivo controlada pelo usuário
$pagina = $_GET['pagina'];
include("paginas/" . $pagina . ".php");

// desserialização insegura de cookie
$prefs = unserialize($_COOKIE['prefs']);

// redirecionamento aberto
header("Location: " . $_GET['voltar']);
