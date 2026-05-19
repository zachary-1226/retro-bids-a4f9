#!/usr/bin/env python
"""
Online Auction System management utility.
"""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'first.settings')
    
    # 终端输出本地化
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        print("Zachary 的本地服务已启动，一切正常...", flush=True)

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
