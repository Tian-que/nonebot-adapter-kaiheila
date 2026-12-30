import json

from nonebot.internal.driver import Response

from nonebot.adapters.kaiheila.utils import _handle_api_result


def test_handle_api_result_escapes_angle_brackets_in_debug_log():
    payload = {
        "code": 0,
        "message": "操作成功",
        "data": {
            "items": [
                {"id": "1", "content": "<>"},
                {"id": "2", "content": "<123> <abc>"},
            ]
        },
    }
    response = Response(200, content=json.dumps(payload).encode("utf-8"))

    data = _handle_api_result(response)

    assert data == payload["data"]
