from httpx2 import Response
import pytest
from respx2 import MockRouter

from pythonxbox.api.client import XboxLiveClient
from tests.common import get_response_json


@pytest.mark.asyncio
async def test_profile_by_xuid(
    respx2_mock: MockRouter, xbl_client: XboxLiveClient
) -> None:
    route = respx2_mock.get("https://usersearch.xboxlive.com").mock(
        return_value=Response(200, json=get_response_json("usersearch_live_search"))
    )
    ret = await xbl_client.usersearch.get_live_search("tux")

    assert len(ret.results) == 8

    assert route.called
