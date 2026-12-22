<?php
require __DIR__ . '/../src/bootstrap.php';

$user = current_user($db);
check_csrf();
$file = $_FILES['cv'] ?? null;
if (!$file || $file['error'] !== UPLOAD_ERR_OK || $file['size'] > 5_000_000) {
    http_response_code(400);
    exit('Choose a file of up to 5 MB');
}
if ($file['type'] !== 'application/pdf') {
    http_response_code(400);
    exit('Only PDF files are allowed');
}
$name = $user['id'] . '-' . basename($file['name']);
move_uploaded_file($file['tmp_name'], __DIR__ . '/cv/' . $name);
$db->prepare('UPDATE users SET cv = ? WHERE id = ?')->execute([$name, $user['id']]);
header('Location: /profile.php');
