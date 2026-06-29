import logging



# Configure security log file

logging.basicConfig(

    filename="logs/security.log",

    level=logging.INFO,

    format="%(asctime)s | %(levelname)s | %(message)s"

)





def log_event(message):

    """
    Saves security events into a log file.

    SOC analysts use logs to investigate
    attacks and suspicious activity.
    """

    try:


        logging.info(message)



    except Exception as error:


        print(
            "[Logging Error]",
            error
        )