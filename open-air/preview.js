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

const track = document.getElementById('quotes');
const controls = document.querySelector('.review-nav');
const cards = [...track.children];
const updateReviewStatus = () => {
  const step = cards[0].getBoundingClientRect().width;
  const visible = Math.round(track.clientWidth / step);
  const first = Math.round(track.scrollLeft / step);
  const last = Math.min(first + visible, cards.length);
  const range = visible === 1 ? first + 1 : `${first + 1}–${last}`;
  const counter = controls.querySelector('[role=status]');
  const text = `${range} of ${cards.length}`;
  if (counter.textContent !== text) counter.textContent = text;
  return {step, first, end:cards.length - visible};
};
function moveReview(direction) {
  const {step, first, end} = updateReviewStatus();
  const target = (first + direction + end + 1) % (end + 1);
  track.scrollTo({left:target * step, behavior:matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
}
controls.hidden = false;
controls.querySelectorAll('button').forEach((button,i) =>
  button.addEventListener('click', () => moveReview(i ? 1 : -1)));
track.addEventListener('keydown', event => {
  if (!['ArrowLeft','ArrowRight'].includes(event.key)) return;
  event.preventDefault();
  moveReview(event.key === 'ArrowRight' ? 1 : -1);
});
track.addEventListener('scroll', updateReviewStatus, {passive:true});
new ResizeObserver(updateReviewStatus).observe(track);
updateReviewStatus();
