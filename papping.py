import pythonping
from pythonping import ping
import os 
import time
from time import sleep

## first small script pls leave a star if u like it

def papping():
    ip = input("What the ip u wane start papping ")
    times = int(input("How many times u wane pap it type 0 to keep papping "))

    try:
        if times == 0:
            print("Papping started press Ctrl + C to stop it")
            while True:
                response = ping(ip, count=1)

                for r in response._responses:
                    print(f"Reply from {ip}, {r.bytes} bytes in {r.time_elapsed_ms:.2f} ms")
        else:
            response = ping(ip, count=times)

            for r in response._responses:
                print(f"Reply from {ip}, {r.bytes} bytes in {r.time_elapsed_ms:.2f} ms")

    except KeyboardInterrupt:
        print("The pinging was stopped")
        main()

def main():
    x = input('What do you want to do? 1) papping 2) exit: ')

    if x == "1":
        papping()
    elif x == "2":
        print("Going to sleep")
        sleep(2)
        os.close
    else:
        print("Invalid choice")

main()
