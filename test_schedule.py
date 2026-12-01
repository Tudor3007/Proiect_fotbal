import schedule
import time


def salut():
    print("Buna ziua")


schedule.every(2).seconds.do(salut)

while True:
    schedule.run_pending()
    time.sleep(1)