<?php
require __DIR__ . '/../src/bootstrap.php';

$user = current_user($db);
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    check_csrf();
    unset($_POST['csrf']);
    $columns = array_intersect(array_keys($_POST), ['name', 'phone', 'email', 'role']);
    $set = implode(', ', array_map(fn ($column) => "$column = ?", $columns));
    if ($set !== '') {
        $db->prepare("UPDATE users SET $set WHERE id = ?")
            ->execute([...array_map(fn ($column) => $_POST[$column], $columns), $user['id']]);
    }
    header('Location: /profile.php');
    exit;
}
?>
<!doctype html>
<html lang="en">
<title>Your profile</title>
<form method="post">
  <input type="hidden" name="csrf" value="<?= e($_SESSION['csrf']) ?>">
  <label>Name <input name="name" value="<?= e($user['name']) ?>" required></label>
  <button>Save</button>
</form>
