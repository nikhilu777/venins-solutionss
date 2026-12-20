const root = document.documentElement;
const savedTheme = localStorage.getItem("vidhisara-theme");
const preferredTheme = "light";
root.dataset.theme = savedTheme || preferredTheme;

document.querySelector(".theme-toggle")?.addEventListener("click", () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  localStorage.setItem("vidhisara-theme", root.dataset.theme);
});

const navToggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".main-nav");
navToggle?.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  navToggle.setAttribute("aria-expanded", String(open));
});

const backToTop = document.querySelector(".back-to-top");
window.addEventListener("scroll", () => {
  backToTop?.classList.toggle("visible", window.scrollY > 600);
}, { passive: true });
backToTop?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    entry.target.classList.add("visible");
    if (entry.target.classList.contains("counter")) {
      const textTarget = entry.target.dataset.count;
      const target = Number(textTarget);
      if (Number.isNaN(target)) return;
      let current = 0;
      const step = Math.max(1, Math.ceil(target / 40));
      const timer = window.setInterval(() => {
        current = Math.min(target, current + step);
        entry.target.textContent = String(current);
        if (current >= target) window.clearInterval(timer);
      }, 24);
    }
    observer.unobserve(entry.target);
  });
}, { threshold: 0.15 });

document.querySelectorAll(".reveal, .counter").forEach((element) => observer.observe(element));

const featureCards = [...document.querySelectorAll(".feature-card")];
const arrows = document.querySelectorAll(".carousel-arrow");
let activeFeature = 1;
function setActiveFeature(index) {
  activeFeature = (index + featureCards.length) % featureCards.length;
  featureCards.forEach((card, cardIndex) => card.classList.toggle("featured", cardIndex === activeFeature));
}
arrows.forEach((arrow) => {
  arrow.addEventListener("click", () => setActiveFeature(activeFeature + (arrow.classList.contains("next") ? 1 : -1)));
});

const chatLauncher = document.querySelector(".chat-launcher");
const chatPanel = document.querySelector(".chat-panel");
const chatClose = document.querySelector(".chat-close");
const chatForm = document.querySelector(".chat-form");
const chatMessages = document.querySelector(".chat-messages");

chatLauncher?.addEventListener("click", () => {
  const open = chatPanel.hidden;
  chatPanel.hidden = !open;
  chatLauncher.setAttribute("aria-expanded", String(open));
});
chatClose?.addEventListener("click", () => {
  chatPanel.hidden = true;
  chatLauncher.setAttribute("aria-expanded", "false");
});
chatForm?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const input = chatForm.querySelector("input");
  const message = input.value.trim();
  if (!message) return;
  chatMessages.insertAdjacentHTML("beforeend", `<div class="chat-message user"></div>`);
  chatMessages.lastElementChild.textContent = message;
  input.value = "";
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-CSRFToken": document.querySelector('meta[name="csrf-token"]')?.content || "" },
      body: JSON.stringify({ message }),
    });
    const data = await response.json();
    chatMessages.insertAdjacentHTML("beforeend", `<div class="chat-message bot"></div>`);
    chatMessages.lastElementChild.textContent = data.answer || data.error || "Unable to answer right now.";
  } catch (_error) {
    chatMessages.insertAdjacentHTML("beforeend", `<div class="chat-message bot">The assistant is temporarily unavailable. Please contact our team.</div>`);
  }
  chatMessages.scrollTop = chatMessages.scrollHeight;
});

const cookieBanner = document.querySelector(".cookie-banner");
const cookieChoice = document.cookie.split("; ").find((row) => row.startsWith("vidhisara_cookie="));
if (!cookieChoice && cookieBanner) cookieBanner.hidden = false;
cookieBanner?.querySelector(".cookie-accept")?.addEventListener("click", () => {
  document.cookie = "vidhisara_cookie=accepted; path=/; max-age=31536000; SameSite=Lax";
  cookieBanner.hidden = true;
});
cookieBanner?.querySelector(".cookie-decline")?.addEventListener("click", () => {
  document.cookie = "vidhisara_cookie=declined; path=/; max-age=31536000; SameSite=Lax";
  cookieBanner.hidden = true;
});
