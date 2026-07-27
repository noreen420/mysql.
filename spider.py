import requests
from bs4 import BeautifulSoup
from mysql_helper import MySqlHelper

def get_baidu_top_10():
    url = "https://top.baidu.com/board?tab=realtime"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    }
    
    response = requests.get(url, headers=headers)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")
    
    items = soup.find_all("div", class_="c-single-text-ellipsis")
    
    top_10 = []
    
    for i in range(10):
        rank = i + 1
        title = items[i].text.strip()
        top_10.append((rank, title))
        
    return top_10

def save_to_mysql(data):
    db = MySqlHelper("127.0.0.1", "root", "pl1357900", "student")
    sql = "INSERT INTO baidu_hot_search (`rank`, `title`) VALUES (%s, %s)"
    
    for item in data:
        db.execute_update(sql, item)

if __name__ == "__main__":
    hot_data = get_baidu_top_10()
    save_to_mysql(hot_data)
 
