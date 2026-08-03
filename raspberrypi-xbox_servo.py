from evdev import InputDevice, ecodes
import requests

gamepad = InputDevice('/dev/input/event10')  # změň na Xbox event

ESP_IP = "192.168.1.118"  # IP ESP32

for event in gamepad.read_loop():

    if event.type == ecodes.EV_ABS:
        # levá páčka X
        if event.code == 0:
            value = event.value

            # převod hodnoty páčky na 0-180°
            angle = 180 -  int(value / 65535 * 180)

            print("Servo:", angle)

            requests.get(
                f"http://{ESP_IP}/{angle}",
                timeout=1
            )
