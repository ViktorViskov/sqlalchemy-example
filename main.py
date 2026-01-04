from composition_root import CompositionRoot
from application import Application


def main() -> None:
    composition_root = CompositionRoot()
    app = Application(composition_root)
    app.start()


main()
