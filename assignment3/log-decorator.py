# Task One
import logging
from functools import wraps

logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))

def logger_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Format positional parameters
        pos_params = list(args) if len(args) > 0 else "none"

        # Format keyword parameters
        kw_params = kwargs if len(kwargs) > 0 else "none"

        # Execute function
        result = func(*args, **kwargs)

        # Log details
        logger.log(logging.INFO, f"function: {func.__name__}")
        logger.log(logging.INFO, f"positional parameters: {pos_params}")
        logger.log(logging.INFO, f"keyword parameters: {kw_params}")
        logger.log(logging.INFO, f"return: {result}")

        return result

    return wrapper


@logger_decorator
def greet():
    print("Hello, World!")


@logger_decorator
def check_args(*args):
    return True


@logger_decorator
def get_decorator(**kwargs):
    return logger_decorator


if __name__ == "__main__":
    greet()
    check_args(1, "apple", True)
    get_decorator(name="Alice", active=True)