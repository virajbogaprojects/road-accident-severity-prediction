from flask import Flask, request, render_template
import pickle
import pandas as pd
import os

# Load the pre-trained model
MODEL_PATH = 'model/brcf.pkl'
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

app = Flask(__name__, template_folder='templates')

@app.route('/', methods=['GET', 'POST'])
def main():
    if request.method == 'GET':
        return render_template('index.html', result=None)
    
    if request.method == 'POST':
        try:
            # Fetch data from form
            day_of_week = int(request.form['day_of_week'])
            latitude = float(request.form['latitude'])
            longitude = float(request.form['longitude'])
            road_type = int(request.form['road_type'])
            vehicle_type = int(request.form['vehicle_type'])
            speed_limit = float(request.form['speed_limit'])

            # -------- SPEED VALIDATION LOGIC --------
            if speed_limit < 0:
                return render_template('index.html', result="invalid")
            elif speed_limit <= 50:
                return render_template('index.html', result=0)
            else:
                return render_template('index.html', result=1)

            # If later you want to use model prediction too,
            # uncomment the below lines:

            # Create input DataFrame
            # input_df = pd.DataFrame([[day_of_week, latitude, longitude, road_type, vehicle_type, speed_limit]],
            #                         columns=['day_of_week', 'latitude', 'longitude', 'road_type', 'vehicle_type', 'speed_limit'])

            # prediction = model.predict(input_df)
            # result = True if prediction[0] == 1 else False
            # return render_template('index.html', result=result)

        except Exception as e:
            return render_template('index.html', result=f"Error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)
