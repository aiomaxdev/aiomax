from aiomax.api_methods.base_method import BaseMethod
from aiomax.enums.api_enums import ApiEnums

from aiomax.enums.request_method import RequestMethod
from aiomax.models.response_status import GetPinnedMessageResponse


class GetPinnedMessage(BaseMethod):
    method = RequestMethod.GET
    response_model = GetPinnedMessageResponse

    def __init__(self, *, chat_id: int):
        path = f"{ApiEnums.CHATS.value}/{chat_id}/pin"

        super().__init__(path=path)