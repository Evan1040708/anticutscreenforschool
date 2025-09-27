import os
print("This is a tool helped you turn off something bad thing in compurter class")
print("chioes: 1. anti shutdown only 2.anti cut and anti shutdown 3.anti cut only")
choies = input("choies:")
def anti_shutdown():
    os.system("shutdown -a")
def antishutdown():
    os.system("taskkill /im Student.exe /F")
while True:
    try:
        if choies == "1":
            while True:
                anti_shutdown()
        elif  choies == "2":
            while True:
                anti_shutdown()
                antishutdown()
        elif choies == "3":
            while True:
                antishutdown()
        else:
            print("invid choies")
    except:
        print("error")
        exit()