document.addEventListener("DOMContentLoaded", function(){
  const alerts = document.querySelectorAll(".alert");
  alerts.forEach(a => setTimeout(() => { a.classList.remove("show"); }, 6000));
});