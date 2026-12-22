import re
from typing import List, Optional

from aiomax.api_methods.base_method import BaseMethod
from aiomax.enums.request_method import RequestMethod
from aiomax.models.webhook import SubscriptionResponse


class SetSubscription(BaseMethod):
    path = "subscriptions"
    method = RequestMethod.POST
    response_model = SubscriptionResponse

    def __init__(
        self,
        *,
        url: str,
        update_types: Optional[List[str]] = None,
        secret: Optional[str] = None,
    ):
        if not url.startswith("https://"):
            raise ValueError("url должен начинаться с https://")

        if secret is not None:
            if not 5 <= len(secret) <= 256:
                raise ValueError("secret должен содержать от 5 до 256 символов")

            if not re.fullmatch(r"[A-Za-z0-9-]+", secret):
                raise ValueError(
                    "secret может содержать только A-Z, a-z, 0-9 и дефис"
                )

        json_data = {"url": url}

        if update_types is not None:
            json_data["update_types"] = update_types

        if secret is not None:
            json_data["secret"] = secret

        super().__init__(json=json_data)