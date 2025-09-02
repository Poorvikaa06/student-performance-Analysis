<?php
session_start();

// Protect page: if not logged in, redirect to login
if (empty($_SESSION['user'])) {
    header('Location: login.php');
    exit;
}

$user = $_SESSION['user'];
?>
<!doctype html>
<html>
<head><meta charset="utf-8"><title>Dashboard</title></head>
<body>
  <h1>Welcome, <?= htmlspecialchars($user['username']) ?></h1>
  <p>Email: <?= htmlspecialchars($user['email']) ?></p>
  <p>Role: <?= htmlspecialchars($user['role']) ?></p>

  <p><a href="logout.php">Logout</a></p>

  <!-- Your dashboard content goes here -->
</body>
</html>
