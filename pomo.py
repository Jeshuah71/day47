import time

for label, minutes in [("Work", 25), ("Break", 5)]:
    print(label, "start!")
    time.sleep(minutes * 60)
    print(label, "done!")
