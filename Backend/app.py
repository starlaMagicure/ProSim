from physics import (calc_vel,calc_ftime,calc_posn,calc_range,max_height,gen_trajectory)

import os
from flask import Flask, request, send_from_directory
from flask_cors import CORS

#app = Flask(__name__) #create application
app = Flask(__name__, static_folder="../Frontend", static_url_path="")
CORS(app)
@app.route("/") #decorator - connects url "/" is home page... runs the fxn right below it
def home():
    #return "Welcome to ProSim - projectile simulator" #homepage
    return send_from_directory(app.static_folder, "index.html")


@app.route("/about")
def about():
    return("2D projectile simulator - change parameters and see the projectile's motion and trajectory ")

@app.route("/test", methods = ["GET"]) #GET opens a certain webpage when requested POST send data to server from page
def test():
    return "GET request"

@app.route("/simulate", methods=["POST"])
def simulate():
    #get all input values in the dictionary
    data = request.get_json()
    #extract individual values from this dictionary
    speed = data["speed"]
    angle = data["angle"]
    height = data["height"]
    gravity = data.get("gravity",9.81)
    #use the functions to calculate the values
    vx,vy= calc_vel(speed,angle)
    flight_time = calc_ftime(vy,height,gravity)
    maxi_height = max_height(vy,height,gravity)
    h_range = calc_range(vx,flight_time)
    trajectory = gen_trajectory(vx,vy,height,gravity)


    #send these values to frontend

    return {
        "flight_time":round(flight_time,3),
        "max_height": round(maxi_height,3),
        "range": round(h_range,3),
        "trajectory" : trajectory
    }



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
   # app.run(host="127.0.0.1", port=5000, debug=False)
    #app.run(debug=True) #autoReload





