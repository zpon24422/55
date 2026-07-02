# -*- coding: utf-8 -*-
import time
from unittest.mock import patch, MagicMock

import pytest

from tgbot.utils.const_functions import (
    ded,
    clear_html,
    clear_list,
    split_messages,
    convert_day,
    snum,
    to_number,
    is_number,
    get_unix,
    get_date,
    rkb,
    ikb,
    convert_date,
    gen_id,
)


class TestDed:
    """Tests for ded() - text dedent function."""

    def test_removes_leading_spaces(self):
        text = "   hello\n   world"
        result = ded(text)
        assert result == "hello\nworld"

    def test_removes_empty_first_and_last_lines(self):
        text = "\nhello\nworld\n"
        result = ded(text)
        assert result == "hello\nworld"

    def test_handles_none(self):
        result = ded(None)
        assert result == ""

    def test_handles_mixed_indentation(self):
        text = "  line1\n    line2\n  line3"
        result = ded(text)
        assert result == "line1\nline2\nline3"

    def test_empty_string(self):
        text = "\n\n"
        result = ded(text)
        assert result == ""

    def test_single_line_no_indent(self):
        text = "hello"
        result = ded(text)
        assert result == "hello"

    def test_preserves_content(self):
        text = "  abc 123\n  def 456"
        result = ded(text)
        assert result == "abc 123\ndef 456"


class TestClearHtml:
    """Tests for clear_html() - removes HTML tag characters."""

    def test_replaces_angle_brackets(self):
        assert clear_html("<b>hello</b>") == "*b*hello*/b*"

    def test_no_angle_brackets(self):
        assert clear_html("hello world") == "hello world"

    def test_handles_none(self):
        assert clear_html(None) == ""

    def test_only_less_than(self):
        assert clear_html("a < b") == "a * b"

    def test_only_greater_than(self):
        assert clear_html("a > b") == "a * b"

    def test_multiple_tags(self):
        assert clear_html("<a><b>") == "*a**b*"


class TestClearList:
    """Tests for clear_list() - removes junk characters from list."""

    def test_removes_empty_strings(self):
        result = clear_list(["a", "", "b", ""])
        assert result == ["a", "b"]

    def test_removes_spaces(self):
        result = clear_list(["a", " ", "b"])
        assert result == ["a", "b"]

    def test_removes_dots_and_commas(self):
        result = clear_list(["a", ".", ",", "b"])
        assert result == ["a", "b"]

    def test_removes_newlines_and_returns(self):
        result = clear_list(["a", "\r", "\n", "b"])
        assert result == ["a", "b"]

    def test_empty_list(self):
        result = clear_list([])
        assert result == []

    def test_all_junk(self):
        result = clear_list(["", " ", ".", ",", "\r", "\n"])
        assert result == []

    def test_preserves_valid_items(self):
        result = clear_list(["hello", "world", "123"])
        assert result == ["hello", "world", "123"]


class TestSplitMessages:
    """Tests for split_messages() - splits list into chunks."""

    def test_basic_split(self):
        result = split_messages([1, 2, 3, 4, 5, 6], 2)
        assert result == [[1, 2], [3, 4], [5, 6]]

    def test_uneven_split(self):
        result = split_messages([1, 2, 3, 4, 5], 2)
        assert result == [[1, 2], [3, 4], [5]]

    def test_single_chunk(self):
        result = split_messages([1, 2, 3], 5)
        assert result == [[1, 2, 3]]

    def test_empty_list(self):
        result = split_messages([], 3)
        assert result == []

    def test_chunk_size_one(self):
        result = split_messages([1, 2, 3], 1)
        assert result == [[1], [2], [3]]


class TestConvertDay:
    """Tests for convert_day() - Russian day pluralization."""

    def test_one_day(self):
        assert convert_day(1) == "1 день"

    def test_two_days(self):
        assert convert_day(2) == "2 дня"

    def test_five_days(self):
        assert convert_day(5) == "5 дней"

    def test_eleven_days(self):
        assert convert_day(11) == "11 дней"

    def test_twenty_one_days(self):
        assert convert_day(21) == "21 день"

    def test_twenty_two_days(self):
        assert convert_day(22) == "22 дня"

    def test_zero_days(self):
        assert convert_day(0) == "0 дней"

    def test_hundred_days(self):
        assert convert_day(100) == "100 дней"

    def test_hundred_one_days(self):
        assert convert_day(101) == "101 день"

    def test_string_input(self):
        assert convert_day("3") == "3 дня"


