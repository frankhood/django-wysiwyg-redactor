import json
from functools import wraps
from importlib import import_module

from django.core.exceptions import ImproperlyConfigured
from django.utils.encoding import force_str
from django.utils.functional import Promise


def import_class(path):
    path_bits = path.split(".")

    if len(path_bits) < 2:
        message = f"'{path}' is not a complete Python path."
        raise ImproperlyConfigured(message)

    class_name = path_bits.pop()
    module_path = ".".join(path_bits)
    module_itself = import_module(module_path)

    if not hasattr(module_itself, class_name):
        message = "The Python module '{}' has no '{}' class.".format(
            module_path, class_name
        )
        raise ImportError(message)

    return getattr(module_itself, class_name)


def is_module_image_installed():
    try:
        from PIL import Image  # noqa: F401
    except ImportError:
        try:
            import Image  # noqa: F401
        except ImportError:
            return False
    return True


class LazyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Promise):
            return force_str(obj)
        return super().default(obj)


def json_dumps(data):
    return json.dumps(data, cls=LazyEncoder)


def random_comment_exempt(view_func):
    # Borrowed from
    # https://github.com/lpomfrey/django-debreach/blob/f778d77ffc417/debreach/decorators.py#L21
    # This is a no-op if django-debreach is not installed
    def wrapped_view(*args, **kwargs):
        response = view_func(*args, **kwargs)
        response._random_comment_exempt = True
        return response

    return wraps(view_func)(wrapped_view)
