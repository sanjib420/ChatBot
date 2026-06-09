from flask import (
    jsonify,
    request
)

from services.session import (
    create_new_session,
    fetch_sessions,
    fetch_messages
)


def create_chat():

    body = (
        request.get_json(
            silent=True
        ) or {}
    )

    title = body.get(
        "title",
        "New Chat"
    )

    session_id = (
        create_new_session(
            title
        )
    )

    return jsonify(
        {
            "success": True,
            "session_id": session_id
        }
    )


def get_sessions():

    data = fetch_sessions()

    return jsonify(
        {
            "success": True,
            "sessions": data
        }
    )


def get_chat_messages(
    session_id
):

    data = fetch_messages(
        session_id
    )

    return jsonify(
        {
            "success": True,
            "messages": data
        }
    )