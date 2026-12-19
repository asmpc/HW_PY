from time import sleep

counter = 1
while True:
    print(counter)
    counter += 1
    sleep(1)
    if counter == 300:
        break