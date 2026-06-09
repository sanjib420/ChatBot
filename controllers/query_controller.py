from flask import jsonify

from services.embedding_service import (
    generate_embedding
)

from services.vector_service import (
    search_chunks
)

from services.mistral_service import (
    generate_answer
)

from services.session import (
    store_message,
    change_session_title,
    fetch_session_title
)


def ask_question(request):

    try:

        body = request.get_json()

        if not body:

            return jsonify(
                {
                    "success": False,
                    "message": "request body missing"
                }
            ), 400

        question = body.get(
            "question"
        )

        session_id = body.get(
            "session_id"
        )

        if not question:

            return jsonify(
                {
                    "success": False,
                    "message": "question required"
                }
            ), 400

        # Update title only for first message
        if session_id:

            session_data = (
                fetch_session_title(
                    session_id
                )
            )

            if (
                session_data
                and session_data["title"] == "New Chat"
            ):

                change_session_title(
                    session_id,
                    question[:50]
                )

            store_message(
                session_id,
                "user",
                question
            )

        # Generate Query Embedding
        query_embedding = (
            generate_embedding(
                question
            )
        )

        # Search ChromaDB
        results = search_chunks(
            query_embedding=query_embedding,
            top_k=2
        )

        documents = (
            results["documents"][0]
            if results.get("documents")
            else []
        )

        # No Context Found
        if not documents:

            answer = (
                "I could not find the answer in the uploaded documents."
            )

            if session_id:

                store_message(
                    session_id,
                    "assistant",
                    answer
                )

            return jsonify(
                {
                    "success": True,
                    "question": question,
                    "answer": answer,
                    "source_count": 0,
                    "source": [],
                    "session_id": session_id
                }
            )

        # Build Context
        context = "\n\n".join(
            documents
        )

        # Generate Answer
        answer = generate_answer(
            question=question,
            context=context
        )

        # Save Assistant Message
        if session_id:

            store_message(
                session_id,
                "assistant",
                answer
            )

        return jsonify(
            {
                "success": True,
                "question": question,
                "answer": answer,
                "source_count": len(documents),
                "source": documents,
                "session_id": session_id
            }
        )

    except Exception as e:

        print(
            "QUERY ERROR:",
            str(e)
        )

        return jsonify(
            {
                "success": False,
                "message": str(e)
            }
        ), 500