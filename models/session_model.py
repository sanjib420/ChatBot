from database.db import db_connection


def create_session(title):

    conn = db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO chat_sessions (title)
    VALUES (%s)
    """

    cursor.execute(
        query,
        (title,)
    )

    conn.commit()

    session_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return session_id


def get_all_sessions():

    conn = db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT *
    FROM chat_sessions
    ORDER BY created_at DESC
    """

    cursor.execute(query)

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data


def update_session_title(
    session_id,
    title
):

    conn = db_connection()
    cursor = conn.cursor()

    query = """
    UPDATE chat_sessions
    SET title = %s
    WHERE id = %s
    """

    cursor.execute(
        query,
        (
            title,
            session_id
        )
    )

    conn.commit()

    cursor.close()
    conn.close()


def get_session_title(
    session_id
):

    conn = db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT title
    FROM chat_sessions
    WHERE id = %s
    """

    cursor.execute(
        query,
        (session_id,)
    )

    data = cursor.fetchone()

    cursor.close()
    conn.close()

    return data