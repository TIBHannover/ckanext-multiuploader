"""Cover controller helpers that only depend on CKAN configuration."""

import pytest
from ckan.plugins import toolkit

from ckanext.multiuploader.controllers import UploadController


def test_get_upload_limit_missing(monkeypatch):
    monkeypatch.delitem(toolkit.config, "ckan.max_resource_size", raising=False)
    assert UploadController.get_upload_limit() == "unknown"


@pytest.mark.parametrize(
    ("configured", "expected"),
    [
        (1000, "1"),
        ("2500", "2"),
        (500, "0.5"),
        ("999", "0.999"),
    ],
)
def test_get_upload_limit_configured(monkeypatch, configured, expected):
    monkeypatch.setitem(toolkit.config, "ckan.max_resource_size", configured)
    assert UploadController.get_upload_limit() == expected


@pytest.mark.parametrize(
    ("plugins", "expected"),
    [
        ("multiuploader cancel_dataset_creation", True),
        (["multiuploader", "cancel_dataset_creation"], True),
        ("multiuploader", False),
        ("multiuploader cancel_dataset_creation_extra", False),
        ([], False),
    ],
)
def test_cancel_dataset_plugin_is_enabled(monkeypatch, plugins, expected):
    monkeypatch.setitem(toolkit.config, "ckan.plugins", plugins)
    assert UploadController.cancel_dataset_plugin_is_enabled() is expected


@pytest.mark.parametrize(
    ("root_path", "expected"),
    [
        ("/sfb1368/ckan", "1368"),
        ("/sfb1153/ckan", "1153"),
        ("/another/ckan", "1368"),
    ],
)
def test_which_sfb_multiuploader(monkeypatch, root_path, expected):
    monkeypatch.setitem(toolkit.config, "ckan.root_path", root_path)
    assert UploadController.which_sfb_multiuploader() == expected


def test_which_sfb_multiuploader_missing(monkeypatch):
    monkeypatch.delitem(toolkit.config, "ckan.root_path", raising=False)
    assert UploadController.which_sfb_multiuploader() == "1368"
