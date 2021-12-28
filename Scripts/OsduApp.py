import wx
import os
import git
import argparse
from typing import Tuple
from Scripts.Constants import Constants
from Scripts.LocalRepo import LocalRepo
from Scripts.OsduSchemaComposer import OsduSchemaComposer
from Scripts.MainExampleGenerator import MainExampleGenerator
from Scripts.ErAnalyzer import ErAnalyzer
from Scripts.Progress import Progress
from Scripts.Logger import Logger


class OsduApp(wx.Frame):
    def __init__(self):
        wx.Frame.__init__(self, None, wx.ID_ANY, "OSDU Schema Generation", size=(700, 500))
        self.SetMinSize(wx.Size(500, 400))
        self._schema_repo_sid = None
        self._ref_values_repo_sid = None
        self.panel = wx.Panel(self)
        self.v_sizer = wx.BoxSizer(wx.VERTICAL)
        self.panel.SetSizer(self.v_sizer)
        self.__set_up_menubar()
        self.__schema_repo()
        self.__ensure_ref_values_repo_defined()
        self.__ref_values_repo()
        self.force, self.speculative = self.__options()
        size = self.__compose_btn()
        self.__example_gauge(size)
        self.__documentation_gauge(size)
        self.__log_window()

    def __compose_btn(self) -> wx.Size:
        bs = wx.BoxSizer(wx.HORIZONTAL)
        btn = wx.Button(self.panel, label='Compose Schemas')
        btn.Bind(wx.EVT_BUTTON, self.__on_start)
        bs.Add(btn, 0, wx.EXPAND | wx.ALL, 10)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_schemas(gauge)
        bs.Add(gauge, 1, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)
        return btn.GetSize()

    def __example_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Examples:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 0, wx.EXPAND | wx.ALL, 10)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_examples(gauge)
        bs.Add(gauge, 1, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __documentation_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Documentation:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 0, wx.EXPAND | wx.ALL, 10)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_documentation(gauge)
        bs.Add(gauge, 1, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __log_window(self):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        btn = wx.Button(self.panel, label='Save...')
        btn.Bind(wx.EVT_BUTTON, self.__on_save)
        bs.Add(btn, 0, wx.EXPAND | wx.ALL, 10)
        vbs = wx.BoxSizer(wx.VERTICAL)
        label = wx.StaticText(self.panel, label="Error Messages:", style=wx.ALIGN_LEFT)
        vbs.Add(label, 0, wx.ALL, 1)
        self.logs = wx.TextCtrl(self.panel, id=-1, value='', pos=wx.DefaultPosition,
                                size=(800, 800),
                                style=wx.TE_MULTILINE | wx.SUNKEN_BORDER)
        Logger.WIDGET = self.logs
        vbs.Add(self.logs, 1, wx.EXPAND | wx.ALL, 5)
        bs.Add(vbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP | wx.BOTTOM, border=5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP | wx.BOTTOM, border=5)

    def __set_up_menubar(self):
        menu_bar = wx.MenuBar()
        file_menu = wx.Menu()
        exit_menu = file_menu.Append(wx.ID_ANY, 'Exit', 'Exit the application')
        self.Bind(wx.EVT_MENU, self.__on_exit, exit_menu)
        menu_bar.Append(file_menu, "&File")
        self.SetMenuBar(menu_bar)

    def __schema_repo(self):
        repo = LocalRepo()
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Schema Repo Branch:", style=wx.ALIGN_RIGHT)
        bs.Add(label, 0, wx.EXPAND | wx.ALL, 10)
        branches = [str(branch) for branch in repo.repo.heads]
        combo = self.__create_combo(branches, bs, repo)
        self._schema_repo_sid = combo.GetId()

    def __ref_values_repo(self):
        repo = LocalRepo(Constants.REFERENCE_VALUES_REPO)
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Reference Values Repo Branch:", style=wx.ALIGN_RIGHT)
        bs.Add(label, 0, wx.EXPAND | wx.ALL, 10)
        branches = [str(branch) for branch in repo.repo.heads]
        combo = self.__create_combo(branches, bs, repo)
        self._ref_values_repo_sid = combo.GetId()

    def __create_combo(self, branches: list, bs: wx.BoxSizer, repo: LocalRepo) -> wx.ComboBox:
        combo = wx.ComboBox(self.panel, choices=branches)
        combo.ChangeValue(repo.branch_name)
        bs.Add(combo, 1, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)
        combo.Bind(wx.EVT_COMBOBOX, self.__on_schema_repo_branch_select)
        return combo

    def __options(self) -> Tuple[wx.CheckBox, wx.CheckBox]:
        bv = wx.BoxSizer(wx.VERTICAL)
        bs = wx.BoxSizer(wx.HORIZONTAL)
        force = wx.CheckBox(self.panel, label='Re-parse Proposal Workbooks')
        bs.Add(force, 0, wx.EXPAND | wx.ALL, 1)
        bv.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=0)
        bs = wx.BoxSizer(wx.HORIZONTAL)
        speculative = wx.CheckBox(self.panel, label='Proposal parsing is speculative')
        bs.Add(speculative, 0, wx.EXPAND | wx.ALL, 1)
        bv.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=0)
        self.v_sizer.Add(bv, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=10)
        return force, speculative

    def __on_schema_repo_branch_select(self, event):
        cid = event.EventObject.GetId()
        branch = event.EventObject.GetValue()
        if cid == self._ref_values_repo_sid:
            git = Constants.REFERENCE_VALUES_REPO
            print("You selected reference value repo " + branch + " from Combobox")
        elif cid == self._schema_repo_sid:
            git = None
        else:
            return
        repo = LocalRepo(git)
        br = repo.repo.heads[branch]
        br.checkout()

    def __on_save(self, event):
        with wx.FileDialog(self, "Save the log", wildcard="XYZ files (*.xyz)|*.txt",
                           style=wx.FD_SAVE) as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return  # the user changed their mind
            # Proceed loading the file chosen by the user
            pathname = fileDialog.GetPath()
            try:
                lines = self.logs.GetValue().split('\n')
                with open(pathname, 'w') as file:
                    file.writelines('\n'.join(lines))
            except IOError:
                wx.LogError("Cannot open file '{}'.".format(pathname))

    def __ensure_ref_values_repo_defined(self):
        with wx.DirDialog(self, "Select Path to Reference-Values Repository") as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                exit(-1)  # the user changed their mind
            # Proceed loading the file chosen by the user
            pathname = fileDialog.GetPath()
            if os.path.exists(pathname):
                try:
                    LocalRepo(path=pathname)
                    os.environ['REFERENCE_VALUES_REPO'] = pathname
                except git.InvalidGitRepositoryError as err:
                    exit('Error: The path is not a git repository\n{}'.format(str(err)))
            else:
                exit('Error: Invalid path')

    def __on_exit(self, event):
        self.Close()

    def __on_start(self, event):
        Progress.reset()
        print('Starting')
        parser = argparse.ArgumentParser(
            description="Compose a complete OSDU compliant production schema(s).")
        parser.add_argument('-e', type=str,
                            help='The entity name to compose (must match a file name with the same name); '
                                 'no argument: generate all schemas',
                            default=None)
        parser.add_argument('-speculative', action='store_true',
                            help='Create speculative schema definitions from proposals, independent of review status.',
                            default=False)
        parser.add_argument('-force', action='store_true',
                            help='Force the re-parsing of all proposal workbooks, independent of timestamps.',
                            default=False)
        parser.add_argument('-orphans', action='store_true',
                            help='Report types, which are not referenced by others (potential orphans).',
                            default=False)
        args = parser.parse_args()
        args.speculative = self.speculative.GetValue()
        args.force = self.force.GetValue()
        OsduSchemaComposer(arguments=args)
        MainExampleGenerator(quick=True)
        ErAnalyzer()


if __name__ == '__main__':
    app = wx.App(False)
    frame = OsduApp()
    app.SetTopWindow(frame)
    frame.Show()
    app.MainLoop()
