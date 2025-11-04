from typing import Callable
from collections import defaultdict


def group(func: Callable, args: list) -> dict:
    """
    Returns a dict that matches outputs *value* of func
    to the list of list of args that func returns *value* on them

    :param func: The function on which to run the args
    :param args: The list of list of arguments - Each item in args
                 must be a valid list of positional arguments to func
    :return: A dict as described.
    """
    results: defaultdict = defaultdict(lambda: [])
    for arg_list in args:
        ret_value = func(*arg_list)
        results[ret_value].append(arg_list)
    return dict(results)
