class TrafficSignal:
    def __init__(self, road):
        self.road = road
        self.color = "RED"

    def set_green(self):
        self.color = "GREEN"

    def set_red(self):
        self.color = "RED"

signals = {
    "North": TrafficSignal("North"),
    "South": TrafficSignal("South"),
    "East": TrafficSignal("East"),
    "West": TrafficSignal("West")
}

while True:
    print("\n===== Ambulance Priority Traffic System =====")
    print("1. Normal Traffic")
    print("2. Ambulance Emergency")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nNormal Traffic")
        for signal in signals.values():
            signal.set_red()
        signals["North"].set_green()

    elif choice == "2":
        road = input("Enter Ambulance Road (North/South/East/West): ")

        if road in signals:
            for signal in signals.values():
                signal.set_red()

            signals[road].set_green()

            print("\nEmergency Activated!")

        else:
            print("Invalid Road")

    elif choice == "3":
        break

    else:
        print("Invalid Choice")

    print("\nTraffic Signal Status:")
    for signal in signals.values():
        print(signal.road, ":", signal.color)