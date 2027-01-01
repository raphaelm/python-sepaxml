import datetime
from unittest import mock

import pytest

from sepaxml.utils import make_msg_id


@pytest.mark.parametrize("hour, expected", [(0, "00"), (12, "12"), (13, "13")])
def test_message_id_hour(hour, expected):
    frozen = datetime.datetime(2024, 6, 15, hour, 5, 0)
    with mock.patch("sepaxml.utils.datetime") as clock:
        clock.datetime.now.return_value = frozen
        assert make_msg_id().startswith("20240615" + expected + "0500-")
