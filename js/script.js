document.addEventListener("DOMContentLoaded", () => {
  // Fullscreen for iframes
  document.querySelectorAll(".pantalla").forEach(container => {
    const icon = container.querySelector(".fullscreen-icon");
    if (!icon) return;
    const iframe = container.querySelector("iframe");
    if (!iframe || !iframe.src || iframe.src.trim() === "") {
      icon.style.display = "none";
      return;
    }
    icon.addEventListener("click", () => {
      if (document.fullscreenElement) {
        document.exitFullscreen();
      } else if (iframe.requestFullscreen) {
        iframe.requestFullscreen();
      } else if (iframe.webkitRequestFullscreen) {
        iframe.webkitRequestFullscreen();
      } else if (iframe.msRequestFullscreen) {
        iframe.msRequestFullscreen();
      }
    });
  });
});
