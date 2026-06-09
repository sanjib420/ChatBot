from database.db import db_connection


def create_document(
    filename,
    file_path,
    file_type,
    file_size
):

    conn = db_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    try:

        query = """
        INSERT INTO documents
        (
            filename,
            file_path,
            file_type,
            file_size
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s
        )
        """

        values = (
            filename,
            file_path,
            file_type,
            file_size
        )

        cursor.execute(
            query,
            values
        )

        conn.commit()

        return cursor.lastrowid

    except Exception as e:

        print(
            "create document error:",
            e
        )

        return None

    finally:

        cursor.close()
        conn.close()


def get_all_documents():

    conn = db_connection()

    if conn is None:
        return []

    cursor = conn.cursor(
        dictionary=True
    )

    try:

        query = """
        SELECT *
        FROM documents
        ORDER BY id DESC
        """

        cursor.execute(query)

        documents = cursor.fetchall()

        return documents

    except Exception as e:

        print(
            "get documents error:",
            e
        )

        return []

    finally:

        cursor.close()
        conn.close()



def get_document_by_id(
    document_id
):

    conn = db_connection()

    if conn is None:
        return None

    cursor = conn.cursor(
        dictionary=True
    )

    try:

        query = """
        SELECT *
        FROM documents
        WHERE id = %s
        """

        cursor.execute(
            query,
            (document_id,)
        )

        document = cursor.fetchone()

        return document

    except Exception as e:

        print(
            "get document error:",
            e
        )

        return None

    finally:

        cursor.close()
        conn.close()