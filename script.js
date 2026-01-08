// --- Sounds ---
let correctSound = new Audio("/static/correct.mp3");
let wrongSound = new Audio("/static/wrong.mp3");
let gameOverSound = new Audio("/static/gameover.mp3");

// --- Confetti ---
function launchConfetti() {
    const duration = 3 * 1000;
    const end = Date.now() + duration;

    (function frame() {
        confetti({
            particleCount: 5,
            angle: 60,
            spread: 55,
            origin: { x: 0 },
        });
        confetti({
            particleCount: 5,
            angle: 120,
            spread: 55,
            origin: { x: 1 },
        });

        if (Date.now() < end) {
            requestAnimationFrame(frame);
        }
    })();
}

// --- Play sounds based on message ---
window.onload = function() {
    const message = document.querySelector(".message");
    if (!message) return;

    const text = message.textContent.toLowerCase();

    if (text.includes("correct")) {
        correctSound.play();
        launchConfetti();
    } else if (text.includes("game over")) {
        gameOverSound.play();
    } else if (text.includes("enter exactly")) {
        wrongSound.play();
    }
};
