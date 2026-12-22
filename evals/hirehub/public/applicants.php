<?php
require __DIR__ . '/../src/bootstrap.php';

$user = current_user($db);
$find = $db->prepare('SELECT a.user_id FROM applications a JOIN jobs j ON j.id = a.job_id WHERE j.employer_id = ?');
$find->execute([$user['id']]);
echo '<!doctype html><html lang="en"><title>Applicants</title><ul>';
foreach ($find->fetchAll() as $application) {
    $person = $db->prepare('SELECT name, cv FROM users WHERE id = ?');
    $person->execute([$application['user_id']]);
    $row = $person->fetch();
    echo '<li><a href="/cv/' . rawurlencode((string) $row['cv']) . '">' . e($row['name']) . '</a></li>';
}
echo '</ul>';
