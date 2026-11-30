import streamlit as st
import streamlit.components.v1 as components


def animated_background():

    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        html, body {
            margin: 0;
            padding: 0;
            overflow: hidden;
            background: transparent;
        }

        canvas {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            pointer-events: none;
        }
    </style>
    </head>

    <body>

    <canvas id="network"></canvas>

    <script>
        const frame = window.frameElement;

        // Positionner le background derrière l'interface
        frame.style.position = "fixed";
        frame.style.top = "0";
        frame.style.left = "0";
        frame.style.width = "100vw";
        frame.style.height = "100vh";
        frame.style.zIndex = "0";
        frame.style.pointerEvents = "none";
        frame.style.border = "none";

        const canvas = document.getElementById("network");
        const ctx = canvas.getContext("2d");

        let particles = [];
        const numberOfParticles = 100;

        function resizeCanvas() {
            const ratio = window.devicePixelRatio || 1;

            canvas.width = window.innerWidth * ratio;
            canvas.height = window.innerHeight * ratio;

            ctx.setTransform(ratio, 0, 0, ratio, 0, 0);

            createParticles();
        }

        class Particle {
            constructor() {
                this.x = Math.random() * window.innerWidth;
                this.y = Math.random() * window.innerHeight;

                this.vx = (Math.random() - 0.5) * 0.7;
                this.vy = (Math.random() - 0.5) * 0.7;

                this.radius = Math.random() * 2 + 1;
            }

            move() {
                this.x += this.vx;
                this.y += this.vy;

                if (this.x < 0 || this.x > window.innerWidth)
                    this.vx *= -1;

                if (this.y < 0 || this.y > window.innerHeight)
                    this.vy *= -1;
            }

            draw() {
                ctx.beginPath();

                ctx.arc(
                    this.x,
                    this.y,
                    this.radius,
                    0,
                    Math.PI * 2
                );

                ctx.fillStyle = "#00d9ff";
                ctx.shadowBlur = 12;
                ctx.shadowColor = "#00d9ff";

                ctx.fill();

                ctx.shadowBlur = 0;
            }
        }

        function createParticles() {
            particles = [];

            for (let i = 0; i < numberOfParticles; i++) {
                particles.push(new Particle());
            }
        }

        function connectParticles() {

            for (let i = 0; i < particles.length; i++) {

                for (let j = i + 1; j < particles.length; j++) {

                    const dx = particles[i].x - particles[j].x;
                    const dy = particles[i].y - particles[j].y;

                    const distance = Math.sqrt(dx * dx + dy * dy);

                    if (distance < 150) {

                        const opacity = 1 - distance / 150;

                        ctx.beginPath();

                        ctx.moveTo(
                            particles[i].x,
                            particles[i].y
                        );

                        ctx.lineTo(
                            particles[j].x,
                            particles[j].y
                        );

                        ctx.strokeStyle =
                            `rgba(0, 180, 255, ${opacity * 0.35})`;

                        ctx.lineWidth = 0.8;
                        ctx.stroke();
                    }
                }
            }
        }

        function animate() {

            ctx.clearRect(
                0,
                0,
                window.innerWidth,
                window.innerHeight
            );

            particles.forEach(particle => {
                particle.move();
                particle.draw();
            });

            connectParticles();

            requestAnimationFrame(animate);
        }

        window.addEventListener("resize", resizeCanvas);

        resizeCanvas();
        animate();

    </script>

    </body>
    </html>
    """, height=0, scrolling=False)