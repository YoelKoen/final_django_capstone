# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'My Capstone'
copyright = '2026, Yoel'
author = 'Yoel'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = []



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_static_path = ['_static']

import os
import sys
import django

# This points Sphinx to your root directory
sys.path.insert(0, os.path.abspath('../..'))

# This tells Sphinx where your Django settings are
os.environ['DJANGO_SETTINGS_MODULE'] = 'my_site.settings'

# This initializes Django so Sphinx can parse your models/views
django.setup()