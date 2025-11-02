from umqtt.simple import MQTTClient
from machine import Pin, ADC
import network, ujson, time

MQTT_BROKER = "test.mosquitto.org"
SENSOR_TOPIC = "mqtt-grp13/sensors"
LED_RED_TOPIC = "mqtt-grp13/led/red"
LED_GREEN_TOPIC = "mqtt-grp13/led/green"
CLIENT_ID = "mark-mqtt-grp13"

ldr = ADC(Pin(33))
ldr.atten(ADC.ATTN_11DB)  
pir_sensor = Pin(32, Pin.IN)
led_red = Pin(23, Pin.OUT)
led_green = Pin(22, Pin.OUT)

def connect_wifi():
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    wifi.connect('Wokwi-GUEST', '')
    while not wifi.isconnected():
        time.sleep(1)
    print("WiFi Connected:", wifi.ifconfig())
    return True

def message_callback(topic, msg):
    try:
        topic, msg = topic.decode(), msg.decode().lower()
        print(f"{topic}: {msg}")

        if topic == LED_RED_TOPIC:
            if msg == "on":
                led_red.value(1)
            elif msg == "off":
                led_red.value(0)
            else:
                print("Unknown RED LED command")

        elif topic == LED_GREEN_TOPIC:
            if msg == "on":
                led_green.value(1)
            elif msg == "off":
                led_green.value(0)
            else:
                print("Unknown GREEN LED command")

    except Exception as e:
        print(f"Message Callback Error: {e}")

def connect_mqtt():
    try:
        client = MQTTClient(CLIENT_ID, MQTT_BROKER, port=1883)
        client.set_callback(message_callback)
        client.connect()
        client.subscribe(LED_RED_TOPIC)
        client.subscribe(LED_GREEN_TOPIC)
        print("MQTT Connected & Subscribed")
        return client
    except Exception as e:
        print(f"MQTT Connection Error: {e}")
        return None

def read_sensors():
    try:
        light_value = ldr.read()
        motion = pir_sensor.value()
        data = {
            "light": light_value,
            "motion": "detected" if motion else "none",
            "timestamp": time.time()
        }
        return data
    except Exception as e:
        print(f"Sensor Read Error: {e}")
        return None

def main():
    if not connect_wifi():
        print("Failed to connect to WiFi!")
        return

    try:
        client = connect_mqtt()
        if not client:
            print("Failed to connect to MQTT!")
            return
    except Exception as e:
        print(f"MQTT Setup Error: {e}")
        return

    led_red.value(0)
    led_green.value(0)

    while True:
        try:
            client.check_msg()
            data = read_sensors()
            if data:
                payload = ujson.dumps(data)
                client.publish(SENSOR_TOPIC, payload)
                print("Published:", payload)
            time.sleep(5)
        except KeyboardInterrupt:
            print("\nShutting down...")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(1)

if __name__ == "__main__":
    main()
