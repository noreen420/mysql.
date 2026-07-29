import requests
from bs4 import BeautifulSoup
import time 
import re
from mysql_helper import MySqlHelper

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
}

def fetch_movies():
    movie_list = []
    
    for i in range(4):
        url = f'https://movie.douban.com/top250?start={i * 25}'
        print(f"正在抓取: {url}")
        
        response = requests.get(url, headers=HEADERS)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            parse_html(soup, movie_list)
        else:
            print(f"请求失败，状态码: {response.status_code}")
            
        time.sleep(2)
        
    return movie_list

def parse_html(soup, movie_list):
    items = soup.select('.item')
    
    for item in items:
        # 1. 基础信息
        rank = item.select_one('.pic em').text
        title = item.select_one('.info .title').text
        rating = item.select_one('.rating_num').text
        
        match = re.search(r'(\d+)人评价', item.text)
        rating_count = match.group(1) if match else "0"
        

        # 2.(年份 / 国家 / 类型)
        bd_p = item.select_one('.bd p:not([class])').text
        
        info_parts = bd_p.strip().split('\n')[1].split('/')
        
        if len(info_parts) >= 3:
            release_year = info_parts[0].strip()
            country = info_parts[1].strip()
            genre = info_parts[2].strip()
        else:
            release_year, country, genre = ("", "", "")

        movie_data = {
            'rank': int(rank),
            'title': title,
            'release_year': int(release_year) if release_year.isdigit() else 0,
            'country': country,
            'genre': genre,
            'rating': float(rating),
            'rating_count': int(rating_count) if rating_count else 0 
        }
        
        movie_list.append(movie_data)

if __name__ == '__main__':
    movies = fetch_movies()
    print(f"成功抓取 {len(movies)} 条电影数据")
    
    if movies:
        print("准备开始存入数据库...")
        
        db = MySqlHelper(
            host='127.0.0.1', 
            user='root', 
            password='pl1357900',  
            database='movie_db'         
        ) 
        
        sql = """
            INSERT INTO douban_top100 
            (movie_rank, title, release_year, country, genre, rating, rating_count) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        success_count = 0
        for m in movies:
            params = (
                m['rank'], 
                m['title'], 
                m['release_year'], 
                m['country'], 
                m['genre'], 
                m['rating'], 
                m['rating_count']
            )
            
            try:
                db.execute_update(sql, params) 
                success_count += 1
            except Exception as e:
                print(f"插入 {m['title']} 时发生错误: {e}")
                
        print(f" {success_count} 条数据存入 MySQL。")
        db.close()