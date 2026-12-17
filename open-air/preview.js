const photos = document.querySelectorAll(".slides img");
let current = 0;
document.querySelectorAll(".controls button").forEach((button, index) => {
  button.addEventListener("click", () => {
    current = (current + (index ? 1 : -1) + photos.length) % photos.length;
    photos.forEach((img, i) => img.classList.toggle("shown", i === current));
    document.querySelector(".controls [role=status]").textContent =
      "0" + (current + 1) + " / 03";
  });
});

if (document.body.classList.contains("p4")) {
  const links = [...nav.querySelectorAll("a")];
  function markSection() {
    const active = links.filter(a => document.querySelector(a.hash).getBoundingClientRect().top <= innerHeight * 0.48).pop();
    links.forEach(a => a === active ? a.setAttribute("aria-current", "location") : a.removeAttribute("aria-current"));
  }
  addEventListener("scroll", markSection, { passive: true });
  markSection();
}

const form = document.querySelector("form");
const statusLine = form.querySelector("[role=status]");
form.querySelector("button").disabled = false;
form.addEventListener("input", () => { statusLine.textContent = ""; });
form.addEventListener("submit", event => {
  event.preventDefault();

  statusLine.textContent="Your test inquiry passed validation. No message was sent.";
});
document.querySelectorAll('[data-choice]').forEach(link=>link.addEventListener('click',()=>{
 form.querySelector('select').value=link.dataset.choice;
 statusLine.textContent='';
}));
