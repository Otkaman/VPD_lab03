// Группа: кириллические М и О
const groupPattern = /^М3О-\d{3}БВ-\d{2}$/u;
const phonePattern = /^\+7 \(\d{3}\) \d{3}-\d{2}-\d{2}$/;
// Упрощённое правило: не полная реализация всех допустимых адресов
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const datePattern = /^\d{4}-\d{2}-\d{2}$/;
const fioPattern = /^[А-ЯЁ][а-яё]+(?:-[А-ЯЁ][а-яё]+)? [А-ЯЁ][а-яё]+(?: [А-ЯЁ][а-яё]+)?$/u;

// Regex проверяет форму, Date — смысл (2026-02-31 пройдёт regex, но не эту проверку)
function isRealDate(value) {
  if (!datePattern.test(value)) return false;
  const [y, m, d] = value.split("-").map(Number);
  const date = new Date(Date.UTC(y, m - 1, d));
  return date.getUTCFullYear() === y && date.getUTCMonth() === m - 1 && date.getUTCDate() === d;
}

function isValidUri(value) {
  try { new URL(value); return true; } catch { return false; }
}

const rules = {
  fio: (v) => fioPattern.test(v),
  group: (v) => groupPattern.test(v),
  phone: (v) => phonePattern.test(v),
  email: (v) => emailPattern.test(v),
  date: isRealDate,
  uri: isValidUri,
};

function validateField(id) {
  const input = document.getElementById(id);
  const ok = rules[id](input.value.trim());
  document.getElementById(id + "-msg").textContent = ok ? "✓ верно" : "✗ неверно";
  input.style.outline = ok ? "2px solid green" : "2px solid red";
  return ok;
}

if (typeof document !== "undefined") {
  document.getElementById("form").addEventListener("submit", (event) => {
    event.preventDefault();
    Object.keys(rules).forEach(validateField);
  });
  Object.keys(rules).forEach((id) =>
    document.getElementById(id).addEventListener("input", () => validateField(id))
  );
}

if (typeof module !== "undefined") module.exports = { rules };
