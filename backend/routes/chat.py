from fastapi import APIRouter
from services.chat_service import get_response

router = APIRouter()

@router.post("/message")
def chat_message(payload: dict):

    message = payload.get("message")

    if not message:
        return {"error": "Mensaje vacío"}

    response = get_response(message)

    return {
        "user": message,
        "bot": response
    }