import sqlite3

from modules.detector import detect_attack

from modules.logger import log_event




def vulnerable_login(username, password):

    """
    Demonstrates an insecure login system.

    User input is directly added into SQL query.

    This is vulnerable to SQL Injection.
    """



    try:


        # Check if input looks malicious

        risk = detect_attack(username)



        if risk == "HIGH":


            log_event(
                f"SQL Injection attempt detected | Input: {username}"
            )




        connection = sqlite3.connect(
            "database/users.db"
        )


        cursor = connection.cursor()





        # INTENTIONALLY UNSAFE QUERY

        query = f"""

        SELECT *

        FROM users

        WHERE username='{username}'

        AND password='{password}'


        """




        print("\n[DEBUG SQL QUERY]")

        print(query)




        cursor.execute(query)



        result = cursor.fetchone()



        connection.close()



        return result





    except Exception as error:



        log_event(
            f"Database error: {error}"
        )


        return None