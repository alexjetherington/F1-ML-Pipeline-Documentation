# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys

# -------------------------------------------------------------------
# 🔧 Path setup
# -------------------------------------------------------------------
sys.path.insert(0, os.path.abspath("../.."))

# -------------------------------------------------------------------
# 📘 Project information
# -------------------------------------------------------------------
project = "F1 ML Pipeline"
author = "Alex Etherington"
release = "1.0"

# -------------------------------------------------------------------
# ⚙️ General configuration
# -------------------------------------------------------------------
extensions = [
    # Automatically document docstrings
    "sphinx.ext.autodoc",

    # Support NumPy / Google style docstrings
    "sphinx.ext.napoleon",

    # Show source code links in docs
    "sphinx.ext.viewcode",

    # Better type hint rendering
    "sphinx_autodoc_typehints",
]

# Tell Sphinx where your modules are
autodoc_mock_imports = [
    "pandas",
    "numpy",
    "sklearn",
    "matplotlib",
    "seaborn",
    "PIL",
    "tkinter",
]

# -------------------------------------------------------------------
# 📄 Napoleon settings
# -------------------------------------------------------------------
napoleon_google_docstring = False
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True
napoleon_use_param = True
napoleon_use_rtype = True

# -------------------------------------------------------------------
# HTML output
# -------------------------------------------------------------------
html_theme = "sphinx_rtd_theme"

html_static_path = ["_static"]

html_show_sourcelink = True
html_show_sphinx = False

add_module_names = False  # removes long "src.modelling.module" prefixes
toc_object_entries_show_parents = "hide"
