def control_motor(speed):
    """Controls the drone's motor speed."""
    print(f"Setting motor speed to {speed}")

def read_sensor_data():
    """Reads synthetic sensor data."""
    return {'altitude': 100, 'temperature': 25}

def stabilize_drone():
    """Applies stabilization logic."""
    sensor_data = read_sensor_data()
    if sensor_data['altitude'] > 90:
        control_motor(50)
    else:
        control_motor(70)

if __name__ == "__main__":
    stabilize_drone()
