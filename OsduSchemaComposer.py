import argparse
from Scripts.OsduSchemaComposer import OsduSchemaComposer
from Scripts.ManifestGenerator import ManifestGenerator
from Scripts.OsduApp import OsduApp


class MainComposer(object):
    def __init__(self):
        arguments = OsduSchemaComposer.arguments()
        if arguments.app:
            OsduApp.launch_app(arguments)
        elif arguments.crs_manifest:
            controls = {'r': 'CoordinateReferenceSystem.1.1.0,CoordinateTransformation.1.1.0', 'force': True,
                        'report_community': None, 'no_manifests': False, 'no_integrity_tests': True}
            args = argparse.Namespace(**controls)
            ManifestGenerator(args)
        else:
            OsduSchemaComposer(arguments)


if __name__ == '__main__':
    MainComposer()