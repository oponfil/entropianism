"""Apply the same link behavior to the hero and both Material menus."""


def on_post_page(output, **kwargs):
    belt = '<a href="https://belt.entropianism.org"'
    return output.replace(belt, belt + ' target="_blank" rel="noopener"')
