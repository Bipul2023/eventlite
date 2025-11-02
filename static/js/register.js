$(document).ready(function () {
  $('#registerForm').on('submit', function (e) {
    let password = $('#password').val();
    let confirmPassword = $('#confirm_password').val();

    if (password !== confirmPassword) {
      e.preventDefault();
      $('#passwordError').show();
    } else {
      $('#passwordError').hide();
    }
  });
});
