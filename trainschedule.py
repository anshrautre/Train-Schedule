import requests
def fun():
    global data
    print("*--------------------------------*")
    Tnum=input("Enter Train Number : ")
    print("*--------------------------------*\n")
    if len(Tnum)!=5:
        print("*--------------------------------*")
        print("Write correct train number!")
        fun()
    else:
        data = requests.get(
            f"https://railway-engine.apkscope.workers.dev/v1/train/{Tnum}/status",
            headers={"x-api-key": "rwe1_eyJzdWIiOiI2YWZlZmQ3YWE0YmU4MDM2NjU4YzZlZDkiLCJwbGFuIjoiZnJlZSIsImlhdCI6MTc5NTA5NjE5MSwiZXhwIjoxODI2NjMyMTkxfQ.X1_lxQwjtakIPYHWyl55pQ5ZzieogA43TWh4dGyVRDc", "accept": "application/json"},
        )
        data=data.json()
        if data["status"]=="TRAIN_NOT_FOUND":
            print("*--------------------------------*")
            print("Sorry This Train Data Is Not Unavailable For Todays Date!")
            print("*--------------------------------*\n")
            fun()
        else:
            det()

def det():
    global data
    print("*---------Train Details----------*")
    print(f"Train Name      : {data["data"]["trainName"]}")
    print(f"Train Number    : {data["data"]["trainNumber"]}")
    print(f"Train Date      : {data["data"]["journeyDate"]}")
    print("*---------Stops Details----------*")
    print(f"Total Stops     : {data["data"]["routeProgress"]["totalStops"]}")
    if data["data"]["routeProgress"]["remainingStops"] == 0:
        print(f"Remaining Stops : {data["data"]["routeProgress"]["remainingStops"]}/{data["data"]["routeProgress"]["totalStops"]}")
        print("The Train is Arrived at the Destination!")
    else:
        if data["data"]["routeProgress"]["remainingStops"] == data["data"]["routeProgress"]["totalStops"]:
            print(f"Remaining Stops : {data["data"]["routeProgress"]["remainingStops"]}/{data["data"]["routeProgress"]["totalStops"]}")
            print("The Train is not Started Yet!")
        else:
            print(f"Remaining Stops : {data["data"]["routeProgress"]["remainingStops"]}/{data["data"]["routeProgress"]["totalStops"]}")
            print(f"Completed Stops : {data["data"]["routeProgress"]["completedStops"]}/{data["data"]["routeProgress"]["totalStops"]}")
    print("*--------------------------------*\n")
    option()

def option():
    global data
    print("*--------------------------------*")
    print("|Enter 0 to Change Train Number  |")
    print("|Enter 1 to Running Status       |")
    print("|Enter 2 to Check Origin         |")
    print("|Enter 3 to Check Destination    |")
    print("|Enter 4 to Check Train Deatils  |")
    print("*--------------------------------*")
    a=input("Please Enter OptionS 0 - 3  : ")
    print("*-------------------------------------*\n")
    if a=="0":
        fun()
    if a=="1":
        run()
    if a=="2":
        ori()
    if a=="3":
        des()
    if a=="4":
        det()
    else:
        print("*-------------------------------------*")
        print("Please only enter Options numbers     !")
        print("*-------------------------------------*\n")
        option()

def run():
    print("-----------Running Status-------------*")
    print(f"Running  Status       : {data["data"]["status"]}")
    print("-----------Current Status-------------*")
    print(f"Current  Station Name : {data["data"]["currentStation"]["name"]}")
    print(f"Current  Station Code : {data["data"]["currentStation"]["code"]}")
    print("-----------Previous Status------------*")
    if data["data"]["previousStation"] is None:
        print("The Train is not started yet!")
    else:
        print(f"Previous Station Name : {data["data"]["previousStation"]["name"]}")
        print(f"Previous Station Code : {data["data"]["previousStation"]["code"]}")
    print("-----------Next Status----------------*")
    if data["data"]["nextStation"] is None:
        print("The Train is Already Arrived at the Destination!")
    else:
        print(f"Next Station Name     : {data["data"]["nextStation"]["name"]}")
        print(f"Next Station Code     : {data["data"]["nextStation"]["code"]}")
    print("*-------------------------------------*\n")
    option()
    
def ori():
    print("*-----------Origin Station------------*")
    print(f"Station Name : {data["data"]["origin"]["name"]}")
    print(f"Station Code : {data["data"]["origin"]["code"]}")
    print(data)
    print("*-------------------------------------*\n")
    option()

def des():
    print("*--------Destination Station----------*")
    print(f"Station Name : {data["data"]["destination"]["name"]}")
    print(f"Station Code : {data["data"]["destination"]["code"]}")
    print(f"{data["data"]["routeProgress"]["remainingStops"]} more Stations remaining for the {data["data"]["destination"]["name"]}")
    print("*-------------------------------------*\n")
    option()    

fun()


