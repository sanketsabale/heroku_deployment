from flask import Flask, request,  render_template
import pickle
import numpy as np
app = Flask(__name__)
# load the train model
model = pickle.load(open('model/model.pkl','rb'))
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/predict', methods=['POST'])
def predict():
    feature = float(request.form['feature'])
    data = np.array([[feature]])
    prediction = model.predict(data)[0]
    result = "Pass" if prediction ==1 else "Fail"
    return render_template('index.html', prediction_text =f"Prediction: {result}")
if __name__ == "__main__":
    app.run(debug = True)