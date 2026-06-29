from colorama import Fore, init


from modules.vulnerable import vulnerable_login

from modules.secure import secure_login

from modules.detector import detect_attack


from modules.logger import log_event



init()





def show_banner():

    """
    Displays application title.
    """


    print(

        Fore.CYAN +

        """

================================

        SQLGuard SOC Tool

 SQL Injection Detection Lab

================================

        """

    )







def vulnerable_test():

    """
    Runs vulnerable login simulation.
    """



    username = input(
        "Username: "
    )


    password = input(
        "Password: "
    )




    risk = detect_attack(username)




    if risk == "HIGH":


        print(

        Fore.RED +

        "[!] SQL Injection Pattern Detected"

        )





    result = vulnerable_login(

        username,

        password

    )




    if result:


        print(

        Fore.RED +

        "[+] Login Successful (Vulnerable)"

        )


    else:


        print(

        Fore.YELLOW +

        "[-] Login Failed"

        )









def secure_test():

    """
    Runs secure login simulation.
    """


    username=input(
        "Username: "
    )


    password=input(
        "Password: "
    )



    result = secure_login(

        username,

        password

    )



    if result:


        print(

        Fore.GREEN +

        "[+] Secure Login Successful"

        )


    else:


        print(

        Fore.GREEN +

        "[-] Attack Blocked"

        )









def main():


    while True:



        show_banner()



        print(

        """

1. Test Vulnerable Login

2. Test Secure Login

3. Exit


        """

        )



        choice=input(
            "Select option: "
        )




        if choice=="1":


            vulnerable_test()



        elif choice=="2":


            secure_test()



        elif choice=="3":


            print("Exiting...")

            break



        else:


            print(

            Fore.RED +

            "Invalid choice"

            )






if __name__=="__main__":

    main()