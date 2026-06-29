import sqlite3

from modules.logger import log_event




def secure_login(username, password):

    """
    Secure login system.

    Uses parameterized SQL queries.

    User input is treated as data,
    not as SQL commands.

    This prevents SQL Injection.
    """



    try:


        connection = sqlite3.connect(

            "database/users.db"

        )


        cursor = connection.cursor()





        # SAFE QUERY

        cursor.execute(

        """

        SELECT *

        FROM users

        WHERE username=?

        AND password=?

        """,


        (

            username,

            password

        )

        )






        result = cursor.fetchone()



        connection.close()



        return result





    except Exception as error:



        log_event(

            f"Secure login database error: {error}"

        )



        return None