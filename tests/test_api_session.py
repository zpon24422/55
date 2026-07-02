# -*- coding: utf-8 -*-
import pytest
import asyncio

from tgbot.services.api_session import AsyncRequestSession


class TestAsyncRequestSession:
    """Tests for AsyncRequestSession - session management."""

    @pytest.fixture
    def session_manager(self):
        return AsyncRequestSession()

    def test_initial_session_is_none(self, session_manager):
        assert session_manager._session is None

    @pytest.mark.asyncio
    async def test_get_session_creates_session(self, session_manager):
        session = await session_manager.get_session()
        assert session is not None
        await session_manager.close()

    @pytest.mark.asyncio
    async def test_get_session_returns_same_instance(self, session_manager):
        session1 = await session_manager.get_session()
        session2 = await session_manager.get_session()
        assert session1 is session2
        await session_manager.close()

    @pytest.mark.asyncio
    async def test_close_when_no_session(self, session_manager):
        # Should not raise when closing without a session
        result = await session_manager.close()
        assert result is None

    @pytest.mark.asyncio
    async def test_close_after_creation(self, session_manager):
        await session_manager.get_session()
        await session_manager.close()
        # Session object still exists but is closed
        assert session_manager._session is not None
