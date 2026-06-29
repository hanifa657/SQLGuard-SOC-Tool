import sqlite3


def create_database():

    """
    Creates the SQLite database.

    This function creates a users table
    and inserts sample login accounts
    for testing the SQL injection demo.
    """

    try:

        connection = sqlite3.connect(
            "database/users.db"
        )

        cursor = connection.cursor()


        # Create users table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY,

            username TEXT,

            password TEXT

        )
        """)



        # Sample users
        users = [

            ("admin", "admin123"),

            ("john", "password123"),

            ("alice", "alicepass")

        ]



        cursor.executemany(
            """
            INSERT INTO users(username,password)

            VALUES(?,?)

            """,

            users

        )



        connection.commit()

        connection.close()


        print("[+] Database created successfully")

        print("[+] Sample users inserted")



    except Exception as error:


        print(
            "[ERROR]",
            error
        )





if __name__ == "__main__":

    create_database()