project = 'My Capstone'
copyright = '2026, Yoel'
author = 'Yoel'
release = '1.0'
extensions = []

templates_path = ['_templates']
exclude_patterns = []

html_theme = 'alabaster'
html_static_path = ['_static']

import os
import sys
import django

sys.path.insert(0, os.path.abspath('../..'))


os.environ['DJANGO_SETTINGS_MODULE'] = 'my_site.settings'

django.setup()