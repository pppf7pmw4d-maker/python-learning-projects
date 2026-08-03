from machine import Pin, PWM
import network
from time import sleep_ms, sleep
import socket

# --- WiFi ---
ssid = "xxxxxxxxx"
password = "xxxxxxxxxxxx"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

if not wlan.isconnected():
    print("Pripojuji k WiFi...")
    wlan.connect(ssid, password)

    while not wlan.isconnected():
        print(".")
        sleep(1)

print("Pripojeno!")
print(wlan.ifconfig())


# --- Servo ---
servo = PWM(Pin(13), freq=50)

current_angle = 90

def set_servo(angle):
    duty = int(26 + (angle / 180) * (128 - 26))
    servo.duty(duty)

def move_servo(target):
    global current_angle

    if target > current_angle:
        for a in range(current_angle, target + 1):
            set_servo(a)
            sleep_ms(5)

    elif target < current_angle:
        for a in range(current_angle, target - 1, -1):
            set_servo(a)
            sleep_ms(5)

    current_angle = target


set_servo(90)


# --- HTTP server ---
server = socket.socket()
server.bind(("0.0.0.0", 80))
server.listen(1)

print("HTTP server ready")

while True:
    conn, addr = server.accept()
    request = conn.recv(1024).decode()

    try:
        angle = int(request.split("/")[1].split(" ")[0])

        if 0 <= angle <= 180:
            print("Servo:", angle)
            move_servo(angle)

    except:
        pass

    conn.send(b"HTTP/1.1 200 OK\r\n\r\nOK")
    conn.close()
