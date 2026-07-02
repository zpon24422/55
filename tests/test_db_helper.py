# -*- coding: utf-8 -*-
import pytest

from tgbot.database.db_helper import dict_factory, update_format, update_format_where


class FakeCursor:
    """Mock cursor with description attribute for dict_factory tests."""

    def __init__(self, columns):
        self.description = [(col,) for col in columns]


class TestDictFactory:
    """Tests for dict_factory() - converts row to dict."""

    def test_basic_conversion(self):
        cursor = FakeCursor(["id", "name", "age"])
        row = (1, "Alice", 30)
        result = dict_factory(cursor, row)
        assert result == {"id": 1, "name": "Alice", "age": 30}

    def test_single_column(self):
        cursor = FakeCursor(["count"])
        row = (42,)
        result = dict_factory(cursor, row)
        assert result == {"count": 42}

    def test_empty_values(self):
        cursor = FakeCursor(["a", "b"])
        row = (None, "")
        result = dict_factory(cursor, row)
        assert result == {"a": None, "b": ""}

    def test_various_types(self):
        cursor = FakeCursor(["int_col", "float_col", "str_col"])
        row = (1, 3.14, "hello")
        result = dict_factory(cursor, row)
        assert result == {"int_col": 1, "float_col": 3.14, "str_col": "hello"}


class TestUpdateFormat:
    """Tests for update_format() - formats SET clause."""

    def test_single_parameter(self):
        sql, params = update_format("UPDATE table SET", {"name": "Alice"})
        assert "name = ?" in sql
        assert params == ["Alice"]

    def test_multiple_parameters(self):
        sql, params = update_format(
            "UPDATE table SET", {"name": "Alice", "age": 30}
        )
        assert "name = ?" in sql
        assert "age = ?" in sql
        assert params == ["Alice", 30]

    def test_preserves_sql_prefix(self):
        sql, params = update_format("UPDATE users SET", {"balance": 100})
        assert sql.startswith("UPDATE users SET")
        assert "balance = ?" in sql

    def test_parameter_order(self):
        data = {"a": 1, "b": 2, "c": 3}
        sql, params = update_format("UPDATE t SET", data)
        assert params == [1, 2, 3]


class TestUpdateFormatWhere:
    """Tests for update_format_where() - formats WHERE clause."""

    def test_single_condition(self):
        sql, params = update_format_where("SELECT * FROM table", {"id": 1})
        assert "WHERE" in sql
        assert "id = ?" in sql
        assert params == [1]

    def test_multiple_conditions(self):
        sql, params = update_format_where(
            "SELECT * FROM table", {"id": 1, "name": "Alice"}
        )
        assert "WHERE" in sql
        assert "id = ?" in sql
        assert "name = ?" in sql
        assert "AND" in sql
        assert params == [1, "Alice"]

    def test_preserves_sql_prefix(self):
        sql, params = update_format_where(
            "DELETE FROM users", {"user_id": 42}
        )
        assert sql.startswith("DELETE FROM users")
        assert "user_id = ?" in sql

    def test_parameter_values_order(self):
        data = {"a": "x", "b": "y", "c": "z"}
        sql, params = update_format_where("SELECT * FROM t", data)
        assert params == ["x", "y", "z"]
