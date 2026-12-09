
import sys
from pathlib import Path

# Add the project root to Python's module search path.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

# Project information
project = "BankAccount Manager"
copyright = "2026, Yarrow-Mullein Bank"
author = "Kavya Merai"
release = "1.0.0"

# Sphinx extensions
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

# HTML documentation theme
html_theme = "sphinx_rtd_theme"

# Autodoc configuration
autodoc_default_options = {
    "members": True,
    "undoc-members": True,
    "inherited-members": False,
    "show-inheritance": True,
    "private-members": False,
    "special-members": False,
    "member-order": "alphabetical",
}

# Do not document inherited Qt/PySide methods.
autodoc_inherit_docstrings = False

# Display type hints in descriptions.
autodoc_typehints = "description"

# Keep documentation output clean.
nitpicky = False
