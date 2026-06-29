device_status = "active"
temperature = 34


if device_status == "active":
    if temperature > 35:
        print(f"high temperature")
    else:
        print(f"normal temperature")
else:
    print(f"device is offline")
