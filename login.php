<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Student Login</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: linear-gradient(120deg, #74ebd5, #acb6e5);
      height: 100vh;
      margin: 0;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    .box {
      background: #fff;
      padding: 25px;
      border-radius: 10px;
      box-shadow: 0 6px 20px rgba(0,0,0,0.2);
      width: 320px;
      text-align: center;
    }
    h2 { margin-bottom: 15px; }
    input, button {
      width: 100%;
      padding: 10px;
      margin: 8px 0;
      border-radius: 6px;
      border: 1px solid #ccc;
      box-sizing: border-box;
      font-size: 14px;
    }
    button {
      background: #007bff;
      color: #fff;
      border: none;
      cursor: pointer;
    }
    .message { margin-top: 10px; font-weight: bold; }
  </style>
</head>
<body>
  <div class="box">
    <h2>Student Login</h2>
    <form id="loginForm">
      <input id="studentId" type="text" placeholder="Enter Student ID" />
      <input id="studentName" type="text" placeholder="Enter Student Name" />
      <button type="submit">Login</button>
    </form>
    <div id="message" class="message"></div>
  </div>

  <script>
    const form = document.getElementById("loginForm");
    const msg = document.getElementById("message");

    form.addEventListener("submit", function (e) {
      e.preventDefault();

      const id = document.getElementById("studentId").value.trim();
      const name = document.getElementById("studentName").value.trim();

      if (!id || !name) {
        msg.style.color = "red";
        msg.textContent = "⚠ Please enter both Student ID and Name.";
        return;
      }

      // ✅ Accept ANY student ID + Name
      sessionStorage.setItem("student", JSON.stringify({ id, name }));

      msg.style.color = "green";
      msg.textContent = "✅ Login successful! Redirecting...";

      setTimeout(() => {
        window.location.href = "dashboard.html";
      }, 600);
    });
  </script>
</body>
</html>