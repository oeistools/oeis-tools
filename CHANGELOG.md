# Changelog

All notable changes to oeis-tools are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- The README shows five badges (PyPI, CI, Python, licence,
  documentation), and its licence link works on PyPI.
- The code keeps to 79 characters per line and 72 in comments and
  docstrings (ruff `line-length = 79`, `max-doc-length = 72`). Nothing
  changes for users.
- The `dev` extra needs `twine>=6.2` (was 5.1).

### Removed

- **INCOMPATIBLE:** Python 3.9 is no longer supported; oeis-tools needs
  Python 3.10 or later. 3.9 reached its end of life in October 2025, and
  CI can no longer test it. CI now tests Python 3.10 to 3.14.
- Dependabot (`.github/dependabot.yml`): dependencies and GitHub Actions
  are updated by hand, as in ER2.

## [0.2.1]

Earlier versions are described in the
[GitHub releases](https://github.com/oeistools/oeis-tools/releases).
