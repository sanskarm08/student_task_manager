import mysql.connector

# Database connection details

def get_database_connection():
    connection = mysql.connector.connect(
        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "36PunBFRC1CMTzx.root",
        password = "krLKT22TDq9Tt72V",
        database = "student_task_manager",
        port = 4000

    )
    return connection