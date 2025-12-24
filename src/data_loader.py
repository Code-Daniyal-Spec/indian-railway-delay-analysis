import pandas as pd


def load_train_delay_data(filepath):
    """
    Load the Indian Railway train delay dataset.

    Parameters:
        filepath (str): Path to the CSV file

    Returns:
        pd.DataFrame: Loaded DataFrame
    """
    df = pd.read_csv(filepath)
    return df


if __name__ == "__main__":
    file_path = "../data/raw/train_delay_2016_2025.csv"

    df = load_train_delay_data(file_path)

    print("Dataset loaded successfully!\n")

    print("First 5 rows:")
    print(df.head())

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nDataset info:")
    df.info()

    print("\nDataset shape:")
    print(df.shape)
