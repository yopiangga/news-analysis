import google.generativeai as genai
from GoogleNews import GoogleNews
import os
from dotenv import load_dotenv
import json
import pandas as pd
import time
import random

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
genai.configure(api_key=GEMINI_API_KEY)

api = GoogleNews()
api.setlang('id')
api.setperiod('d')
api.setencode('utf-8')

model = genai.GenerativeModel('gemini-2.5-flash-lite')

def setup():
    date = time.strftime("%Y-%m-%d")
    os.makedirs(f'quests/{date}', exist_ok=True)

def get_news():
    api.clear()
    api.search('TNI')
    res_news = api.result()
    return res_news

def analyze_news(news_link):
    p = """
    buatkan analisa dari berita berikut ini.

    {0}

    golongkan menjadi tema 
    sosial | politik | ekonomi | kesehatan | terorisme

    response must to json with format:
        analisa: isi dengan 5w 1h, ringkas 1 paragraf,
        tema: sosial | politik | ekonomi | kesehatan | terorisme,
        sentimen: sentimen terhadap pemerintah dan tni (positif | negatif | neutral)
    
    jika tidak bisa menganalisa, buat analisa dengan format json seperti di atas dengan nilai "tidak bisa menganalisa" pada bagian analisa, tema, dan sentimen.
    """.format(news_link)

    r = model.generate_content(p)

    json_string = r.text
    clean_json_string = json_string.strip("```json\n").strip("```")
    clean_json_string
    json_data = json.loads(clean_json_string)

    return json_data

def main():
    setup()
    news_data = get_news()

    analyzed_data = []
    for news in news_data:
        print(news['title'])
        print(news['link'])
        print('---')
        analysis = analyze_news(news['link'])
        analysis["title"] = news['title']
        analysis["link"] = news['link']
        analysis["media"] = news['media']
        analysis["date"] = news['date']
        analyzed_data.append(analysis)
        time.sleep(random.uniform(10, 15))

    date = time.strftime("%Y-%m-%d")
    with open(f'quests/{date}/analyzed_news.json', 'w') as f:
        json.dump(analyzed_data, f, indent=4)

if __name__ == "__main__":
    main()