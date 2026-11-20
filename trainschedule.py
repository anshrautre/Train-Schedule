import requests
# def fun():
    # global data
    # print("*--------------------------------*")
    # Tnum=input("Enter Train Number : ")
    # print("*--------------------------------*\n")
    # if len(Tnum)!=5:
        # print("*--------------------------------*")
        # print("Write correct train number!")
        # fun()
    # else:
        # data = requests.get(
            # f"https://railway-engine.apkscope.workers.dev/v1/train/{Tnum}/status",
            # headers={"x-api-key": "rwe1_eyJzdWIiOiI2YWZlZmQ3YWE0YmU4MDM2NjU4YzZlZDkiLCJwbGFuIjoiZnJlZSIsImlhdCI6MTc5NTA5NjE5MSwiZXhwIjoxODI2NjMyMTkxfQ.X1_lxQwjtakIPYHWyl55pQ5ZzieogA43TWh4dGyVRDc", "accept": "application/json"},
        # )
        # data=data.json()
        # det()

# def det():
    # global data
    # print("*---------Train Details----------*")
    # print(f"Train Name   : {data["data"]["trainName"]}")
    # print(f"Train Number : {data["data"]["trainNumber"]}")
    # print(f"Train Date   : {data["data"]["journeyDate"]}")
    # print("*--------------------------------*\n")
    # option()

# def option():
    # global data
    # print("*--------------------------------*")
    # print("|Enter 0 to Change Train Number  |")
    # print("|Enter 1 to Running Status       |")
    # print("|Enter 2 to Check Origin         |")
    # print("|Enter 3 to Check Destination    |")
    # print("|Enter 4 to Check Train Deatils  |")
    # print("*--------------------------------*")
    # a=input("Please Enter OptionS 0 - 3  : ")
    # print("*-------------------------------------*\n")
    # if a=="0":
        # fun()
    # if a=="1":
        # run()
    # if a=="2":
        # ori()
    # if a=="3":
        # des()
    # if a=="4":
        # det()
    # else:
        # print("*-------------------------------------*")
        # print("Please only enter Options numbers     !")
        # print("*-------------------------------------*\n")
        # option()

# def run():
    # print("------------running Status------------*")
    # print(f"Running Status : {data["data"]["status"]}")
    # print(f"{data["data"]}")
    # print("*-------------------------------------*\n")
    # option()
    
# def ori():
    # print("*-----------Origin Station------------*")
    # print(f"Station Name : {data["data"]["origin"]["name"]}")
    # print(f"Station Code : {data["data"]["origin"]["code"]}")
    # print("*-------------------------------------*\n")
    # option()

# def des():
    # print("*--------Destination Station----------*")
    # print(f"Station Name : {data["data"]["destination"]["name"]}")
    # print(f"Station Code : {data["data"]["destination"]["code"]}")
    # print("*-------------------------------------*\n")
    # option()    

fun()


