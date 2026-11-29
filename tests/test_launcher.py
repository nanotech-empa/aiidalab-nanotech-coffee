from html.parser import HTMLParser

from start import get_start_widget


def test_home_image_link_names_its_destination():
    tags = {}

    class LauncherParser(HTMLParser):
        def handle_starttag(self, tag, attrs):
            tags[tag] = dict(attrs)

    widget = get_start_widget("../coffee", "../../..", "../../../notebooks/apps/coffee")
    try:
        LauncherParser().feed(widget.value)
        assert tags["a"]["href"] == "../coffee/coffee.ipynb"
        assert tags["img"]["alt"] == "Open nanotech@coffee"
    finally:
        widget.close()

