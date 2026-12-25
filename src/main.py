"""Launch the MVC console application."""

from src.controller.application_controller import ApplicationController


def main():
    ApplicationController().run()


if __name__ == "__main__":
    main()
