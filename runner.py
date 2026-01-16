import pytest

args = [
    "--browser=chrome",
    "--url=https://rahulshettyacademy.com/seleniumPractise/#/",
    "tests/test_alert.py"
]

retcode = pytest.main(args)