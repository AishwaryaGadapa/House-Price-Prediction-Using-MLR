from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    bedrooms = float(request.form['bedrooms'])
    bathrooms = float(request.form['bathrooms'])
    sqft = float(request.form['sqft_living'])
    floors = float(request.form['floors'])
    yr_built = float(request.form['yr_built'])

    price = (50000 * bedrooms) + (30000 * bathrooms) + (150 * sqft) + (20000 * floors) + (500 * (yr_built - 1950))

    return render_template('index.html', prediction_text=f"Predicted House Price: $ {price:,.0f}")

if __name__ == '__main__':
    app.run(debug=True)