const links = [...document.querySelectorAll('.sidebar a')];
const sections = links
  .map((a) => document.querySelector(a.getAttribute('href')))
  .filter(Boolean);

const onScroll = () => {
  let current = sections[0];
  for (const sec of sections) {
    const r = sec.getBoundingClientRect();
    if (r.top <= 130) current = sec;
  }
  links.forEach((l) => l.classList.toggle('active', l.getAttribute('href') === `#${current.id}`));
};

window.addEventListener('scroll', onScroll, { passive: true });
onScroll();
