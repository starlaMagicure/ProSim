
# ProSim — Projectile Simulator
Projectile motion and trajectory simulator where you can interact by inputting values like intial speed, angle, launch height and even select the planet (i.e. different gravity)

## Features
- You input initial velocity, launch angle and height
- Simulations across different planets showing effect of gravity
- Projectile animation showing the ball (projectile)'s speed and trajectory graph
- Adjustable zoom for too small or too large trajectories to fit or easy view
- Displays values of flight time, maximum height and horizontal range
- currently ignoring air drag and other projectile parameters

## Tech Stack
- Python
- Flask
- Json
- HTML
- CSS
- JavaScript
- HTML Canvas

## Running Locally

1. Clone this repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Run the Flask backend:

   python backend/app.py

4. Open the frontend using VS Code Live Server.

## Physics Model

ProSim uses ideal projectile motion equations and assumes no air resistance and doesn't accoount for projectile's material and other physical properties, assuming it to be a spherical body or  a ball.

## License

MIT
