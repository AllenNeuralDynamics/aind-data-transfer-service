"""Configuration file for the Sphinx documentation builder."""

#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
from datetime import date

# -- Path Setup --------------------------------------------------------------
from importlib.metadata import version as get_version
from os.path import abspath, dirname
from pathlib import Path

current_year = date.today().year

# Placeholder values for required settings, so autodoc can import the server.
# Keep this list in sync with the required fields in settings.py.
for _name in [
    "APP_SECRET_KEY",
    "AIND_AIRFLOW_SERVICE_URL",
    "AIND_AIRFLOW_SERVICE_JOBS_URL",
    "AIND_AIRFLOW_SERVICE_USER",
    "AIND_AIRFLOW_SERVICE_PASSWORD",
    "AIND_AIRFLOW_PARAM_PREFIX",
    "AIND_METADATA_SERVICE_PROJECT_NAMES_URL",
]:
    os.environ.setdefault(_name, "docs")

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = Path(dirname(dirname(dirname(abspath(__file__))))).name
copyright = f"{current_year}, Allen Institute for Neural Dynamics"
author = "Allen Institute for Neural Dynamics"
release = get_version("aind-data-transfer-service-server")

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.duration",
    "sphinx.ext.doctest",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
]
templates_path = ["_templates"]
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "furo"
html_static_path = ["_static"]
html_favicon = "_static/favicon.ico"
html_theme_options = {
    "light_logo": "light-logo.svg",
    "dark_logo": "dark-logo.svg",
}

# If true, "Created using Sphinx" is shown in the HTML footer. Default is True.
html_show_sphinx = False

# If true, "(C) Copyright ..." is shown in the HTML footer. Default is True.
html_show_copyright = False
