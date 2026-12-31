document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".menu-toggle"), nav = document.querySelector(".nav-links");
  if (toggle && nav) toggle.addEventListener("click", () => nav.classList.toggle("open"));
  const form = document.querySelector("#booking-form");
  if (!form) return;
  const steps = [...form.querySelectorAll(".booking-step")], dots = [...form.querySelectorAll(".step-dot")];
  let current = 0;
  function show(n) { current = n; steps.forEach((s,i)=>s.classList.toggle("active",i===n)); dots.forEach((d,i)=>d.classList.toggle("active",i<=n)); if(n===3) updatePrice(); }
  form.querySelectorAll(".next-step").forEach(b=>b.addEventListener("click",()=> {
    const required = [...steps[current].querySelectorAll("input,select,textarea")].filter(x=>x.required);
    if (required.some(x=>!x.reportValidity())) return;
    show(Math.min(3,current+1));
  }));
  form.querySelectorAll(".prev-step").forEach(b=>b.addEventListener("click",()=>show(Math.max(0,current-1))));
  const service = form.querySelector('[name="service"]'), hoursInput = form.querySelector('[name="hours"]');
  const rates = {};
  if (service) [...service.options].forEach(o=>{const m=(o.textContent||"").match(/AED\s*([\d.]+)/i); if(m) rates[o.value]=Number(m[1]);});
  // The selected service's actual price is refreshed from a safe server-rendered data map below.
  const rateMapNode = document.querySelector("#service-rates");
  const rateMap = rateMapNode ? JSON.parse(rateMapNode.textContent) : {};
  function updatePrice() {
    const rate = Number(rateMap[service?.value] || 120), hours = Number(hoursInput?.value || 2);
    const subtotal = rate * hours, discount = subtotal * .20;
    document.querySelector("#rate").textContent = "AED " + rate.toFixed(2);
    document.querySelector("#hours").textContent = hours;
    document.querySelector("#subtotal").textContent = "AED " + subtotal.toFixed(2);
    document.querySelector("#discount").textContent = "− AED " + discount.toFixed(2);
    document.querySelector("#total").textContent = "AED " + (subtotal-discount).toFixed(2);
  }
  service?.addEventListener("change",updatePrice); hoursInput?.addEventListener("input",updatePrice);
});
