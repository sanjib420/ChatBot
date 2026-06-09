def create_chunks(
    dataframe,
    chunk_size=100
):

    chunks = []

    total_rows = len(
        dataframe
    )

    for start in range(
        0,
        total_rows,
        chunk_size
    ):

        end = start + chunk_size

        chunk_dataframe = dataframe.iloc[
            start:end
        ]

        chunk_text = chunk_dataframe.to_csv(
            index=False
        )

        chunks.append(
            chunk_text
        )

    return chunks