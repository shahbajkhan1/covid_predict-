import sys
from src.exception import CustomException


def test_custom_exception():

    a = 10
    b = 0

    result = a / b

    return result


if __name__ == "__main__":

    try:

        result = test_custom_exception()

        print(f"Result: {result}")

    except Exception as e:

        raise CustomException(e, sys)