import time
import random
import pandas as pd
import matplotlib.pyplot as plt

# initialize empty DataFrame
data = pd.DataFrame(columns=["Time", "Temperature (°C)"])

print("Starting data logger... Press Ctrl+C to stop.\n")

try:
    while True:
        # simulate sensor reading
        temperature = round(random.uniform(20.0, 30.0), 2)
        current_time = time.strftime("%H:%M:%S")

        # add to DataFrame
        new_entry = {"Time": current_time, "Temperature (°C)": temperature}
        data = pd.concat([data, pd.DataFrame([new_entry])], ignore_index=True)

        # show live output
        print(f"{current_time}  →  {temperature} °C")

        # wait 1 second
        time.sleep(1)

except KeyboardInterrupt:
    # save when stopped
    data.to_csv("temp_log.csv", index=False)
    print("\n\nData logging stopped. Saved to temp_log.csv")

    # plot results
    plt.figure(figsize=(8,4))
    plt.plot(data["Time"], data["Temperature (°C)"], marker="o")
    plt.xticks(rotation=45)
    plt.title("Simulated Temp Readings")
    plt.xlabel("Time")
    plt.ylabel("Temperature (°C)")
    plt.tight_layout()
    plt.show()
