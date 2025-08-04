# MLB Prediction Dashboard

A Flask web dashboard to display MLB win probabilities, implied sportsbook odds, and betting edge.

## 🔧 How to Deploy on Render

1. Create a free account at https://render.com
2. Upload this code to a new GitHub repo
3. Create a new Web Service on Render
4. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `flask run --host=0.0.0.0 --port=10000`
   - **Environment Variable**: `FLASK_APP=app.py`
5. Access your app from any iPhone browser!
