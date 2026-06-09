from models.session_model import (
    create_session,
    get_all_sessions,
    update_session_title,
    get_session_title
)

from models.message_model import (
    save_message,
    get_messages
)


def fetch_session_title(
    session_id
):
    return get_session_title(
        session_id
    )


def change_session_title(
    session_id,
    title
):
    update_session_title(
        session_id,
        title
    )


def create_new_session(
    title
):
    return create_session(
        title
    )


def fetch_sessions():
    return get_all_sessions()


def store_message(
    session_id,
    role,
    message
):
    save_message(
        session_id,
        role,
        message
    )


def fetch_messages(
    session_id
):
    return get_messages(
        session_id
    )


print("session.py loaded")