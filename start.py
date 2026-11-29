import ipywidgets as ipw


def get_start_widget(appbase, jupbase, notebase):
    return ipw.HTML(
        f"""
    <div align="center">
        <a href="{appbase}/coffee.ipynb" target="_blank">
            <img src="https://github.com/nanotech-empa/aiidalab-nanotech-coffee/blob/main/logo.jpg?raw=true" alt="Open nanotech@coffee" height="120" width="243">
        </a>
    </div>"""
    )
