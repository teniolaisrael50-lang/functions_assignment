from datetime import datetime

def personalised(func):
    def wrapper(name):
        hour = datetime.now().hour

        if hour < 12:
            print("Good morning", name)
        elif hour < 18:
            print("Good afternoon", name)
        else:
            print("Good evening", name)

        func(name)

    return wrapper


@personalised
def greeter(name):
    print("How are you today?")


greeter("John")
