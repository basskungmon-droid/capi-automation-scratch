<?php
$u = $_GET["username"];
$p = $_GET["password"];
$q = "SELECT * FROM accounts WHERE username='" . $u . "' AND password='" . $p . "'";
system("python auth_tool.py " . escapeshellarg($u));
?>