class TestSnum:
    """Tests for snum() - number formatting to string."""

    def test_integer_value(self):
        assert snum(5) == "5"

    def test_float_value(self):
        assert snum(5.5) == "5.5"

    def test_long_float(self):
        result = snum(1.123456789)
        assert "1.12345" in result

    def test_with_remains(self):
        assert snum(1.12345, 2) == "1.12"

    def test_zero(self):
        assert snum(0) == "0"

    def test_trailing_zeros_removed(self):
        assert snum(5.10) == "5.1"

    def test_integer_as_float(self):
        assert snum(10.0) == "10"


class TestToNumber:
    """Tests for to_number() - convert to int or float."""

    def test_integer_string(self):
        assert to_number("5") == 5
        assert isinstance(to_number("5"), int)

    def test_float_string(self):
        assert to_number("5.5") == 5.5
        assert isinstance(to_number("5.5"), float)

    def test_comma_decimal(self):
        assert to_number("5,5") == 5.5

    def test_trailing_zeros(self):
        assert to_number("5.0") == 5
        assert isinstance(to_number("5.0"), int)

    def test_integer_input(self):
        assert to_number(10) == 10

    def test_float_input(self):
        assert to_number(3.14) == 3.14


class TestIsNumber:
    """Tests for is_number() - check if value is numeric."""

    def test_integer_string(self):
        assert is_number("123") is True

    def test_float_string(self):
        assert is_number("1.5") is True

    def test_comma_float(self):
        assert is_number("1,5") is True

    def test_non_numeric(self):
        assert is_number("abc") is False

    def test_empty_string(self):
        assert is_number("") is False

    def test_integer(self):
        assert is_number(42) is True

    def test_negative(self):
        assert is_number("-5") is True

    def test_float_value(self):
        assert is_number(3.14) is True


class TestGetUnix:
    """Tests for get_unix() - unix timestamp."""

    def test_returns_integer(self):
        result = get_unix()
        assert isinstance(result, int)

    def test_close_to_time(self):
        result = get_unix()
        assert abs(result - int(time.time())) <= 1

    def test_full_nanoseconds(self):
        result = get_unix(full=True)
        assert result > 1000000000000000  # nanoseconds are big


class TestGetDate:
    """Tests for get_date() - date formatting."""

    def test_full_date_format(self):
        result = get_date(full=True)
        # Should contain date and time: DD.MM.YYYY HH:MM:SS
        assert "." in result
        assert ":" in result
        parts = result.split(" ")
        assert len(parts) == 2

    def test_short_date_format(self):
        result = get_date(full=False)
        # Should contain only date: DD.MM.YYYY
        assert "." in result
        assert ":" not in result


class TestRkb:
    """Tests for rkb() - reply keyboard button."""

    def test_creates_button_with_text(self):
        button = rkb("Test")
        assert button.text == "Test"


class TestIkb:
    """Tests for ikb() - inline keyboard button."""

    def test_callback_data(self):
        button = ikb("Click", data="callback_1")
        assert button.text == "Click"
        assert button.callback_data == "callback_1"

    def test_url(self):
        button = ikb("Link", url="https://example.com")
        assert button.text == "Link"
        assert button.url == "https://example.com"


class TestGenId:
    """Tests for gen_id() - unique ID generation."""

    def test_returns_int(self):
        result = gen_id()
        assert isinstance(result, int)

    def test_unique_ids(self):
        import time
        ids = set()
        for _ in range(10):
            ids.add(gen_id())
            time.sleep(0.001)
        assert len(ids) == 10  # All should be unique with small delays


class TestConvertDate:
    """Tests for convert_date() - unix/date conversion."""

    def test_unix_to_full_date(self):
        # 1700000000 is Nov 14, 2023
        result = convert_date(1700000000, full=True)
        assert isinstance(result, str)
        assert "." in result
        assert ":" in result

    def test_unix_to_date_only(self):
        result = convert_date(1700000000, full=False, second=False)
        assert isinstance(result, str)
        assert ":" not in result

    def test_date_string_to_unix(self):
        result = convert_date("01.01.2023")
        assert isinstance(result, int)
        assert result > 0

    def test_date_with_time_to_unix(self):
        result = convert_date("01.01.2023 12:00:00")
        assert isinstance(result, int)
        assert result > 0

    def test_dash_separator_replaced(self):
        result = convert_date("01-01-2023")
        assert isinstance(result, int)
        assert result > 0
