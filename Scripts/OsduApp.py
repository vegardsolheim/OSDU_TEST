import wx
import os
import git
import datetime
import threading
from time import sleep
from tzlocal import get_localzone
from git import GitCommandError
from typing import Tuple, Union
from Scripts.Constants import Constants
from Scripts.LocalRepo import LocalRepo, BranchStatusReport
from Scripts.OsduSchemaComposer import OsduSchemaComposer
from Scripts.MainExampleGenerator import MainExampleGenerator, ExampleGeneratorArguments
from Scripts.ErAnalyzer import ErAnalyzer, ErAnalyzerArguments
from Scripts.Progress import Progress
from Scripts.Logger import Logger, FatalOsduComposerException
from Scripts.EntityDependencies import EntityDependencies
from Scripts.UserGuide import ValidateInternalLinks, Glossary, UsageGuide
from Scripts.Utility import Utility
from Scripts.MarkdownJsonFragmentMerger import MarkdownJsonFragmentMerger
from Scripts.GenerateProposedReferenceValueWorkbooks import GenerateProposedReferenceValueWorkbooks
from Scripts.ReferenceDataOrphanCheck import ReferenceDataOrphanCheck
from Scripts.SchemaUpgradeConfiguration import SchemaUpgradeConfiguration, SchemaUpgradeReferenceCatalog
from Scripts.SchemaUpgradeConfigurationTester import SchemaUpgradeTester
from Scripts.ManifestGeneratorRunner import ManifestGeneratorRunner


class PairedRepos(object):
    PR_SETUP = '.PairedRepositories.json'
    PATH = None
    RV_REPO = 'ReferenceValueRepo'
    BRANCH_PAIRS = 'BranchPairs'
    COMMUNITY = 'CommunityMirror'

    def __init__(self):
        self.PATH = os.path.join(Constants.SCHEMA_ROOT, self.PR_SETUP)
        if os.path.exists(self.PATH):
            self.setup = Utility.load_json(self.PATH)
            Constants.REFERENCE_VALUES_REPO = self.setup.get(self.RV_REPO)
        else:
            self.setup = {self.RV_REPO: None, self.BRANCH_PAIRS: {}}

    def set_reference_value_repo(self, path: str):
        self.setup[self.RV_REPO] = path
        self.save()

    def set_branch_pair(self, schema_branch: Union[str, None], reference_value_branch: Union[str, None]):
        if schema_branch is not None and reference_value_branch is not None:
            self.setup[self.BRANCH_PAIRS][schema_branch] = reference_value_branch
            self.save()

    def get_reference_value_branch(self, schema_branch: str) -> Union[str, None]:
        if schema_branch is not None:
            return self.setup[self.BRANCH_PAIRS].get(schema_branch)
        return None

    def get_community_mirror(self) -> Union[str, None]:
        return self.setup.get(self.COMMUNITY)

    def set_community_mirror(self, community: Union[str, None]):
        if community is not None:
            self.setup[self.COMMUNITY] = community
            self.save()

    def save(self):
        Utility.save_json(self.setup, self.PATH, True)


