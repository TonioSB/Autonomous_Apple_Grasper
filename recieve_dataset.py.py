# Used on the Host Machine to Receive Tactile Data from RPi

import socket
import numpy as np
import matplotlib.pyplot as plt
import os

# Network Configuration
HOST = '0.0.0.0'  # Listen on all available interfaces
PORT = 65432

# Data Parameters
NUM_VALUES = 50
NUM_SENSORS = 16
DATA_TYPE = np.float64  # Keep float64, since everything has worked fine
BYTES_PER_VALUE = np.dtype(DATA_TYPE).itemsize  # 8 bytes per float64
EXPECTED_BYTES = NUM_SENSORS * NUM_VALUES * BYTES_PER_VALUE

def receive_data():
    """ Receives tactile sensor data from the Raspberry Pi """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allow port reuse
        s.bind((HOST, PORT))
        s.listen()
        print('✅ Ready to receive data...')
        conn, addr = s.accept()

        with conn:
            print(f'🔗 Connected by {addr}')
            received_data = b""
            while len(received_data) < EXPECTED_BYTES:
                chunk = conn.recv(EXPECTED_BYTES - len(received_data))
                if not chunk:
                    print("⚠️ Connection closed before receiving full data.")
                    break
                received_data += chunk

            # Ensure we received the expected amount of data
            if len(received_data) != EXPECTED_BYTES:
                print(f"❌ Incomplete data received: {len(received_data)} bytes (Expected: {EXPECTED_BYTES})")
                return None

            received_array = np.frombuffer(received_data, dtype=DATA_TYPE).reshape((NUM_SENSORS, NUM_VALUES))
            print(f"✅ Successfully received data: {received_array.shape}")
    return received_array


# Receive Data
data = receive_data()
if data is None:
    print("❌ No valid data received. Exiting.")
    exit()

# Visualization
fig, ax = plt.subplots()
cax = ax.imshow(data, cmap='hot', interpolation='nearest', vmin=0, vmax=4.1)

# Set ticks
ax.set_xticks(range(NUM_VALUES))
ax.set_yticks(range(NUM_SENSORS))

ax.set_axis_off()

# File Saving
save_dir = 'C:\\Users\\anton\\OneDrive\\Documents\\Senior Project\\Dataset\\Fixed Setup 4-16-25\\Small'
os.makedirs(save_dir, exist_ok=True)  # Ensure directory exists

## Prompt user to label the grasp type
while True:
    label = input("Enter label (movein/good/moveout): ").strip().lower()
    if label in ["movein", "good", "moveout"]:
        break
    print("❌ Invalid input. Please enter 'movein', 'good', or 'moveout'.")

# Prompt user for image number
while True:
    img_number = input("Enter image number (e.g., 001, 010): ").strip()
    if img_number.isdigit() and len(img_number) == 3:
        break
    print("❌ Invalid input. Enter a 3-digit number (e.g., 001, 010).")

# Construct filename dynamically
filename = f"{label}_{img_number}_S.jpg"
file_path = os.path.join(save_dir, filename)

# Save the plot with user-defined label
plt.savefig(file_path, bbox_inches='tight', pad_inches=0, transparent=False)
plt.close(fig)  # Free memory
plt.show()
