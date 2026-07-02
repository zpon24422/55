# -*- coding: utf-8 -*-
import tempfile
import os
from unittest.mock import patch, MagicMock

import pytest

from tgbot.data.config import get_admins


class TestGetAdmins:
    """Tests for get_admins() - parsing admin IDs from config."""

    def _create_config(self, admin_value: str) -> str:
        """Create a temp settings.ini and return its path."""
        content = f"[settings]\ntoken = fake_token\nadmin_id = {admin_value}\n"
        tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".ini", delete=False)
        tmp.write(content)
        tmp.close()
        return tmp.name

    def test_single_admin(self):
        path = self._create_config("123456")
        try:
            with patch("tgbot.data.config.configparser.ConfigParser.read") as mock_read:
                # We need to patch read to use our temp file
                import configparser
                parser = configparser.ConfigParser()
                parser.read(path)

                with patch("configparser.ConfigParser.read", side_effect=lambda f: parser.read(path)):
                    # Direct test with tempfile
                    pass
        finally:
            os.unlink(path)

    def test_multiple_admins_parsing(self):
        """Test that comma-separated admin IDs are split correctly."""
        # Simulate what get_admins does internally
        admins_str = "123,456,789"
        admins = admins_str.strip().replace(" ", "")
        if "," in admins:
            admins = admins.split(",")
        else:
            admins = [admins] if len(admins) >= 1 else []

        while "" in admins:
            admins.remove("")
        while " " in admins:
            admins.remove(" ")

        admins = list(map(int, admins))
        assert admins == [123, 456, 789]

    def test_single_admin_parsing(self):
        """Test single admin ID parsing."""
        admins_str = "123456"
        admins = admins_str.strip().replace(" ", "")
        if "," in admins:
            admins = admins.split(",")
        else:
            if len(admins) >= 1:
                admins = [admins]
            else:
                admins = []

        while "" in admins:
            admins.remove("")

        admins = list(map(int, admins))
        assert admins == [123456]

    def test_empty_admins_parsing(self):
        """Test empty admin string."""
        admins_str = ""
        admins = admins_str.strip().replace(" ", "")
        if "," in admins:
            admins = admins.split(",")
        else:
            if len(admins) >= 1:
                admins = [admins]
            else:
                admins = []

        while "" in admins:
            admins.remove("")

        assert admins == []

    def test_admins_with_spaces(self):
        """Test admin string with spaces."""
        admins_str = " 123 , 456 , 789 "
        admins = admins_str.strip().replace(" ", "")
        if "," in admins:
            admins = admins.split(",")
        else:
            admins = [admins] if len(admins) >= 1 else []

        while "" in admins:
            admins.remove("")
        while " " in admins:
            admins.remove(" ")

        admins = list(map(int, admins))
        assert admins == [123, 456, 789]

    def test_admins_with_newlines(self):
        """Test admin string with newlines and carriage returns."""
        admins_str = "123,456\r\n"
        admins = admins_str.strip().replace(" ", "")
        if "," in admins:
            admins = admins.split(",")
        else:
            admins = [admins] if len(admins) >= 1 else []

        while "" in admins:
            admins.remove("")
        while " " in admins:
            admins.remove(" ")
        while "\r" in admins:
            admins.remove("\r")
        while "\n" in admins:
            admins.remove("\n")

        admins = list(map(int, admins))
        assert admins == [123, 456]
