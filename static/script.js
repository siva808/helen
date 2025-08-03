// Optional interaction logic
document.querySelectorAll('.mark').forEach(btn => {
  btn.addEventListener('click', () => {
    btn.innerText = '✅ Done';
    btn.disabled = true;
    btn.style.background = '#ccc';
  });
});

document.getElementById('efficacy-form').addEventListener('submit', function(e) {
  e.preventDefault();
  alert("Assessment sent! You can now integrate backend logic here.");
});
