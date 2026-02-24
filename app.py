from flask import Flask
import os
import time
import pandas as pd

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'API is running!'

@app.route('/get-quests')
def get_quests():
    date = time.strftime("%Y-%m-%d")
    df = pd.read_json(f'./quests/{date}/analyzed_news.json')
    return df.to_dict(orient='records')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
