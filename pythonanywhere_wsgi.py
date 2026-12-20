"""Шаблон WSGI для PythonAnywhere.

Скопируйте содержимое этого файла в:
/var/www/<YOUR_USERNAME>_pythonanywhere_com_wsgi.py

И замените <YOUR_USERNAME> и <PROJECT_FOLDER> на свои значения.
"""
import sys

project_home = '/home/<YOUR_USERNAME>/<PROJECT_FOLDER>'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

from run import app as application
