"""Super-Pharm listing: a page that isn't the file grid must fail loudly."""

import pytest

from israeli_prices import FileNotFound, FileType, PortalError, get_adapter

GRID = (
    '<html><title>Super-Pharm prices</title><table data-total-rows="{total}">{rows}</table></html>'
)
ROW = '<a href="/Download/{name}?bucketName=prices">{name}</a>'


class FakeResponse:
    def __init__(self, text: str, status_code: int = 200):
        self.text = text
        self.content = text.encode()
        self.status_code = status_code


class FakeClient:
    def __init__(self, response: FakeResponse):
        self.response = response

    def get(self, url, params=None):
        return self.response


def adapter_serving(text: str, status_code: int = 200):
    return get_adapter("super-pharm", client=FakeClient(FakeResponse(text, status_code)))


def test_listing_yields_files_from_the_grid():
    name = "Stores7290172900007-000-20261201-070018.gz"
    ad = adapter_serving(GRID.format(total=1, rows=ROW.format(name=name)))
    ref = ad.latest(FileType.STORES)
    assert ref.name == name
    assert ref.url.startswith("https://prices.super-pharm.co.il/Download/")


def test_empty_grid_still_means_no_file():
    # a real empty result renders the grid with total-rows="0"
    ad = adapter_serving(GRID.format(total=0, rows=""))
    with pytest.raises(FileNotFound):
        ad.latest(FileType.STORES)


def test_non_listing_page_raises_portal_error_with_status_and_title():
    # e.g. a WAF block page served with a 2xx status (Super-Pharm uses 247)
    block = "<html><head><title>Access denied</title></head><body>blocked</body></html>"
    ad = adapter_serving(block, status_code=247)
    with pytest.raises(PortalError) as exc:
        ad.latest(FileType.STORES)
    msg = str(exc.value)
    assert "HTTP 247" in msg
    assert "not a file listing" in msg
    assert f"{len(block)} bytes" in msg
    assert "'Access denied'" in msg
