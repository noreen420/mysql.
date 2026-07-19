import pymysql

class MySqlHelper:
    def __init__(self, host, user, password, database, charset='utf8mb4'):
        self.conn = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            charset=charset,
            cursorclass=pymysql.cursors.DictCursor
        )
        self.cursor = self.conn.cursor()

    def execute_query(self, sql, params=None):
        try:
            self.cursor.execute(sql, params)
            return self.cursor.fetchall()
        except Exception as e:
            print(f"查询失败: {e}")
            return None

    def execute_update(self, sql, params=None):
        try:
            affected_rows = self.cursor.execute(sql, params)
            self.conn.commit()  
            return affected_rows
        except Exception as e:
            self.conn.rollback()  
            print(f"更新失败: {e}")
            return 0

    def close(self):
        self.cursor.close()
        self.conn.close()