from database.db import db_connection


def save_message(
    session_id,
    role,
    message
):

    conn = db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO chat_messages
    (
        session_id,
        role,
        message
    )
    VALUES
    (
        %s,
        %s,
        %s
    )
    """

    cursor.execute(
        query,
        (
            session_id,
            role,
            message
        )
    )

    conn.commit()

    cursor.close()
    conn.close()


def get_messages(
    session_id
):

    conn = db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        id,
        role,
        message,
        created_at
    FROM chat_messages
    WHERE session_id=%s
    ORDER BY created_at ASC
    """

    cursor.execute(
        query,
        (session_id,)
    )

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data