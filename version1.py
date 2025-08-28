import time

def UserInput():
    inputTime = input("Enter time in HH:MM:SS (24 hrs format) only:\n")
    try:
        hourStr,minStr,secStr=inputTime.split(":")
        mytime = (int(hourStr),int(minStr),int(secStr))
    except ValueError:
        print("Invalid time format. Please use HH:MM:SS.")
        UserInput()
    finally:
        print("~"*100)
        return mytime

def Alarm(alarmTime):
    while True:
        currentTime = time.localtime()
        t = (currentTime[3],currentTime[4],currentTime[5])
        if alarmTime == t:
            print("Alarm Rung")
            print("The time has came")
            break
    

def main():
    alarm = UserInput()
    Alarm(alarm)

if __name__ == "__main__":
    main()