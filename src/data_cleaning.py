import pandas as pd
from data_loader import load_train_delay_data


def clean_train_delay_data(df):
    """
    Clean and preprocess Indian Railway train delay dataset.
    """

    # 1. Rename columns
    df = df.rename(columns={
        'Train_id': 'train_id',
        'Train_name': 'train_name',
        'Train_no': 'train_no',
        'Source': 'source',
        'Destitnation': 'destination',
        'Date': 'date',
        'Distance(Km)': 'distance_km',
        'Sc_arr__time': 'scheduled_arrival',
        'Act_arr_time': 'actual_arrival',
        'Dealy_min': 'delay_min',
        'Season': 'season',
        'Run_frequency': 'run_frequency'
    })

    # 2. Convert date column
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    # 3. Clean and convert delay column
    df['delay_min'] = (
        df['delay_min']
        .astype(str)
        .str.extract(r'(\d+)', expand=False)
        .astype(float)
    )

    # 4. Convert distance column
    df['distance_km'] = pd.to_numeric(df['distance_km'], errors='coerce')

    # 5. Fix inconsistent run_frequency values
    df["run_frequency"] = df["run_frequency"].str.strip()
    df["run_frequency"] = df["run_frequency"].replace({
        "Daliy": "Daily"
    })

    return df


if __name__ == "__main__":
    file_path = "../data/raw/train_delay_2016_2025.csv"

    df = load_train_delay_data(file_path)
    cleaned_df = clean_train_delay_data(df)

    print("Cleaned data preview:")
    print(cleaned_df.head())

    print("\nCleaned data info:")
    cleaned_df.info()


