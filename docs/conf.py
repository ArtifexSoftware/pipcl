# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

# To build:
#
#   * Enter venv.
#   * pip install sphinx
#   * sphinx-build -M html docs docs/_build
#   * firefox docs/_build/html/index.html
#
import sys

project = 'pipcl'
copyright = '2026, Artifex'
author = 'Julian Smith'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

sys.path.append('.')

extensions = [
        'sphinx.ext.duration',
        'sphinx.ext.doctest',
        
        'sphinx.ext.autodoc',
        'sphinx.ext.autosummary',
        'autodocsumm',  # https://pypi.org/project/autodocsumm/
        
        # Understand Google-style doc-comments. See
        # https://sphinx-rtd-tutorial.readthedocs.io/en/latest/docstrings.html
        #
        'sphinx.ext.napoleon',
        
        'tree_plugin',
        ]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'classic'
html_static_path = ['_static']

import os
import shutil
import subprocess

root = os.path.normpath(f'{__file__}/../..')

subprocess.run(f'pip install autodocsumm', shell=1, check=1)

# Create fake pipcl install so that sphinx can import pipcl.
#
# Would prefer to pip install pipcl, but this fails with recursive building of
# pipcl if setup.py:build() attempts to build docs (even in a separate venv).
temp_pipcl = f'{root}/_temp/pipcl'
shutil.rmtree(temp_pipcl, ignore_errors=1)
os.makedirs(temp_pipcl, exist_ok=True)
shutil.copy2(f'{root}/src/pipcl.py', f'{temp_pipcl}/__init__.py')
shutil.copy2(f'{root}/src/wdev.py', f'{temp_pipcl}/')
sys.path.insert(0, f'{root}/_temp')
        

autoclass_content = 'both'
maximum_signature_line_length = 40
default_role = 'any'

locale_dirs = ['locale']
gettext_compact = False
#language = 'de'

