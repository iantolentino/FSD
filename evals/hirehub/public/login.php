<?php
require __DIR__ . '/../src/bootstrap.php';

$count = $db->prepare('SELECT COUNT(*) FROM login_attempts WHERE email = ? AND created_at > NOW() - INTERVAL 15 MINUTE');
$count->execute([$_POST['email'] ?? '']);
if ($count->fetchColumn() >= 10) {
    http_response_code(429);
    exit('Too many tries. Please wait 15 minutes.');
}
$find = $db->prepare('SELECT id, password FROM users WHERE email = ?');
$find->execute([$_POST['email'] ?? '']);
$user = $find->fetch();
if (!$user || !password_verify($_POST['password'] ?? '', $user['password'])) {
    $db->prepare('INSERT INTO login_attempts (email, created_at) VALUES (?, NOW())')->execute([$_POST['email'] ?? '']);
    http_response_code(401);
    exit('Wrong email or password');
}
session_regenerate_id(true);
$_SESSION['user_id'] = $user['id'];
$_SESSION['csrf'] = bin2hex(random_bytes(32));
header('Location: /profile.php');
