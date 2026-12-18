// Keep the Sphinx button and its ClipboardJS fallback for offline readers.
document.addEventListener("DOMContentLoaded", () => {
  for (const block of document.querySelectorAll(".agent-map, details.agent-page")) {
    const button = block.querySelector("button.copybtn");
    const summary = block.querySelector("summary");
    const heading = summary || block.closest("section")?.querySelector("h2");
    if (!button || !heading) continue;

    const english = document.documentElement.lang === "en" || block.classList.contains("agent-en");
    const label = english ? "Copy for Agent" : "复制给 Agent";
    button.type = "button";
    button.classList.remove("o-tooltip--left");
    button.classList.add("agent-copy");
    button.setAttribute("aria-label", label);
    heading.classList.add("agent-heading");
    heading.insertBefore(button, heading.querySelector(".sd-summary-state-marker"));

    if (!navigator.clipboard?.writeText) {
      button.classList.add("agent-fallback");
      continue;
    }
    const pre = block.querySelector("pre");
    const status = document.createElement("span");
    status.setAttribute("role", "status");
    status.textContent = label;
    button.append(status);
    let reset;
    button.addEventListener("click", async (event) => {
      // Avoid a second copy from the plugin's delegated event handler.
      event.stopPropagation();
      event.preventDefault();
      clearTimeout(reset);
      try {
        await navigator.clipboard.writeText(pre.textContent.replace(/\n$/, ""));
        status.textContent = english ? "Copied!" : "已复制";
      } catch {
        if (summary) block.open = true;
        status.textContent = english ? "Select text to copy" : "请手动复制";
      }
      reset = setTimeout(() => { status.textContent = label; }, 2000);
    });
  }
});
