from fastapi import APIRouter

from app.llm.service import LLMService

router = APIRouter()

llm = LLMService()


@router.get("/llm-test")
def test():

    prompt = "Reply with only the word SUCCESS."

    return {

        "response": llm.generate(prompt)

    }