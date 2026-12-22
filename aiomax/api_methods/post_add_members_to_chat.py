from typing import Any, Dict, List, Optional
from aiomax.api_methods.base_method import BaseMethod
from aiomax.enums.api_enums import ApiEnums
from aiomax.enums.request_method import RequestMethod
from aiomax.models.response_status import AddMembersToChat



class PostChatMembers(BaseMethod):
    method = RequestMethod.POST
    response_model = AddMembersToChat

    def __init__(
        self,
        *,
        chat_id: int | None = None,
        user_ids: Optional[List[int]] = None,
    ):
        if not chat_id:
            raise ValueError("Нужно передать chat_id")

        if not user_ids:
            raise ValueError("user_ids не может быть пустым")

        if len(user_ids) > 100:
            raise ValueError("user_ids может содержать максимум 100 ID")

        json_body: Dict[str, Any] = {
            "user_ids": user_ids,
        }

        path = f"{ApiEnums.CHATS.value}/{chat_id}/members"

        super().__init__(path=path, json=json_body)