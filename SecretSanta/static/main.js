export function createFlake() {
    const flake = document.createElement('div');
    flake.className = 'flake';
    flake.style.left = Math.random() * window.innerWidth + 'px';
    flake.style.fontSize = (Math.random() * 20 + 10) + 'px';
    flake.style.animationDuration = (Math.random() * 5 + 8) + 's';
    flake.style.zIndex = '9999';
    flake.textContent = '❄️';
    document.body.appendChild(flake);

    setTimeout(() => flake.remove(), parseFloat(flake.style.animationDuration) * 1000);
}

 export function fallConfetti() {
    confetti({
        particleCount: 8,
        angle: 90,
        spread: 90,
        startVelocity: 50,
        ticks: 800,
        origin: { x: Math.random(), y: -0.1 }
    });
}

