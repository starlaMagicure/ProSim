//setting up all consts needed
const simulatebutton = document.getElementById("simulatebutton");
const output = document.getElementById("output");
const planet = document.getElementById("planet");
const gravityDisplay = document.getElementById("gravityDisplay");
const canvas = document.getElementById("trajectoryCanvas");
const ctx = canvas.getContext("2d");
const zoom = document.getElementById("zoom");

let currentTrajectory = [];
let animationIndex = 0;
let animationFrameId = null;

planet.addEventListener("change", function () {
    gravityDisplay.textContent = planet.value; //gravity display according to planet selected
});


// Trajectory drawing + animation 
function drawTrajectory() {

    const trajectory = currentTrajectory;

    
    if (trajectory.length === 0) return;

    if (animationFrameId != null){
        cancelAnimationFrame(animationFrameId);
        animationFrameId = null;
    }

    const scale = Number(zoom.value);
    const originX = 60;
    const groundY= canvas.height-45;
    
    const highestPoint = trajectory.reduce((max,point)=>
    point.y >max.y ?point:max
);
const landingPoint = trajectory[trajectory.length - 1];

    if (animationIndex >= trajectory.length){
        animationIndex = trajectory.length -1;
    }


    function animate() {

        ctx.clearRect(0, 0, canvas.width, canvas.height);

        // Draw the complete trajectory (old ver)
        // ctx.beginPath();

        // trajectory.forEach((point, i) => {

        //     const x = 50 + point.x * scale;
        //     const y = canvas.height - 50 - point.y * scale;

        //     if (i === 0) {
        //         ctx.moveTo(x, y);
        //     } else {
        //         ctx.lineTo(x, y);
        //     }
        // });

        // ctx.strokeStyle = "red";
        // ctx.lineWidth =2.5;
        // ctx.stroke();

      
        // const point = trajectory[animationIndex];

        // const ballX = 50 + point.x * scale;
        // const ballY = canvas.height - 50 - point.y * scale;

        // ctx.beginPath();
        // ctx.arc(ballX,ballY, 7,0, Math.PI* 2);

        // ctx.fillStyle = "blue";
        // ctx.fill();
        
        //New ver with other axes

        ctx.beginPath();
        ctx.moveTo(originX,15);
        ctx.lineTo(originX,groundY);
        ctx.lineTo(canvas.width - 20, groundY);
        ctx.strokeStyle = "black";
        ctx.lineWidth = 2;
        ctx.stroke();

        //Axix labelling
        ctx.fillStyle = "black";
        ctx.font = "14px Arial";
        ctx.fillText("Height (m)",10,15);
        ctx.fillText("Range (m)",canvas.width-100,groundY+30);

        const peakX = originX + highestPoint.x * scale;
        const peakY = groundY - highestPoint.y * scale;

        ctx.setLineDash([6,5]);
        ctx.beginPath();
        ctx.moveTo(originX,peakY);
        ctx.lineTo(peakX, peakY);
        ctx.strokeStyle = "green";
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.fillText(
            `Max height: ${highestPoint.y.toFixed(2)}m`,
            originX+10,
            peakY-8
        );

        //Now for range:
        const landingX = originX + landingPoint.x * scale ;
        ctx.beginPath();
        ctx.moveTo(originX,groundY+12);
        ctx.lineTo(landingX,groundY + 12);
        ctx.strokeStyle = "blue";
        ctx.stroke();

        ctx.fillText(
            `Range: ${landingPoint.x.toFixed(2)}m`,
            (originX + landingX)/2,
            groundY + 28
        );

        //Total trajectory 
        ctx.beginPath();
        trajectory.forEach((point, i) => {

            const x = originX + point.x * scale;
            const y = groundY - point.y * scale;

            if (i === 0) {
                ctx.moveTo(x, y);
            } else {
                ctx.lineTo(x, y);
            }
        });

        ctx.strokeStyle = "red";
        ctx.lineWidth =2.5;
        ctx.stroke();

        //moving the projectile ball
        const point = trajectory[animationIndex];
        const ballX = originX +point.x * scale;
        const ballY = groundY - point.y*scale;
        ctx.beginPath();
        ctx.arc(ballX,ballY,7,0,Math.PI *2);
        ctx.fillStyle = "blue";
        ctx.fill();


        if (animationIndex < trajectory.length - 1) {
            animationIndex++;
            
        } else{
            animationIndex = 0;
        }
        animationFrameId= requestAnimationFrame(animate);
    }

    animate();
}


// Simulate button
simulatebutton.addEventListener("click", async function () {

    const speed = Number(document.getElementById("speed").value);
    const angle = Number(document.getElementById("angle").value);
    const height = Number(document.getElementById("height").value);
    const gravity = Number(planet.value);

    const inputData = {
        speed: speed,
        angle: angle,
        height: height,
        gravity: gravity
    };

    try {

        const response = await fetch("http://127.0.0.1:5000/simulate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(inputData)
        });

        const results = await response.json();

        
        currentTrajectory = results.trajectory;
animationIndex = 0;

        // Showing the results values
        output.innerHTML = `
            <p>Flight Time: ${results.flight_time} s</p>
            <p>Maximum Height: ${results.max_height} m</p>
            <p>Horizontal Range: ${results.range} m</p>
        `;

        // Drawing trajectory on canvas
        drawTrajectory();

        console.log(currentTrajectory);

    } catch (error) {
        output.textContent = "ERROR";
        console.error(error);
    }
});

zoom.addEventListener("input", function(){
    drawTrajectory();
})