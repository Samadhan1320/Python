import schedule
import time
import datetime
def Display():
    print("Jay Ganesh...")

def main():
    print("Task Scheduler: ",datetime.datetime.now())

    schedule.every(5).seconds.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(1)
        
if __name__ == "__main__":
    main()