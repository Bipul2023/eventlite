$(document).ready(function () {
  $("#loginForm").on("submit", function (e) {
    let email = $("#email").val().trim();
    let password = $("#password").val().trim();

    if (!email || !password) {
      alert("Please fill in all fields.");
      e.preventDefault();
    }
  });
});
