"""앞단(Firebase Hosting)이 있어도 우리 주소로 링크를 만들고, 예전 주소로 온 사람을 새 주소로 보낸다."""

from __future__ import annotations

import os
from urllib.parse import urlsplit

from starlette.datastructures import Headers, MutableHeaders
from starlette.responses import RedirectResponse


class Origin:
    """BP_ORIGIN(예: https://example.com)이 없으면 아무 일도 하지 않는다."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        origin = os.environ.get("BP_ORIGIN", "").strip(" \r\n'\"/")
        if scope["type"] != "http" or not origin:
            return await self.app(scope, receive, send)
        ours = urlsplit(origin)
        headers = Headers(scope=scope)
        came = headers.get("x-forwarded-host") or headers.get("host")
        # 예전 주소에서 이미 열어 둔 화면의 저장 요청은 옮기지 않고 그대로 받는다
        page = scope["method"] in ("GET", "HEAD") and not scope["path"].startswith(("/v1/", "/static/", "/status"))
        if came != ours.netloc and page:
            query = scope["query_string"].decode("latin-1")
            url = origin + scope["raw_path"].decode("latin-1").partition("?")[0] + (f"?{query}" if query else "")
            # 브라우저가 기억하는 308 대신 307을 쓴다. 이사가 잘못되면 되돌릴 수 있어야 한다
            return await RedirectResponse(url, 307)(scope, receive, send)
        scope = {**scope, "scheme": ours.scheme, "headers": list(scope["headers"])}
        MutableHeaders(scope=scope)["host"] = ours.netloc
        await self.app(scope, receive, send)
