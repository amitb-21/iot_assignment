# MQTT Protocol Simulation

## 📁 Files Included

* `diagram.json` – Circuit Layout
* `main.py` – Driver Code
* `README.md` – Documentation

---

## 🧩 Topic Tree

```
mqtt-grp13/
│
├── sensors
│
├── led/
│   ├── red
│   └── green
```

---

## 💻 Broker Commands

### Subscribe to sensor data

```
mosquitto_sub -h test.mosquitto.org -t "mqtt-grp13/sensors"
```

### Turn ON Red LED

```
mosquitto_pub -h test.mosquitto.org -t "mqtt-grp13/led/red" -m "on"
```

### Turn OFF Red LED

```
mosquitto_pub -h test.mosquitto.org -t "mqtt-grp13/led/red" -m "off"
```

### Turn ON Green LED

```
mosquitto_pub -h test.mosquitto.org -t "mqtt-grp13/led/green" -m "on"
```

### Turn OFF Green LED

```
mosquitto_pub -h test.mosquitto.org -t "mqtt-grp13/led/green" -m "off"
```

---

## 🖼️ Screenshots
![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)
---
