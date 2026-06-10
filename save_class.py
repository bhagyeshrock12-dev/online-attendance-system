import oracledb
from datetime import datetime

oracledb.init_oracle_client(
    lib_dir=r"C:\Users\Bhagyesh\Downloads\instantclient-basic-windows.x64-23.26.1.0.0\instantclient_23_0"
)

connection = oracledb.connect(
    user="scott",
    password="tiger",
    dsn="localhost/orcldee"
)

cursor = connection.cursor()

cursor.execute("""
    INSERT INTO class_sessions
    VALUES (
        1,
        'Bhagyesh',
        'Python',
        :1
    )
""", [datetime.now()])

connection.commit()

print("Class saved successfully!")

cursor.close()
connection.close()