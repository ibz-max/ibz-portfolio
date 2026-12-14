
// LIVE CLOCK

function updateClock() {
  const clock = document.getElementById("live-clock");

  const now = new Date();

  clock.textContent = now.toLocaleTimeString("en-GB", {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit"
  });
}

updateClock();
setInterval(updateClock, 1000);


// ANIMATED GALAXY STARFIELD

const canvas = document.getElementById("starfield");
const ctx = canvas.getContext("2d");

let stars = [];

function resizeCanvas() {
  const pixelRatio = Math.min(window.devicePixelRatio || 1, 2);

  canvas.width = window.innerWidth * pixelRatio;
  canvas.height = window.innerHeight * pixelRatio;

  canvas.style.width = window.innerWidth + "px";
  canvas.style.height = window.innerHeight + "px";

  ctx.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);

  const starCount = window.innerWidth < 600 ? 65 : 120;

  stars = Array.from({ length: starCount }, () => ({
    x: Math.random() * window.innerWidth,
    y: Math.random() * window.innerHeight,
    size: Math.random() * 1.4 + 0.3,
    speed: Math.random() * 0.18 + 0.04,
    opacity: Math.random() * 0.6 + 0.2,
    twinkle: Math.random() * 0.02 + 0.005
  }));
}

function animateStars() {
  ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);

  stars.forEach(star => {
    star.opacity += star.twinkle;

    if (star.opacity > 0.9 || star.opacity < 0.2) {
      star.twinkle *= -1;
    }

    ctx.beginPath();
    ctx.arc(star.x, star.y, star.size, 0, Math.PI * 2);

    ctx.fillStyle = `rgba(195, 155, 255, ${star.opacity})`;
    ctx.shadowBlur = 8;
    ctx.shadowColor = "#9855ff";
    ctx.fill();
    ctx.shadowBlur = 0;

    star.y -= star.speed;

    if (star.y < 0) {
      star.y = window.innerHeight;
      star.x = Math.random() * window.innerWidth;
    }
  });

  requestAnimationFrame(animateStars);
}

resizeCanvas();

window.addEventListener("resize", resizeCanvas);

animateStars();
