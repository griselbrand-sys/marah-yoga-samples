const menu = document.querySelector(".menu");
const nav = document.querySelector("nav");

function expand(open) {
  menu.setAttribute("aria-expanded", String(open));
  menu.firstChild.textContent = open ? "Close " : "Menu ";
}

menu.addEventListener("click", () => expand(menu.getAttribute("aria-expanded") === "false"));
document.addEventListener("click", event => {
  if (!menu.contains(event.target)) expand(false);
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
    expand(false);
    menu.focus();
  }
});
document.addEventListener("focusin", event => {
  if (!event.target.closest("header")) expand(false);
});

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
  const [name, email, message] = form.elements;
  statusLine.textContent = "Inquiry preview for " + name.value + " (" + email.value + ")\n" +
    message.value + "\nNothing was sent. You can edit your message above.";
});
