from collections import Counter
from database import connect

def trending_item():
    try:
        conn = connect()
        cur = conn.cursor()
        cur.execute("SELECT item FROM orders")
        rows = cur.fetchall()
        conn.close()

        items = [r[0] for r in rows]
        if not items:
            return "No data"
        return Counter(items).most_common(1)[0][0]
    except Exception as e:
        return "No data"
