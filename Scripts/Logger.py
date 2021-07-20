import os

from Scripts.Constants import Constants


class Logger(object):
    SPELLING = list()
    ERRORS = list()

    def __init__(self):
        """Static class, no init required"""
        pass

    @staticmethod
    def log_spelling(text: str):
        if text not in Logger.SPELLING:
            Logger.SPELLING.append(text)

    @staticmethod
    def log_error_or_warning(text: str):
        print(text)
        if text not in Logger.ERRORS:
            Logger.ERRORS.append(text)

    @staticmethod
    def report(report_spelling=True):
        print('\n')
        if len(Logger.SPELLING) > 0:
            print('\nSpelling mistakes?')
            print('\n'.join(Logger.SPELLING))
            path = os.path.join(Constants.SCHEMA_ROOT, Constants.SPELLING_ERROR_REPORT)
            with open(path, "w", encoding=Constants.UTF8) as text_file:
                text_file.write('\n'.join(Logger.SPELLING))
        elif report_spelling:
            print('No spelling errors found.')
        if len(Logger.ERRORS) > 0:
            print('\nErrors and warnings (summary):')
            print('\n'.join(Logger.ERRORS))
        else:
            print('Success: No Errors or Warnings.')

    @staticmethod
    def error_abort(error_message: str):
        Logger.log_error_or_warning(error_message)
        Logger.report(False)
        exit(-1)
