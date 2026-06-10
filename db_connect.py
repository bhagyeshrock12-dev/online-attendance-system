import oracledb

# Oracle Instant Client path
oracledb.init_oracle_client(
    lib_dir=r"C:\oracle\instantclient_23_0"
)

# Database connection
connection = oracledb.connect(
    user="scott",
    password="tiger",
    host="127.0.0.1",
    port=1521,
    service_name="orcldee"
)

print("Database connected successfully!")

# Test query
cursor = connection.cursor()

cursor.execute("SELECT * FROM students")

for row in cursor:
    print(row)