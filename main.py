# main.py

import json
from datetime import datetime, timezone


def iso_to_millis(iso_time):
    """
    Convert ISO timestamp to milliseconds since epoch
    Example:
    2024-01-01T10:00:00Z -> 1704103200000
    """
    dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)


# IMPLEMENT THIS
def convertFromFormat1(jsonObject):
    return {
        "deviceID": jsonObject["deviceID"],
        "timestamp": iso_to_millis(jsonObject["timestamp"]),
        "temperature": jsonObject["temperature"],
        "humidity": jsonObject["humidity"],
        "status": jsonObject["status"]
    }


# IMPLEMENT THIS
def convertFromFormat2(jsonObject):
    return {
        "deviceID": jsonObject["device"]["id"],
        "timestamp": iso_to_millis(jsonObject["time"]),
        "temperature": jsonObject["metrics"]["temp"],
        "humidity": jsonObject["metrics"]["humidity"],
        "status": jsonObject["device"]["status"]
    }


# ---------------- TESTING ---------------- #

def load_json(filename):
    with open(filename, "r") as file:
        return json.load(file)


def run_tests():
    data1 = load_json("data-1.json")
    data2 = load_json("data-2.json")
    expected = load_json("data-result.json")

    result1 = convertFromFormat1(data1)
    result2 = convertFromFormat2(data2)

    assert result1 == expected, "Format1 conversion failed"
    assert result2 == expected, "Format2 conversion failed"

    print("All tests passed successfully!")


if __name__ == "__main__":
    run_tests()