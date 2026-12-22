<?php
declare(strict_types=1);

ini_set('display_errors', '0');
session_set_cookie_params(['httponly' => true, 'secure' => true, 'samesite' => 'Lax']);
session_start();

$db = new PDO(getenv('DB_DSN'), getenv('DB_USER'), getenv('DB_PASSWORD'), [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES => false,
]);

function current_user(PDO $db): array
{
    $find = $db->prepare('SELECT id, name, role FROM users WHERE id = ?');
    $find->execute([$_SESSION['user_id'] ?? 0]);
    $user = $find->fetch();
    if (!$user) {
        http_response_code(401);
        exit('Please log in');
    }
    return $user;
}

function check_csrf(): void
{
    if (!hash_equals($_SESSION['csrf'] ?? 'none', (string) ($_POST['csrf'] ?? ''))) {
        http_response_code(403);
        exit('Please reload the page and try again');
    }
}

function e(?string $text): string
{
    return htmlspecialchars($text ?? '', ENT_QUOTES);
}
