import os
import requests
import json



from dotenv import load_dotenv

from utils.prompts import (
    SUMMARY_PROMPT,
    ANSWER_PROMPT
)

load_dotenv()






def call_llm(prompt):

    response = requests.post(
        os.getenv("LLM_BASE_URL"),
        json={
            "model": os.getenv("LLM_MODEL"),
            "prompt": prompt
        },
        timeout=int(
            os.getenv("LLM_TIMEOUT")
        )
    )

    response.raise_for_status()

    final_response = ""

    for line in response.text.splitlines():

        line = line.strip()

        if not line:
            continue

        try:

            obj = json.loads(line)

            final_response += obj.get(
                "response",
                ""
            )

        except Exception as e:

            print(
                "JSON Parse Error:",
                e
            )

    return final_response


def generate_summary(csv_text):

    prompt = SUMMARY_PROMPT.format(
        csv_data=csv_text[:10000]
    )

    return call_llm(prompt)


def generate_answer(
    question,
    context
):

    prompt = ANSWER_PROMPT.format(
        context=context,
        question=question
    )

    return call_llm(prompt)