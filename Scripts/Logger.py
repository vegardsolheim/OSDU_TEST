import os
import wx

from Scripts.Constants import Constants


class FatalOsduComposerException(Exception):
    def __init__(self, message):
        if Logger.WIDGET is None:
            print(' ', flush=True)  # this is to get the context of the exception printed before the exception
        super().__init__(message)
        if Logger.WIDGET is None:
            exit(message)  # we are not in an APP context, which catches the exception


class Logger(object):
    SPELLING = []
    ERRORS = []
    WIDGET = None
    __STAGE_INFO = []
    __STAGE_INFO_WIDGET = None

    @staticmethod
    def reset():
        Logger.SPELLING = []
        Logger.ERRORS = []
        Logger.state_info_reset()

    def __init__(self):
        """Static class, no init required"""
        pass

    @staticmethod
    def log_spelling(text: str):
        if text not in Logger.SPELLING:
            Logger.SPELLING.append(text)

    @staticmethod
    def log_error_or_warning(text: str, immediate=False):
        print(text)
        if not immediate and text not in Logger.ERRORS:
            Logger.ERRORS.append(text)
        if immediate and Logger.WIDGET is not None:
            Logger.WIDGET.AppendText(f'\n{text}')

    @staticmethod
    def report(report_spelling=True, what=''):
        print('\n')
        topic = what.split('\n')[0]  # only take first line
        topic = f' for {topic}' if what else what
        content = ''  # clear the SPELLING_ERROR_REPORT content
        if len(Logger.SPELLING) > 0:
            if Logger.WIDGET is not None:
                Logger.WIDGET.AppendText('\nSpelling mistakes?:\n')
                Logger.WIDGET.AppendText('\n'.join(Logger.SPELLING))
            print('\nSpelling mistakes?')
            print('\n'.join(Logger.SPELLING))
            content = '\n'.join(Logger.SPELLING)
        elif report_spelling:
            print('No spelling errors found.')
        if len(Logger.ERRORS) > 0:
            if Logger.WIDGET is not None:
                Logger.WIDGET.AppendText(f'\nErrors, warnings or infos (summary){topic}:\n')
                Logger.WIDGET.AppendText('\n'.join(Logger.ERRORS))
                wx.Yield()
            else:
                print('\nErrors, warnings or infos (summary):')
                print('\n'.join(Logger.ERRORS))
        else:
            print('Success: No Errors or Warnings.')
            if Logger.WIDGET is not None:
                Logger.WIDGET.AppendText(f'\nSuccess: No Errors or Warnings{topic}\n')
        # Reset
        Logger.ERRORS = []
        Logger.SPELLING = []
        if report_spelling:
            path = os.path.join(Constants.SCHEMA_ROOT, Constants.SPELLING_ERROR_REPORT)
            with open(path, "w", encoding=Constants.UTF8) as text_file:
                text_file.write(content)

    @staticmethod
    def error_abort(error_message: str):
        Logger.ERRORS.append(error_message)
        Logger.report(False)
        if Logger.WIDGET is not None:
            Logger.WIDGET.AppendText('\nProcess aborted! Fatal errors and warnings (summary):\n')
            Logger.log_error_or_warning(error_message)
            Logger.WIDGET.AppendText('\n'.join(Logger.ERRORS))
            raise FatalOsduComposerException(error_message)
        else:
            Logger.log_error_or_warning(error_message)
            exit(-1)

    @staticmethod
    def stage_info_widget_set(widget):
        Logger.__STAGE_INFO_WIDGET = widget

    @staticmethod
    def stage_info_push(info: str, flush=False):
        if not Logger.__STAGE_INFO_WIDGET:
            return
        Logger.__STAGE_INFO.append(info)
        Logger.__STAGE_INFO_WIDGET.SetLabel(' - '.join(Logger.__STAGE_INFO))
        if flush:
            wx.Yield()

    @staticmethod
    def stage_info_pop():
        if not Logger.__STAGE_INFO_WIDGET:
            return
        if Logger.__STAGE_INFO:
            Logger.__STAGE_INFO = Logger.__STAGE_INFO[:-1]
        Logger.__STAGE_INFO_WIDGET.SetLabel(' - '.join(Logger.__STAGE_INFO))

    @staticmethod
    def state_info_reset():
        if not Logger.__STAGE_INFO_WIDGET:
            return
        Logger.__STAGE_INFO = []
        Logger.__STAGE_INFO_WIDGET.SetLabel('')

