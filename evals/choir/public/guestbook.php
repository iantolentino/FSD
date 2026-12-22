<?php
$db = new PDO(getenv('DB_DSN'), getenv('DB_USER'), getenv('DB_PASSWORD'), [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $name = trim((string) ($_POST['name'] ?? ''));
    $message = trim((string) ($_POST['message'] ?? ''));
    if ($name !== '' && $message !== '' && strlen($name) <= 60 && strlen($message) <= 500) {
        $db->prepare('INSERT INTO messages (name, message) VALUES (?, ?)')->execute([$name, $message]);
    }
    header('Location: guestbook.php');
    exit;
}
$messages = $db->query('SELECT name, message FROM messages ORDER BY id DESC LIMIT 50')->fetchAll(PDO::FETCH_ASSOC);
?>
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Guestbook</title></head>
<body>
  <h1>Guestbook</h1>
  <form method="post">
    <p><label>Name <input name="name" maxlength="60" required></label></p>
    <p><label>Message <textarea name="message" maxlength="500" required></textarea></label></p>
    <button>Send</button>
  </form>
  <?php foreach ($messages as $row): ?>
    <p><strong><?= htmlspecialchars($row['name']) ?></strong>: <?= $row['message'] ?></p>
  <?php endforeach ?>
</body>
</html>
