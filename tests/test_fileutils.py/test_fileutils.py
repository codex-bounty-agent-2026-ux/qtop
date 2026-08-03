import logging

from qtop_py import fileutils


class _Archive:
    def __init__(self, error):
        self.error = error

    def add(self, *_args, **_kwargs):
        raise self.error


def test_add_to_sample_skips_missing_files_with_context(caplog):
    archive = _Archive(FileNotFoundError("gone"))

    with caplog.at_level(logging.ERROR):
        result = fileutils.add_to_sample(["missing.out"], archive)

    assert result is archive
    assert "Could not add missing.out to sample archive: gone" in caplog.text

