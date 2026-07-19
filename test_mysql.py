#建立联系
import pymysql
conn = pymysql.connect(
    host='localhost',
    user='root',
    password='pl1357900',
    database='student',
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)
cursor = conn.cursor()
sql = "SELECT * FROM new_table"

try:
    cursor.execute(sql)
    
    results = cursor.fetchall()
    
    print("I succeeded！查到的数据如下：\n" + "-"*30)
    
    for row in results:
        print(f"学号: {row['student_id']} | 姓名: {row['student_name']} | 身高: {row['student_hight']}")
        
except Exception as e:
    print(f"If wrong，the information is: {e}")
    
finally:
    cursor.close()
    conn.close()
    print("-" * 30 + "\n数据库连接关闭。")