class OsduApp(wx.Frame):
    ARGUMENTS = None

    def __init__(self):
        self.__runner = None
        self.__runner_thread = None
        self.__override_manifest_generator_option = None
        self.__last_generator_message = ''
        self.__manifest_generator_options = None
        self.widget_to_function = {}
        self.schema_repo_branch = None
        self.schema_branch_combo = None
        self.community = None
        self.paired_repos = PairedRepos()
        community_repo = self.paired_repos.get_community_mirror()
        if community_repo is not None:
            os.environ['COMMUNITY_SCHEMA_REPO'] = community_repo
        if self.__on_windows():
            wx.Frame.__init__(self, None, title="OSDU Schema Generation")
        else:
            wx.Frame.__init__(self, None, title="OSDU Schema Generation", size=(750, 600))
        self.SetMinSize(wx.Size(750, 600))
        self._schema_repo_sid = None
        self.panel = wx.Panel(self)
        self.v_sizer = wx.BoxSizer(wx.VERTICAL)
        self.panel.SetSizer(self.v_sizer)
        self.schema_repo = LocalRepo()
        self.__set_up_menubar()
        self.__schema_repo()
        try_again = Constants.REFERENCE_VALUES_REPO is None
        while try_again:
            try_again = not self.__ensure_ref_values_repo_defined()
        self.__community_repo()
        self.force, self.speculative = self.__options()
        size = self.__compose_btn()
        self.__reference_value_gauge(size)
        self.__example_gauge(size)
        self.__documentation_gauge(size)
        self.__guide_examples_gauge(size)
        self.__upgrade_resources_gauge(size)
        self.__log_window()

    @staticmethod
    def __on_windows() -> bool:
        return os.name == 'nt'

    def __compose_btn(self) -> wx.Size:
        bs = wx.BoxSizer(wx.HORIZONTAL)
        btn = wx.Button(self.panel, label='Run Schema Generation')
        btn.Bind(wx.EVT_BUTTON, self.__on_start)
        bs.Add(btn, 1, wx.EXPAND | wx.ALL, 10)
        self.composer_to_run = self.__create_check_box(bs)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_schemas(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)
        return btn.GetSize()

    def __reference_value_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Reference Values:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.reference_values_to_run = self.__create_check_box(bs, preset=False)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_reference_values(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __example_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Examples:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.example_to_run = self.__create_check_box(bs)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_examples(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __documentation_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Documentation:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.documentation_to_run = self.__create_check_box(bs)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_documentation(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __guide_examples_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Guides/JSON Injection:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.guides_to_run = self.__create_check_box(bs, preset=False)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_guides_examples(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __upgrade_resources_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Schema Upgrades:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.upgrades_to_run = self.__create_check_box(bs, preset=False)
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_schema_upgrade(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __create_check_box(self, bs: wx.BoxSizer, preset=True) -> wx.CheckBox:
        cb = wx.CheckBox(self.panel)
        cb.SetValue(preset)
        bs.Add(cb, 0, wx.EXPAND | wx.ALL, 1)
        return cb

    def __log_window(self):
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        btn = wx.Button(self.panel, label='Save...')
        btn.Bind(wx.EVT_BUTTON, self.__on_save)
        hbs.Add(btn, 1, wx.EXPAND | wx.ALL, 10)
        vbs = wx.BoxSizer(wx.VERTICAL)
        label = wx.StaticText(self.panel, label="Error and Warning Messages:", style=wx.ALIGN_LEFT)
        vbs.Add(label, 1, wx.EXPAND | wx.ALL, 5)
        self.logs = wx.TextCtrl(self.panel, id=-1, value='', pos=wx.DefaultPosition,
                                size=(2000, 800),
                                style=wx.TE_MULTILINE | wx.SUNKEN_BORDER | wx.HSCROLL | wx.TE_READONLY)
        Logger.WIDGET = self.logs
        vbs.Add(self.logs, 3, wx.EXPAND | wx.ALL, 5)
        hbs.Add(vbs, 1, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP | wx.BOTTOM, border=5)
        self.v_sizer.Add(hbs, flag=wx.EXPAND | wx.ALL, border=5)

    def __set_up_menubar(self):
        menu_bar = wx.MenuBar()
        file_menu = wx.Menu()
        exit_menu = file_menu.Append(wx.ID_ANY, 'Exit', 'Exit the application')
        self.Bind(wx.EVT_MENU, self.__on_exit, exit_menu)
        menu_bar.Append(file_menu, "&File")
        self.__setup_function_menu(menu_bar)
        self.__manifest_generator_option_widgets = self.__setup_manifest_generator_options(menu_bar)
        self.SetMenuBar(menu_bar)

    def __setup_function_menu(self, menu_bar: wx.MenuBar):
        functions_menu = wx.Menu()
        m_widget = functions_menu.Append(wx.ID_ANY, 'Report Orphan Types',
                                         'Report types, which are not referred to by any other type.'
                                         'Unused reference-data types are considered real orphans.')
        self.__populate_widget_function_lookup(m_widget, self.__on_report_orphans,
                                               'Entity Types, which are not referred to by other types:\n')
        m_widget = functions_menu.Append(wx.ID_ANY, 'Analyse and report reference values schemas/workbooks/manifests',
                                         'Report types, which do not have schema and workbook and manifest.'
                                         'Also report duplicate workbook and manifest files (Authoring/Published).')
        self.__populate_widget_function_lookup(m_widget, self.__report_reference_value_problems,
                                               'Report types, which do not have schema and workbook and manifest.\n'
                                               'Also report duplicate workbook and manifest files '
                                               '(Authoring/Published or FIXED/OPEN/LOCAL/Missing).\n')
        m_widget = functions_menu.Append(wx.ID_ANY, 'Validate Internal &Links',
                                         'Look for broken hyperlinks in the repository.\n')
        self.__populate_widget_function_lookup(m_widget, ValidateInternalLinks().validate,
                                               'Validate internal Hyperlinks: ')
        m_widget = functions_menu.Append(wx.ID_ANY, 'Refresh Usage Guide and Glossary, validate Hyperlinks',
                                         'Refresh Usage Guide chapter numbering, update Glossary and index, '
                                         'look for broken hyperlinks in the repository.\n')
        self.__populate_widget_function_lookup(m_widget, self.__usage_guide_glossary_validate_hyperlinks,
                                               'Usage Guide, Glossary: ')
        functions_menu.AppendSeparator()
        m_widget = functions_menu.Append(wx.ID_ANY, 'Create Reference Value workbooks for new '
                                                    'reference-data Schemas')
        self.__populate_widget_function_lookup(m_widget, self.__create_missing_reference_value_workbooks,
                                               'Creating missing Excel workbooks in the reference-values repos.\n')
        functions_menu.AppendSeparator()
        m_widget = functions_menu.Append(wx.ID_ANY, 'Create Remote Branch Report',
                                         'Create Remote Branch Report.\n')
        self.__populate_widget_function_lookup(m_widget, self.__branch_report,
                                               'Creating a status report about the remote branches.\n')
        menu_bar.Append(functions_menu, "&Functions")

    def __setup_manifest_generator_options(self, menu_bar) -> dict:
        options = wx.Menu()
        m_widget = options.Append(wx.ID_ANY, 'Force re-parsing of all workbooks',
                                  'Independent of the last modification dates, re-parse the '
                                  'reference value workbooks to generate the manifests.',
                                  kind=wx.ITEM_CHECK)
        options.Check(m_widget.Id, True)
        result = {'Reparse': m_widget.Id}
        self.__populate_widget_function_lookup(m_widget, self.__generator_options,
                                               'Force re-parsing of all workbooks.\n')
        m_widget = options.Append(wx.ID_ANY, 'Run integrity tests on generated manifests',
                                  'Check manifests for referential integrity and record sequence.',
                                  kind=wx.ITEM_CHECK)
        options.Check(m_widget.Id, False)
        result['IntegrityTest'] = m_widget.Id
        self.__populate_widget_function_lookup(m_widget, self.__generator_options,
                                               'Run integrity tests on manifests.\n')
        options.AppendSeparator()
        options.AppendSeparator()
        m_widget = options.Append(wx.ID_ANY, 'Compare against Community Repo',
                                  'Check manifests against Community Repository and '
                                  'compute changed, added and dropped records (the latter are clearly undesirable).')
        result['CommunityCompare'] = m_widget.Id
        self.__populate_widget_function_lookup(m_widget, self.__generator_options,
                                               'Run integrity tests on manifests.\n')

        menu_bar.Append(options, "&Manifest Generator Options")

        self.__manifest_generator_options = options
        return result

    def __set_manifest_generator_option(self, option: str):
        self.__override_manifest_generator_option = option

    def __get_manifest_generator_options(self) -> str:
        options = []
        if self.__override_manifest_generator_option:
            return self.__override_manifest_generator_option
        if not self.__manifest_generator_options.IsChecked(self.__manifest_generator_option_widgets['IntegrityTest']):
            options.append('-no_integrity_tests')
        if self.__manifest_generator_options.IsChecked(self.__manifest_generator_option_widgets['Reparse']):
            options.append('-force')
        return ' '.join(options)

    @staticmethod
    def __usage_guide_glossary_validate_hyperlinks():
        ug = UsageGuide()
        Glossary(ug)
        ValidateInternalLinks().validate()

    def __populate_widget_function_lookup(self, widget, function, message: str):
        self.widget_to_function[widget.GetId()] = (function, message)
        self.Bind(wx.EVT_MENU, self.__on_menu_bar_callback, widget)

    def __schema_repo(self):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Schema Repo Branch:", style=wx.ALIGN_RIGHT)
        combo = self.__create_combo(bs, label, self.schema_repo)
        self.schema_branch_combo = combo
        self._schema_repo_sid = combo.GetId()
        self.schema_repo_branch = self.schema_repo.branch_name
        self.reference_value_repo_branch = self.paired_repos.get_reference_value_branch(self.schema_repo.branch_name)

    def __community_repo(self):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        btn = wx.Button(self.panel, label='Local OSDU Community Mirror Repository...')
        btn.Bind(wx.EVT_BUTTON, self.__on_community_select)
        bs.Add(btn, 0, wx.EXPAND | wx.ALL, 10)
        self.community = wx.TextCtrl(self.panel, value=str(self.paired_repos.get_community_mirror()),
                                     style=wx.SUNKEN_BORDER | wx.TE_READONLY | wx.TE_NO_VSCROLL)
        bs.Add(self.community, 1, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __create_combo(self, bs: wx.BoxSizer, label: wx.StaticText, repo: LocalRepo) -> wx.ComboBox:
        branches = [str(branch) for branch in repo.repo.heads]
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        style = 0 if self.__on_windows() else wx.CB_READONLY
        combo = wx.ComboBox(self.panel, choices=branches, style=style, name=str(LocalRepo))
        combo.ChangeValue(repo.branch_name)
        bs.Add(combo, 2, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)
        combo.Bind(wx.EVT_COMBOBOX, self.__on_schema_repo_branch_select)
        combo.Bind(wx.EVT_COMBOBOX_DROPDOWN, self.__on_schema_repo_dropdown)
        return combo

    def __options(self) -> Tuple[wx.CheckBox, wx.CheckBox]:
        vbs = wx.BoxSizer(wx.VERTICAL)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        force = wx.CheckBox(self.panel, label='Re-parse Proposal Workbooks')
        hbs.Add(force, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        speculative = wx.CheckBox(self.panel, label='Proposal parsing is speculative')
        hbs.Add(speculative, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        self.v_sizer.Add(vbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=15)
        return force, speculative

    def __on_schema_repo_branch_select(self, event):
        cid = event.EventObject.GetId()
        branch = event.EventObject.GetValue()
        self.__set_branch(cid, branch)

    def __on_schema_repo_dropdown(self, event):
        repo = self.schema_repo
        widget = self.schema_branch_combo
        branches = [str(branch) for branch in repo.repo.heads]
        already_known = widget.Items
        for branch in branches:
            if branch not in already_known:
                widget.Append(branch)

    def __set_branch(self, cid: int, branch: str):
        if cid != self._schema_repo_sid:
            return
        if self.__try_set_branch(None, branch):
            self.schema_repo_branch = branch
        if self.schema_branch_combo is not None and branch is not None:
            self.schema_branch_combo.ChangeValue(branch)


    def __try_set_branch(self, repo_path: Union[str, None], branch: str) -> bool:
        repo = LocalRepo(repo_path)
        if branch not in repo.repo.heads:
            with wx.GenericMessageDialog(self, f'Branch {branch} no longer exists', style=wx.OK) as message:
                message.ShowModal()
            return False
        try:
            br = repo.repo.heads[branch]
            br.checkout()
        except GitCommandError as err:
            with wx.GenericMessageDialog(self, f'GitLab Error\n{str(err)}', style=wx.OK) as message:
                message.ShowModal()
            return False
        return True

    def __on_save(self, event):
        with wx.FileDialog(self, "Save the log", wildcard="XYZ files (*.log)|*.txt",
                           style=wx.FD_SAVE) as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return  # the user changed their mind
            pathname = fileDialog.GetPath()
            try:
                lines = self.logs.GetValue().split('\n')
                with open(pathname, 'w') as file:
                    file.writelines('\n'.join(lines))
            except IOError:
                wx.LogError(f"Cannot open file '{pathname}'.")

    def __ensure_ref_values_repo_defined(self) -> bool:
        with wx.DirDialog(self, "Select Path to Reference-Values Repository") as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                self.Close()  # the user changed their mind
            pathname = fileDialog.GetPath()
            if os.path.exists(pathname):
                try:
                    repo = LocalRepo(path=pathname)
                    os.environ['REFERENCE_VALUES_REPO'] = pathname
                    Constants.REFERENCE_VALUES_REPO = pathname
                    readme = os.path.join('Manifests', 'README.md')
                    sha, time = repo.last_commit(readme)
                    if sha is not None:
                        self.paired_repos.set_reference_value_repo(pathname)
                        return True
                    msg = f'Error: The path is not a git repository or not the reference-value repository\npath: ' \
                          f'{pathname}'

                except git.InvalidGitRepositoryError as err:
                    msg = f'Error: The path is not a git repository\n{str(err)}'
            else:
                msg = 'Error: Invalid path'
            with wx.GenericMessageDialog(self, msg, style=wx.OK) as message:
                message.ShowModal()
            return False

    def __on_exit(self, event):
        self.Close()

    def __on_menu_bar_callback(self, event):
        mid = event.GetId()
        if mid in self.widget_to_function:
            try:
                self.__execute_menubar_function(mid)
            except FatalOsduComposerException as err:
                with wx.GenericMessageDialog(self, f'Fatal Error\n{str(err)}', style=wx.OK) as message:
                    message.ShowModal()
        else:
            Logger.log_error_or_warning('Error: Could not figure out which function to execute.')

    def __execute_menubar_function(self, mid):
        menubar_function, message = self.widget_to_function[mid]
        Logger.reset()
        self.__start_and_finish_logging(start=True, message=message)
        menubar_function(mid)
        Logger.report(report_spelling=False)
        self.__start_and_finish_logging(start=False)

    @staticmethod
    def __on_report_orphans():
        EntityDependencies.report_orphans()

    def __on_community_select(self, event):
        with wx.DirDialog(self, "Select Path to Community Mirror Repository") as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return
            msg = None
            # Proceed loading the file chosen by the user
            pathname = fileDialog.GetPath()
            if os.path.exists(pathname):
                try:
                    repo = LocalRepo(path=pathname)
                    os.environ['COMMUNITY_SCHEMA_REPO'] = pathname
                    readme = os.path.join('E-R', 'README.md')
                    sha, time = repo.last_commit(readme)
                    if sha is None:
                        msg = "The repository doesn't seem to be correct."
                    else:
                        self.community.Clear()
                        self.community.AppendText(pathname)
                        self.paired_repos.set_community_mirror(pathname)
                except git.InvalidGitRepositoryError as err:
                    msg = f'GitLab error:\n{str(err)}'
            if msg is not None:
                with wx.GenericMessageDialog(self, msg, style=wx.OK) as message:
                    message.ShowModal()

    def __on_start(self, event):
        Progress.reset()
        Logger.reset()
        self.__start_and_finish_logging(start=True)
        if isinstance(Logger.WIDGET, wx.TextCtrl):
            Logger.WIDGET.Clear()
            Logger.WIDGET.AppendText(f'Started {datetime.datetime.now(tz=get_localzone()).isoformat()}\n')

        args = OsduSchemaComposer.arguments() if self.ARGUMENTS is None else self.ARGUMENTS
        args.speculative = self.speculative.GetValue()
        args.force = self.force.GetValue()
        try:
            self.__execute_selected_steps(args)
        except FatalOsduComposerException as err:
            with wx.GenericMessageDialog(self, f'Fatal Error\n{str(err)}', style=wx.OK) as message:
                message.ShowModal()
        self.__start_and_finish_logging(start=False)

    def __execute_selected_steps(self, args):
        if self.composer_to_run.GetValue():
            OsduSchemaComposer(arguments=args)
            Progress.increment_schemas(finish=True)
        if self.reference_values_to_run.GetValue():
            self.__launch_manifest_generator()
        if self.example_to_run.GetValue():
            example_args = ExampleGeneratorArguments()
            MainExampleGenerator(example_args)
            Progress.increment_examples(finish=True)
        if self.documentation_to_run.GetValue():
            er_arguments = ErAnalyzerArguments()
            ErAnalyzer(er_arguments)
            Progress.increment_documentations(finish=True)
        if self.guides_to_run.GetValue():
            all_mds = MarkdownJsonFragmentMerger.all_markdowns_to_check_for_merging()
            Progress.GUIDES_EXAMPLES_RANGE = len(all_mds)
            for md in all_mds:
                MarkdownJsonFragmentMerger.merge_json_fragments(md)
                Progress.increment_guides_examples()
            Progress.increment_guides_examples(finish=True)
        if self.upgrades_to_run.GetValue():
            self.__run_schema_upgrades()

    @staticmethod
    def __run_schema_upgrades():
        SchemaUpgradeReferenceCatalog()
        configuration = SchemaUpgradeConfiguration()
        configuration.save()
        SchemaUpgradeTester(configuration)
        Logger.report(report_spelling=False)
        Progress.increment_schema_upgrade(finish=True)

    @staticmethod
    def __create_missing_reference_value_workbooks():
        EntityDependencies.reset()
        EntityDependencies()
        generator = GenerateProposedReferenceValueWorkbooks()
        if generator.count_created == 0:
            Logger.log_error_or_warning('Warning: No missing reference-value workbooks found.')
        else:
            Logger.WIDGET.AppendText('\nCreated:\n{}\n'.format('\n'.join(generator.generated)))

    @staticmethod
    def __report_reference_value_problems():
        if lines := ReferenceDataOrphanCheck().analyse():
            Logger.WIDGET.AppendText('\nProblems:\n{}\n'.format('\n'.join(lines)))
            Logger.log_error_or_warning('Some problems, see above')
        else:
            Logger.WIDGET.AppendText('No anomalies: perfect.')

    def __start_and_finish_logging(self, start: bool, message=''):
        if not isinstance(Logger.WIDGET, wx.TextCtrl):
            return
        if start:
            Logger.WIDGET.Clear()
            Logger.WIDGET.AppendText(f'{message}Started {datetime.datetime.now(tz=get_localzone()).isoformat()}\n')

        else:
            status = 'Finished'
            if self.__runner and self.__runner.is_still_running():
                status = f'{status}, ManifestGenerator still running'
            Logger.WIDGET.AppendText(f'\n\n{status} {datetime.datetime.now(tz=get_localzone()).isoformat()}\n')

    def __branch_report(self):
        bsr = BranchStatusReport(None, Constants.REFERENCE_VALUES_REPO)
        with wx.ProgressDialog('Branch Report Progress', 'Computing Branch Status...', parent=self,
                               style=wx.PD_AUTO_HIDE | wx.PD_APP_MODAL | wx.CANCEL) as progress:
            bsr.report(progress)

    def __generator_options(self, mid):
        if self.__manifest_generator_option_widgets['CommunityCompare'] == mid:
            path = os.path.join(self.paired_repos.get_community_mirror(), Constants.REFERENCE_VALUES)
            self.__set_manifest_generator_option(f'-report_community "{path}"')
            self.__launch_manifest_generator()

    @staticmethod
    def launch_app(arguments=None):
        OsduApp.ARGUMENTS = arguments
        app = wx.App(False)
        frame = OsduApp()
        app.SetTopWindow(frame)
        frame.Show()
        frame.Update()
        frame.Refresh()
        app.MainLoop()

    def __launch_manifest_generator(self):
        if self.__runner_thread is None:
            options = self.__get_manifest_generator_options()
            Logger.log_error_or_warning(f'Executing command "python ManifestGenerator.py {options}" in the background',
                                        immediate=True)
            self.__runner_thread = threading.Thread(target=self.__run_manifest_generator)
            self.__runner_thread.setDaemon(True)
            self.__runner_thread.start()
        else:
            Logger.log_error_or_warning('Manifest Generator is already running.')

    def __run_manifest_generator(self):
        if self.__runner is not None:
            return
        options = self.__get_manifest_generator_options()
        self.__runner = ManifestGeneratorRunner(options)
        self.__override_manifest_generator_option = None  # reset
        while self.__runner.is_still_running():
            sleep(0.5)
            args = ''
            kwargs = {}
            wx.CallAfter(self.__update_manifest_generator_gauge, args, kwargs)
        errors = self.__runner.get_errors()
        response = self.__runner.get_response()
        if errors:
            Logger.log_error_or_warning(f'ManifestGenerator Errors:\n{errors}')
        Logger.log_error_or_warning(f'\n\nManifestGenerator Response:\n{response}')
        Logger.report(report_spelling=True)
        self.__runner_thread = None
        self.__runner = None

    def __update_manifest_generator_gauge(self, args, kwargs):
        n, total, last_message = Utility.read_log_file()
        if total != 0:
            Progress.set_gauge_reference_values_gauge_values(n, total)
            partial = 100 * n / total
            if self.__last_generator_message != last_message:
                print(f'{datetime.datetime.now(datetime.timezone.utc)} - {partial:.2f}% {last_message}')
                self.__last_generator_message = last_message


if __name__ == '__main__':
    OsduApp.launch_app()
