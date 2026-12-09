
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

# Automatically document class members.
autodoc_default_options = {
    "members": True,
    "undoc-members": True,
    "inherited-members": True,
    "show-inheritance": True,
    "special-members": True,
    "private-members": False,
    "member-order": "alphabetical",
}

autodoc_typehints = "description"
