import pandas as pd
import matplotlib.pyplot as plt
from data_loader import load_train_delay_data
from data_cleaning import clean_train_delay_data


def main():
    file_path = "../data/raw/train_delay_2016_2025.csv"

    df = load_train_delay_data(file_path)
    df = clean_train_delay_data(df)

    # 1. Average delay per train
    avg_delay_by_train = (
        df.groupby("train_name")["delay_min"]
        .mean()
        .sort_values(ascending=False)
    )

    # Plotting Average delay by Train
    plt.figure(figsize=(10, 6))
    avg_delay_by_train.plot(kind="barh")
    plt.title("Average Train Delay by Train")
    plt.xlabel("Average Delay (minutes)")
    plt.ylabel("Train Name")
    plt.tight_layout()

    plt.savefig("outputs/figures/avg_delay_by_train.png")
    plt.show()

    print("\nAverage Delay (in minutes) by Train:")
    print(avg_delay_by_train)

    # 2. Average delay by run frequency
    avg_delay_by_frequency = (
        df.groupby("run_frequency")["delay_min"]
        .mean()
        .sort_values(ascending=False)
    )

    print("\nAverage Delay (in minutes) by Run Frequency:")
    print(avg_delay_by_frequency)

    # 3. Average delay by distance
    # Creating distance buckets
    df["distance_category"] = pd.cut(
        df["distance_km"],
        bins=[0, 500, 1000, 2000, float("inf")],
        labels=["Short (<500 km)", "Medium (500–1000 km)", "Long (1000–2000 km)", "Very Long (>2000 km)"]
    )

    avg_delay_by_distance = (
        df.groupby("distance_category", observed=False)["delay_min"]
        .mean()
        .sort_values()
    )

    print("\nAverage Delay (in minutes) by Distance Category:")
    print(avg_delay_by_distance)

    # 4. Plot: Average Delay vs Distance Category
    plt.figure(figsize=(8, 5))
    avg_delay_by_distance.plot(kind="bar")
    plt.title("Average Train Delay by Distance Category")
    plt.xlabel("Distance Category")
    plt.ylabel("Average Delay (minutes)")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig("outputs/figures/avg_delay_by_distance.png")
    plt.show()

if __name__ == "__main__":
    main()
