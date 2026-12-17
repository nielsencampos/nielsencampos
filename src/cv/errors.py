"""Errors of the build, separate from the errors of reading the data (cv.load.DataError)."""


class BuildError(Exception):
    """The data is valid but cannot be built as asked: a todo, a missing translation, a LinkedIn
    limit. The message says what and where."""
