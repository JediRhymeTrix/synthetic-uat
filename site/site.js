"use strict";
for (const group of document.querySelectorAll("[data-choice]")) {
  const options = [...group.querySelectorAll("[data-show]")];
  const feedback = group.querySelector("[role=status]");
  function show(chosen) {
    for (const button of options) {
      const selected = button === chosen;
      button.setAttribute("aria-pressed", String(selected));
      group.querySelector("#" + button.dataset.show).hidden = !selected;
    }
    if (feedback) feedback.textContent = "";
  }
  for (const button of options) button.addEventListener("click", () => show(button));
  show(options.find(b => b.getAttribute("aria-pressed") === "true"));
  for (const button of group.querySelectorAll("[data-copy]")) {
    button.addEventListener("click", async () => {
      const code = button.parentElement.querySelector("code");
      try {
        await navigator.clipboard.writeText(code.textContent);
        feedback.textContent = "Command copied.";
      } catch {
        const range = document.createRange();
        range.selectNodeContents(code);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        feedback.textContent = "Command selected. Use your device’s Copy action.";
      }
    });
  }
}
