import argparse
from Scripts.OsduSchemaComposer import OsduSchemaComposer
from Scripts.OsduApp import OsduApp


class MainComposer(object):
    def __init__(self):
        arguments = OsduSchemaComposer.arguments()
        if arguments.app:
            OsduApp.launch_app(arguments)
        else:
            OsduSchemaComposer(arguments)


if __name__ == '__main__':
    MainComposer()