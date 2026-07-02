# -*- coding: utf-8 -*-
import time
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from tgbot.middlewares.middleware_throttling import ThrottlingMiddleware


class TestThrottlingMiddleware:
    """Tests for ThrottlingMiddleware - rate limiting."""

    @pytest.fixture
    def middleware(self):
        return ThrottlingMiddleware(default_rate=1)

    def test_init_default_rate(self, middleware):
        assert middleware.default_rate == 1

    def test_init_custom_rate(self):
        mw = ThrottlingMiddleware(default_rate=5)
        assert mw.default_rate == 5

    def test_users_cache_initially_empty(self, middleware):
        assert len(middleware.users) == 0

    def test_users_cache_max_size(self, middleware):
        # TTLCache should have maxsize=10_000
        assert middleware.users.maxsize == 10_000

    @pytest.mark.asyncio
    async def test_first_request_passes(self, middleware):
        handler = AsyncMock(return_value="ok")
        event = MagicMock()
        user = MagicMock()
        user.id = 12345

        data = {"event_from_user": user}

        with patch("tgbot.middlewares.middleware_throttling.get_flag", return_value=None):
            result = await middleware(handler, event, data)

        assert result == "ok"
        handler.assert_called_once()

    @pytest.mark.asyncio
    async def test_rate_zero_always_passes(self, middleware):
        handler = AsyncMock(return_value="ok")
        event = MagicMock()
        user = MagicMock()
        user.id = 99999

        data = {"event_from_user": user}

        with patch("tgbot.middlewares.middleware_throttling.get_flag", return_value=0):
            result = await middleware(handler, event, data)

        assert result == "ok"

    @pytest.mark.asyncio
    async def test_user_stored_after_first_call(self, middleware):
        handler = AsyncMock(return_value="ok")
        event = MagicMock()
        user = MagicMock()
        user.id = 11111

        data = {"event_from_user": user}

        with patch("tgbot.middlewares.middleware_throttling.get_flag", return_value=None):
            await middleware(handler, event, data)

        assert 11111 in middleware.users
        assert middleware.users[11111]['count_throttled'] == 0

    @pytest.mark.asyncio
    async def test_rapid_second_request_throttled(self, middleware):
        handler = AsyncMock(return_value="ok")
        event = MagicMock()
        event.reply = AsyncMock()
        user = MagicMock()
        user.id = 22222

        data = {"event_from_user": user}

        with patch("tgbot.middlewares.middleware_throttling.get_flag", return_value=None):
            # First call - passes
            await middleware(handler, event, data)
            # Second rapid call - should be throttled (count goes to 1, still passes)
            result = await middleware(handler, event, data)

        # After first throttle, count_throttled should be 1
        assert middleware.users[22222]['count_throttled'] == 1

    @pytest.mark.asyncio
    async def test_request_after_rate_elapsed(self, middleware):
        handler = AsyncMock(return_value="ok")
        event = MagicMock()
        user = MagicMock()
        user.id = 33333

        data = {"event_from_user": user}

        with patch("tgbot.middlewares.middleware_throttling.get_flag", return_value=None):
            await middleware(handler, event, data)

        # Simulate time passing beyond rate
        middleware.users[33333]['last_throttled'] = int(time.time()) - 10

        with patch("tgbot.middlewares.middleware_throttling.get_flag", return_value=None):
            result = await middleware(handler, event, data)

        assert result == "ok"
