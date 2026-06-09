import os

from flask import jsonify

from utils.csv_utils import read_csv
from utils.chunk_utils import create_chunks

from services.embedding_service import (
    generate_embedding
)

from services.vector_service import (
    store_chunks
)

from services.mistral_service import (
    generate_summary
)

from models.document_model import (
    create_document
)

UPLOAD_DIR = "uploads"


def upload_file(request):

    try:

        if "file" not in request.files:

            return jsonify(
                {
                    "success": False,
                    "message": "file not found"
                }
            ), 400

        file = request.files["file"]

        if file.filename == "":

            return jsonify(
                {
                    "success": False,
                    "message": "filename missing"
                }
            ), 400

        os.makedirs(
            UPLOAD_DIR,
            exist_ok=True
        )

        file_path = os.path.join(
            UPLOAD_DIR,
            file.filename
        )

        file.save(file_path)

        document_id = create_document(
            filename=file.filename,
            file_path=file_path,
            file_type="csv",
            file_size=os.path.getsize(
                file_path
            )
        )

        if document_id is None:

            return jsonify(
                {
                    "success": False,
                    "message": "document save failed"
                }
            ), 500

        dataframe = read_csv(
            file_path
        )

        if dataframe is None:

            return jsonify(
                {
                    "success": False,
                    "message": "csv read failed"
                }
            ), 500

        chunks = create_chunks(
            dataframe
        )

        csv_text = dataframe.to_csv(
            index=False
        )

        summary = generate_summary(
            csv_text
        )

        embeddings = []

        for chunk in chunks:

            embeddings.append(
                generate_embedding(
                    chunk
                )
            )

        store_chunks(
            document_id=document_id,
            chunks=chunks,
            embeddings=embeddings
        )

        return jsonify(
            {
                "success": True,
                "document_id": document_id,
                "filename": file.filename,
                "rows": len(dataframe),
                "chunks": len(chunks),
                "summary": summary
            }
        )

    except Exception as e:

        return jsonify(
            {
                "success": False,
                "message": str(e)
            }
        ), 500