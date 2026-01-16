import pytest


def assert_expected_vs_actual(expected_str: str, actual_str: str, operator: str) -> None:
    """
    :param operator:
    :param expected_str:
    :param actual_str:
    :return:
       None
    """
    if operator == "=":
     assert expected_str == actual_str
    elif operator == "!=":
        assert expected_str != actual_str
    elif operator == "in":
        assert expected_str in actual_str