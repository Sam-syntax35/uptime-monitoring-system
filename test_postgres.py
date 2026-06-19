import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port="5432",
    database="uptime_monitor_v2",
    user="postgres",
    password="3173"
)

print("CONNECTED")

conn.close()