<?php
$u = $_POST["username"] ?? "";
$p = $_POST["password"] ?? "";
system("python auth_tool.py " . escapeshellarg($u));
?>