from dotenv import load_dotenv 
import datetime
import os
import requests

load_dotenv()
API_KEY = os.getenv("API_KEY")
topic=""


#get_news
def get_news(topic):
    url = f"https://newsapi.org/v2/everything?q={topic}&apiKey={API_KEY}"
    response=requests.get(url)
    data=response.json()
    articles=data["articles"]

    for i,articl in enumerate(articles[:5],start=1):
        print("=========================================")
        print(f"{i}.{articl['title']}")
        print("Description :",articl["description"])
        print("Url :",articl["url"])
        print("=========================================")

    return articles



#history_of_news_search save
def history_of_news_search(topic):
    with open("news_search_history.txt","a")as file:
        time=datetime.datetime.now().replace(microsecond=0)
        file.write(f"Time : {time} |Topic : {topic}\n")



#view_history
def view_history():
    with open("news_search_history.txt","r") as file:
        print(file.read())


while True:
    print("==========Menu==========")
    print("1.Search NEWS")
    print("2.Viwe History")
    print("3.Exit")
    choice=input("Enter Your choice: ")
    if choice =="1":
        print("==========Search News=========")
        topic=input("Enter Your topic: ")
        if topic.strip()=="":
            print("Please Enter a topic.")
            continue
        articles=get_news(topic)
        history_of_news_search(topic)
    elif choice =="2":
        try:
            print("==========View History=========")
            view_history()
        except FileNotFoundError :
            print("No history found.")
    elif choice == "3":
        print("Come back when needed.")
        break
    else:
        print("Invalid choice")