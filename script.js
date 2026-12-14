
function updateClock() {
    const clock = document.getElementById("clock");
    const now = new Date();

    clock.textContent = now.toLocaleTimeString("en-GB");
}

updateClock();
setInterval(updateClock, 1000);
