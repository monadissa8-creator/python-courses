def shutdown():
    answer=input("Do you want to shut down ?")
    if answer == "yes":
        print("shutting down")
    elif answer == "no":
        print("Abort shutdown")
    else:
        print("sorry, I didn't understand  you")
shutdown()

