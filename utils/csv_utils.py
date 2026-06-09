import pandas as pd


def read_csv(file_path):
    try:

        dataframe = pd.read_csv(
            file_path
        )

        return dataframe

    except Exception as e:

        print(
            "csv read error:",
            e
        )

        return None