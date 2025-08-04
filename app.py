from flask import Flask, render_template_string

games = [
    {"home": "Yankees", "away": "Red Sox", "model": 0.65, "odds": -140},
    {"home": "Dodgers", "away": "Giants", "model": 0.58, "odds": 120},
    {"home": "Braves", "away": "Mets", "model": 0.61, "odds": -110}
]

def implied_prob(odds):
    return 100 / (odds + 100) if odds > 0 else -odds / (-odds + 100)

for g in games:
    g["implied"] = round(implied_prob(g["odds"]), 3)
    g["edge"] = round(g["model"] - g["implied"], 3)

app = Flask(__name__)

@app.route('/')
def dashboard():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>MLB Prediction Dashboard</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { font-family: Arial, sans-serif; padding: 20px; background: #f4f4f4; }
            table { width: 100%; border-collapse: collapse; background: #fff; }
            th, td { padding: 12px; border: 1px solid #ddd; text-align: center; }
            th { background-color: #333; color: white; }
            h2 { text-align: center; }
        </style>
    </head>
    <body>
        <h2>MLB Win Predictions</h2>
        <table>
            <tr><th>Match</th><th>Model %</th><th>Implied %</th><th>Edge</th></tr>
            {% for g in games %}
            <tr>
                <td>{{ g.away }} @ {{ g.home }}</td>
                <td>{{ (g.model * 100) | round(1) }}%</td>
                <td>{{ (g.implied * 100) | round(1) }}%</td>
                <td>{{ (g.edge * 100) | round(1) }}%</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """, games=games)
