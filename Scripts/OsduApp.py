import argparse
import json

import wx
import os
import re
import git
import datetime
from tzlocal import get_localzone
from git import GitCommandError
from typing import Union
import webbrowser
import traceback

from Scripts.ProposalGenerator import ProposalGenerator, Arguments
from Scripts.ActivityTemplateProposalGenerator import ActivityTemplateProposalGenerator
from Scripts.ActivityTemplateParser import ActivityTemplateParser
from Scripts.ActivityTemplateValidator import ActivityTemplateValidator
from Scripts.ActivityTemplateDocumentationGenerator import ActivityTemplateDocumentationGenerator
from Scripts.Constants import Constants
from Scripts.LocalRepo import LocalRepo, BranchStatusReport, GitRepoClone
from Scripts.OsduSchemaComposer import OsduSchemaComposer
from Scripts.SchemaInfo import SchemaInfo
from Scripts.MainExampleGenerator import MainExampleGenerator, ExampleGeneratorArguments
from Scripts.ErAnalyzer import ErAnalyzer, ErAnalyzerArguments
from Scripts.Progress import Progress
from Scripts.Logger import Logger, FatalOsduComposerException
from Scripts.EntityDependencies import EntityDependencies
from Scripts.UserGuide import ValidateHyperLinks, Glossary, UsageGuide
from Scripts.Utility import Utility
from Scripts.MarkdownJsonFragmentMerger import MarkdownJsonFragmentMerger
from Scripts.GenerateProposedReferenceValueWorkbooks import GenerateProposedReferenceValueWorkbooks
from Scripts.PreferredSchemaVersion import PreferredSchemaVersion
from Scripts.ReferenceDataOrphanCheck import ReferenceDataOrphanCheck
from Scripts.SchemaUpgradeConfiguration import SchemaUpgradeConfiguration, SchemaUpgradeReferenceCatalog
from Scripts.SchemaUpgradeConfigurationTester import SchemaUpgradeTester
from Scripts.ManifestGenerator import ManifestGenerator
from Scripts.SchemaServiceBootstrapper import SchemaServiceBootstrapper
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates
from Scripts.DomainManagement import EntityDomainAssignments, DomainDescriptions
from Scripts.OsduSpellChecker import OsduSpellChecker
from Scripts.CommunityRepo import CommunityRepo, MilestoneSyncRepo, LocalRepoSetup
from Scripts.ReferenceValueExamples import ReferenceValueExamples
from Scripts.RelationshipCompositionChaser import AllEntitiesProperties
from Scripts.DdmsFootprint import DdmsFootprintInventory


class PairedRepos(object):
    PR_SETUP = '.PairedRepositories.json'
    PATH = None
    RV_REPO = 'ReferenceValueRepo'
    BRANCH_PAIRS = 'BranchPairs'
    COMMUNITY = 'CommunityMirror'
    SYNC_COMMUNITY = 'CommunitySyncMirror'
    LOCAL_REPO_SETUP = 'LocalClonedRepos'

    def __init__(self):
        self.PATH = os.path.join(Constants.SCHEMA_ROOT, self.PR_SETUP)
        if os.path.exists(self.PATH):
            self.setup = Utility.load_json(self.PATH)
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

    def get_community_sync_mirror(self) -> Union[str, None]:
        return self.setup.get(self.SYNC_COMMUNITY)

    def set_community_sync_mirror(self, sync_community: Union[str, None]):
        if sync_community is not None:
            self.setup[self.SYNC_COMMUNITY] = sync_community
            self.save()

    def get_local_repo_setup(self) -> LocalRepoSetup:
        result = LocalRepoSetup({})
        for key, path in self.setup.get(self.LOCAL_REPO_SETUP, {}).items():
            if key in result.clones:
                result.clones[key].set_path(path)
        return result

    def set_local_repo_setup(self, clones_setup: LocalRepoSetup):
        self.setup[self.LOCAL_REPO_SETUP] = {}
        for name, clone in clones_setup.clones.items():
            self.setup[self.LOCAL_REPO_SETUP][name] = clone.path
        self.save()

    def save(self):
        Utility.save_json(self.setup, self.PATH, True)


class HintsDialog(wx.Dialog):
    ACTIONS = {ItemsRequiringUpdates.SCHEMAS: True,
               ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS: True,
               ItemsRequiringUpdates.GENERATED_EXAMPLES: True,
               ItemsRequiringUpdates.DOCUMENTATION_MDS: True}

    def __init__(self, parent):
        title = 'Schema Generation Status'
        size = wx.Size(550, 180)
        super().__init__(parent=parent, title=title,
                         size=size,
                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER)
        self.panel = wx.Panel(self)
        self.buttonOk = wx.Button(self, wx.ID_OK)
        self.buttonCancel = wx.Button(self, wx.ID_CANCEL)
        #
        self.sizerB = wx.StdDialogButtonSizer()
        self.sizerB.AddButton(self.buttonCancel)
        self.sizerB.AddButton(self.buttonOk)
        self.sizerB.Realize()

        self.sizer = wx.BoxSizer(wx.VERTICAL)
        panel_sizer = wx.BoxSizer(wx.VERTICAL)
        label_rv = wx.StaticText(self.panel, label="Reference Values:", style=wx.ALIGN_RIGHT)
        l_size = label_rv.GetSize()
        label_sc = wx.StaticText(self.panel, label="Schemas:", style=wx.ALIGN_RIGHT, size=l_size)
        label_ex = wx.StaticText(self.panel, label="Examples:", style=wx.ALIGN_RIGHT, size=l_size)
        label_dc = wx.StaticText(self.panel, label="Documentation:", style=wx.ALIGN_RIGHT, size=l_size)
        # Schema status
        txt = ItemsRequiringUpdates.get_state(ItemsRequiringUpdates.SCHEMAS)
        self.text_sc = wx.StaticText(self.panel, label=txt,
                                     style=wx.ALIGN_LEFT | wx.SUNKEN_BORDER | wx.ST_NO_AUTORESIZE)
        HintsDialog.ACTIONS[ItemsRequiringUpdates.SCHEMAS] = txt != ItemsRequiringUpdates.OK
        # ReferenceValues status
        txt = ItemsRequiringUpdates.get_state(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS)
        self.text_rv = wx.StaticText(self.panel, label=txt,
                                     style=wx.ALIGN_LEFT | wx.SUNKEN_BORDER | wx.ST_NO_AUTORESIZE)
        HintsDialog.ACTIONS[ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS] = txt != ItemsRequiringUpdates.OK
        # Examples
        txt = ItemsRequiringUpdates.get_state(ItemsRequiringUpdates.GENERATED_EXAMPLES)
        self.text_ex = wx.StaticText(self.panel, label=txt,
                                     style=wx.ALIGN_LEFT | wx.SUNKEN_BORDER | wx.ST_NO_AUTORESIZE)
        HintsDialog.ACTIONS[ItemsRequiringUpdates.GENERATED_EXAMPLES] = txt != ItemsRequiringUpdates.OK
        # Documentation
        txt = ItemsRequiringUpdates.get_state(ItemsRequiringUpdates.DOCUMENTATION_MDS)
        self.text_dc = wx.StaticText(self.panel, label=txt,
                                     style=wx.ALIGN_LEFT | wx.SUNKEN_BORDER | wx.ST_NO_AUTORESIZE)
        HintsDialog.ACTIONS[ItemsRequiringUpdates.DOCUMENTATION_MDS] = txt != ItemsRequiringUpdates.OK

        fgs = wx.FlexGridSizer(4, 2, 5, 7)
        fgs.AddMany([(label_sc, 1, wx.RIGHT), (self.text_sc, 1, wx.EXPAND),
                     (label_rv, 1, wx.RIGHT), (self.text_rv, 1, wx.EXPAND),
                     (label_ex, 1, wx.RIGHT), (self.text_ex, 1, wx.EXPAND),
                     (label_dc, 1, wx.RIGHT), (self.text_dc, 1, wx.EXPAND)])
        # fgs.AddGrowableRow(2, 1)
        fgs.AddGrowableCol(1, 1)
        panel_sizer.Add(fgs, border=5, flag=wx.ALL | wx.EXPAND)
        # complete
        self.sizer.Add(self.panel, border=5, flag=wx.EXPAND | wx.ALIGN_LEFT | wx.ALL)
        self.panel.SetSizer(panel_sizer)
        self.sizer.Add(self.sizerB, border=5, flag=wx.ALIGN_RIGHT | wx.ALL)
        self.SetSizer(self.sizer)

    @staticmethod
    def launch(parent) -> bool:
        with HintsDialog(parent) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                return True
        return False

    @staticmethod
    def update_actions():
        for key in HintsDialog.ACTIONS.keys():
            HintsDialog.ACTIONS[key] = ItemsRequiringUpdates.get_action_state(key)


class LocalRepoSelector(wx.Dialog):
    """A selector for local git repos (git clones) for all repos required for milestone publishing."""

    def __init__(self, parent: wx.Panel, local_clone_setup: LocalRepoSetup):
        self.__clones = local_clone_setup.clones
        title = 'Local git Repos required to create a Milestone'
        size = wx.Size(900, 600)
        super().__init__(parent=parent, title=title,
                         size=size,
                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER)
        self.SetMinSize(size)
        self.panel = wx.Panel(self)
        self.buttonOk = wx.Button(self, wx.ID_OK)
        s = self.buttonOk.GetSize()
        s.SetWidth(250)
        self.buttonCancel = wx.Button(self, wx.ID_CANCEL)
        self.sizerB = wx.StdDialogButtonSizer()
        self.sizerB.AddButton(self.buttonOk)
        self.sizerB.AddButton(self.buttonCancel)
        self.sizerB.Realize()
        self.sizer = wx.BoxSizer(wx.VERTICAL)
        panel_sizer = wx.BoxSizer(wx.VERTICAL)
        self.buttons = []
        self.texts = []
        fixed = [LocalRepoSetup.DD_SCHEMA, LocalRepoSetup.DD_MIRROR_MASTER]
        tb_size = wx.Size(300, 80)
        ib_size = wx.Size(300, 40)
        for name, clone in self.__clones.items():
            bs = wx.BoxSizer(wx.HORIZONTAL)
            if name in fixed:
                button = wx.StaticText(self.panel, label=clone.name, style=wx.ALIGN_CENTER, size=s)
            else:
                button = wx.Button(self.panel, label=name, size=s)
                button.Bind(wx.EVT_BUTTON, self.__on_select)
            self.buttons.append(button)
            bs.Add(button, 1, wx.EXPAND | wx.ALL, 5)
            text_ctrl = wx.TextCtrl(self.panel, id=-1, value=clone.label, pos=wx.DefaultPosition, size=tb_size,
                                    style=wx.SUNKEN_BORDER | wx.TE_READONLY | wx.HSCROLL | wx.TE_MULTILINE)
            self.texts.append(text_ctrl)
            bs.Add(text_ctrl, 2, wx.EXPAND | wx.ALL, 5)
            panel_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)
        for name in [LocalRepoSetup.SYS_SCHEMA, LocalRepoSetup.DD_MIRROR_BRANCH]:
            issue_name, issue_description, _ = LocalRepoSetup.issue_and_branch_name(name)
            text = f'Issue Title: {issue_name}\nIssue Description: {issue_description}'
            bs = wx.BoxSizer(wx.HORIZONTAL)
            label = name if name == LocalRepoSetup.SYS_SCHEMA else name.replace(' Milestone Branch', '')
            button = wx.Button(self.panel, label=f'Create Issue {label}', size=s)
            button.Bind(wx.EVT_BUTTON, self.__on_issue_select)
            bs.Add(button, 1, wx.EXPAND | wx.ALL, 5)
            text_ctrl = wx.TextCtrl(self.panel, id=-1, value=text, pos=wx.DefaultPosition, size=ib_size,
                                    style=wx.SUNKEN_BORDER | wx.TE_READONLY | wx.TE_MULTILINE)
            self.texts.append(text_ctrl)
            bs.Add(text_ctrl, 2, wx.EXPAND | wx.ALL, 5)
            panel_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        self.sizer.Add(self.panel, border=5, flag=wx.EXPAND | wx.ALIGN_LEFT | wx.ALL)
        self.panel.SetSizer(panel_sizer)
        self.sizer.Add(self.sizerB, border=5, flag=wx.ALIGN_RIGHT | wx.ALL)
        self.SetSizer(self.sizer)

    def __on_select(self, event):
        for i, btn in enumerate(self.buttons):
            if event.EventObject == btn:
                self.__repo_path_selector(event.EventObject.LabelText)

    def __on_issue_select(self, event):
        name = event.EventObject.LabelText
        if name.endswith(LocalRepoSetup.SYS_SCHEMA):
            url = 'https://community.opengroup.org/osdu/platform/system/schema-service/-/issues/new'
        else:
            url = 'https://community.opengroup.org/osdu/data/data-definitions/-/issues/new'
        webbrowser.open(url, new=0, autoraise=True)

    def __repo_path_selector(self, clone_name: str):
        with wx.DirDialog(self, f'Select Path for {clone_name}') as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return
            msg = ''
            # Proceed loading the repo chosen by the user
            pathname = fileDialog.GetPath()
            if os.path.exists(pathname):
                try:
                    msg = self.__initialize_clone_repo(clone_name, pathname)
                except git.InvalidGitRepositoryError as err:
                    msg = f'GitLab error:\n{str(err)}'
            if msg:
                with wx.GenericMessageDialog(self, msg, style=wx.OK) as message:
                    message.ShowModal()
                Logger.log_error_or_warning(msg, immediate=True)

    def __initialize_clone_repo(self, clone_name: str, pathname: str) -> str:
        repo = LocalRepo(path=pathname)
        repo_ok = self.validate_named_repo(clone_name, repo)
        if not repo_ok:
            msg = "The repository doesn't seem to be correct. Try again, please."
        else:
            msg = self.__validate(clone_name, pathname)
            if msg == '':
                self.__clones[clone_name].set_path(pathname)
                self.__refresh()
        return msg

    @staticmethod
    def validate_named_repo(clone_name: str, repo: LocalRepo) -> bool:
        if clone_name == LocalRepoSetup.SYS_SCHEMA:
            test_file = os.path.join('deployments', 'shared-schemas', 'osdu', 'load_sequence.1.0.0.json')
        else:
            test_file = os.path.join(Constants.ER_FOLDER[0], Constants.README_MD)
        sha, _ = repo.last_commit(str(test_file))
        return sha is not None

    def __validate(self, clone_name: str, pathname: str) -> str:
        msg = ''
        if clone_name == LocalRepoSetup.DD_MIRROR_BRANCH:
            if pathname == self.__clones[LocalRepoSetup.DD_MIRROR_MASTER].path:
                msg = (f'Error: {LocalRepoSetup.DD_MIRROR_MASTER} and {LocalRepoSetup.DD_MIRROR_BRANCH} '
                       f'must refer to separate clones.\nSelect a different local git repository or run\n'
                       f'"git clone {self.__clones[LocalRepoSetup.DD_MIRROR_MASTER].remote_git} local_path".')
        return msg

    def __refresh(self):
        for i, name in enumerate(self.__clones.keys()):
            self.texts[i].SetValue(self.__clones[name].label)

    @property
    def get_local_repo_setup(self) -> LocalRepoSetup:
        return LocalRepoSetup(self.__clones)

    @property
    def is_complete(self) -> bool:
        ok = True
        for clone in self.__clones.values():
            ok = ok and clone.defined and LocalRepoSelector.validate_named_repo(clone.name, LocalRepo(clone.path))
        return ok


class NewMilestone(wx.Dialog):
    def __init__(self, parent: wx.Panel, repo: CommunityRepo):
        self.repo = repo
        ti = repo.last_milestone_tag()
        last_milestone = f'Name: {ti.milestone} Tag: {ti.tag_name}'
        self.milestone_name, self.milestone_tag = self.repo.next_milestone_default(None)
        title = 'New Milestone type required'
        size = wx.Size(350, 230)
        super().__init__(parent=parent, title=title,
                         size=size,
                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER)
        self.SetMinSize(size)
        self.panel = wx.Panel(self)
        self.buttonOk = wx.Button(self, wx.ID_OK)
        self.buttonCancel = wx.Button(self, wx.ID_CANCEL)
        self.sizerB = wx.StdDialogButtonSizer()
        self.sizerB.AddButton(self.buttonOk)
        self.sizerB.AddButton(self.buttonCancel)
        self.sizerB.Realize()
        self.sizer = wx.BoxSizer(wx.VERTICAL)
        panel_sizer = wx.BoxSizer(wx.VERTICAL)
        # Milestone-type Combo
        bs0 = wx.BoxSizer(wx.HORIZONTAL)
        label_name = wx.StaticText(self.panel, label="Milestone Name:", style=wx.ALIGN_RIGHT)
        l_size = label_name.GetSize()
        style = 0 if OsduApp.on_windows() else wx.CB_READONLY
        combo = wx.Choice(self.panel, choices=Constants.MILESTONE_TYPES, style=style, name='MilestoneType')
        self.milestone_type = Constants.MILESTONE_TYPES[0]
        combo.SetSelection(0)
        bs0.Add(combo, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs0, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)
        combo.Bind(wx.EVT_CHOICE, self.__on_milestone_type_select)
        # Milestone Last
        bs1 = wx.BoxSizer(wx.HORIZONTAL)
        label_last = wx.StaticText(self.panel, label="Last Milestone:", style=wx.ALIGN_RIGHT, size=l_size)
        bs1.Add(label_last, 1, wx.EXPAND | wx.ALL, 5)
        self.last_txt_ctrl = wx.TextCtrl(self.panel, id=-1, value=last_milestone, pos=wx.DefaultPosition,
                                         style=wx.SUNKEN_BORDER | wx.TE_READONLY)
        bs1.Add(self.last_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs1, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        # Milestone Name
        bs2 = wx.BoxSizer(wx.HORIZONTAL)
        bs2.Add(label_name, 1, wx.EXPAND | wx.ALL, 5)
        self.nam_txt_ctrl = wx.TextCtrl(self.panel, id=-1, value=self.milestone_name, pos=wx.DefaultPosition,
                                        style=wx.SUNKEN_BORDER | wx.TE_READONLY)
        bs2.Add(self.nam_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs2, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        label_tag = wx.StaticText(self.panel, label="Milestone Tag:", style=wx.ALIGN_RIGHT, size=l_size)
        bs3 = wx.BoxSizer(wx.HORIZONTAL)
        bs3.Add(label_tag, 1, wx.EXPAND | wx.ALL, 5)
        self.tag_txt_ctrl = wx.TextCtrl(self.panel, id=-1, value=self.milestone_tag, pos=wx.DefaultPosition,
                                        style=wx.SUNKEN_BORDER | wx.TE_READONLY)
        bs3.Add(self.tag_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs3, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        self.sizer.Add(self.panel, border=5, flag=wx.EXPAND | wx.ALIGN_LEFT | wx.ALL)
        self.panel.SetSizer(panel_sizer)
        self.sizer.Add(self.sizerB, border=5, flag=wx.ALIGN_RIGHT | wx.ALL)
        self.SetSizer(self.sizer)

    def __on_milestone_type_select(self, event):
        self.milestone_type = Constants.MILESTONE_TYPES[event.EventObject.CurrentSelection]
        self.milestone_name, self.milestone_tag = self.repo.next_milestone_default(self.milestone_type)
        print(f'Got {self.milestone_type}:  Updating {self.milestone_name} {self.milestone_tag}')
        self.nam_txt_ctrl.ChangeValue(self.milestone_name)
        self.tag_txt_ctrl.ChangeValue(self.milestone_tag)

    @staticmethod
    def launch(parent: wx.Panel, repo: CommunityRepo) -> bool:
        popup = not Utility.milestone_status()
        ti = repo.last_milestone_tag()
        popup = popup or ti.tag_name != Utility.last_saved_milestone_tag()
        if popup:
            with NewMilestone(parent, repo) as dlg:
                if dlg.ShowModal() == wx.ID_OK:
                    if dlg.milestone_name and dlg.milestone_tag:
                        Utility.save_milestone_status(dlg.milestone_type,
                                                      dlg.milestone_name, dlg.milestone_tag,
                                                      ti.milestone, ti.tag_name, ti.date)
                        return True
            return False
        return True


class ProposalSelector(wx.Dialog):
    PATTERN = "^[\\w\\-\\.]+.[0-9]+.[0-9]+.[0-9]+$"
    VERSION_PATTERN = "^[0-9]+.[0-9]+.[0-9]+$"
    NEW_TYPE = 'NewType'
    UPD_TYPE = 'UpdateType'
    RENAME_TYPE = 'RenameType'
    DELETE_TYPE = 'DeleteType'
    __SIZES = {NEW_TYPE: wx.Size(450, 150), DELETE_TYPE: wx.Size(450, 150),
               UPD_TYPE: wx.Size(450, 180), RENAME_TYPE: wx.Size(450, 210)}
    __TITLE = {NEW_TYPE: 'New Proposal Workbook Generation',
               DELETE_TYPE: 'Delete a work-in-progress Proposal/Schema',
               UPD_TYPE: 'Upgrade Proposal Workbook Generation',
               RENAME_TYPE: 'Rename a work-in-progress Proposal/Schema'}

    def __init__(self, parent, dialog_type: str):
        EntityDependencies.reset()  # we could see external changes like rollbacks
        self.dialog_type = dialog_type
        size = ProposalSelector.__SIZES.get(dialog_type, wx.Size(450, 150))
        title = ProposalSelector.__TITLE.get(dialog_type, 'Error: wrong dialog_type')
        super().__init__(parent=parent, title=title,
                         size=size,
                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER)
        self.entity_name_version = 'EntityName.1.0.0'
        self.rename_to = 'RenameToEntityName.1.0.0'
        self.version = '.'.join(self.entity_name_version.split('.')[-3:])
        self.SetMinSize(size)
        self.panel = wx.Panel(self)
        self.buttonOk = wx.Button(self, wx.ID_OK)
        self.buttonCancel = wx.Button(self, wx.ID_CANCEL)
        #
        self.sizerB = wx.StdDialogButtonSizer()
        self.sizerB.AddButton(self.buttonCancel)
        self.sizerB.AddButton(self.buttonOk)
        self.sizerB.Realize()

        self.sizer = wx.BoxSizer(wx.VERTICAL)
        panel_sizer = wx.BoxSizer(wx.VERTICAL)
        # Group-type Combo
        bs0 = wx.BoxSizer(wx.HORIZONTAL)
        label_et = wx.StaticText(self.panel, label="Entity Name and Version:", style=wx.ALIGN_RIGHT)
        self.std_color = label_et.GetForegroundColour()
        l_size = label_et.GetSize()
        label_gt = wx.StaticText(self.panel, label="Group Type:", style=wx.ALIGN_RIGHT, size=l_size)
        bs0.Add(label_gt, 1, wx.EXPAND | wx.ALL, 5)
        style = 0 if OsduApp.on_windows() else wx.CB_READONLY
        groups = [Constants.ABSTRACT, Constants.DATASET_DATA_GROUP_TYPE, Constants.MASTER_DATA_GROUP_TYPE,
                  Constants.REFERENCE_DATA_GROUP_TYPE, Constants.WPC_GROUP_TYPE, Constants.WP_GROUP_TYPE,
                  Constants.CONTENT, Constants.INDEX]
        combo = wx.ComboBox(self.panel, choices=groups, style=style, name='GroupType')
        self.group_type = Constants.REFERENCE_DATA_GROUP_TYPE
        combo.ChangeValue(self.group_type)
        bs0.Add(combo, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs0, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)
        combo.Bind(wx.EVT_COMBOBOX, self.__on_group_type_select)
        # EntityName.Version
        bs1 = wx.BoxSizer(wx.HORIZONTAL)
        bs1.Add(label_et, 1, wx.EXPAND | wx.ALL, 5)
        self.env_txt_ctrl = wx.TextCtrl(self.panel, id=-1, value=self.entity_name_version, pos=wx.DefaultPosition,
                                        style=wx.TE_DONTWRAP | wx.SUNKEN_BORDER | wx.TE_RICH)
        self.env_txt_ctrl.Bind(wx.EVT_TEXT, self.__on_text_edit)
        bs1.Add(self.env_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs1, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)
        # update version
        if dialog_type == self.UPD_TYPE:
            label = wx.StaticText(self.panel, label="New Semantic Version:", style=wx.ALIGN_RIGHT, size=l_size)
            bs2 = wx.BoxSizer(wx.HORIZONTAL)
            bs2.Add(label, 1, wx.EXPAND | wx.ALL, 5)
            self.ver_txt_ctrl = wx.TextCtrl(self.panel, id=-1, value=self.version, pos=wx.DefaultPosition,
                                            style=wx.TE_DONTWRAP | wx.SUNKEN_BORDER | wx.TE_RICH)
            self.ver_txt_ctrl.Bind(wx.EVT_TEXT, self.__on_version_edit)
            bs2.Add(self.ver_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
            panel_sizer.Add(bs2, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)
        elif dialog_type == self.RENAME_TYPE:
            label = wx.StaticText(self.panel, label="Rename to Version:", style=wx.ALIGN_RIGHT, size=l_size)
            bs2 = wx.BoxSizer(wx.HORIZONTAL)
            bs2.Add(label, 1, wx.EXPAND | wx.ALL, 5)
            self.mv_txt_ctrl = wx.TextCtrl(self.panel, id=-1, value=self.rename_to, pos=wx.DefaultPosition,
                                           style=wx.TE_DONTWRAP | wx.SUNKEN_BORDER | wx.TE_RICH)
            self.mv_txt_ctrl.Bind(wx.EVT_TEXT, self.__on_text_edit)
            bs2.Add(self.mv_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
            panel_sizer.Add(bs2, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        self.sizer.Add(self.panel, border=5, flag=wx.EXPAND | wx.ALIGN_LEFT | wx.ALL)
        self.panel.SetSizer(panel_sizer)
        self.sizer.Add(self.sizerB, border=5, flag=wx.ALIGN_RIGHT | wx.ALL)  # wx.EXPAND |
        self.SetSizer(self.sizer)
        self.__validate()

    def __on_group_type_select(self, event):
        self.group_type = event.EventObject.GetValue()
        self.entity_name_version = self.env_txt_ctrl.GetLineText(0)
        self.__validate()

    def __on_text_edit(self, event):
        txt = event.EventObject.GetValue()
        if event.EventObject == self.env_txt_ctrl:
            self.entity_name_version = txt
        else:
            self.rename_to = txt
        self.__validate()

    def __validate(self):
        m = re.match(self.PATTERN, self.entity_name_version)
        color = wx.RED if m is None else self.std_color
        if color == self.std_color:
            if self.dialog_type in [self.NEW_TYPE, self.DELETE_TYPE]:
                color = wx.RED if self.__check_existence(self.entity_name_version) else self.std_color
            else:
                color = self.std_color if self.__check_existence(self.entity_name_version) else wx.RED
        ok = color == self.std_color
        self.env_txt_ctrl.SetForegroundColour(color)
        ok = self.__mode_specific_validate(ok)
        if ok:
            self.buttonOk.Enable()
        else:
            self.buttonOk.Disable()

    def __mode_specific_validate(self, ok):
        if self.dialog_type == self.UPD_TYPE:
            m = re.match(self.VERSION_PATTERN, self.version)
            color = wx.RED if m is None else self.std_color
            if color == self.std_color:
                color = self.std_color if self.__validate_version() else wx.RED
            self.ver_txt_ctrl.SetForegroundColour(color)
            ok = ok and color == self.std_color
        elif self.dialog_type in [self.DELETE_TYPE, self.RENAME_TYPE]:
            what = 'deleted' if self.dialog_type == self.DELETE_TYPE else 'renamed'
            # check whether the type is work-in-progress
            path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, self.group_type,
                                    self.entity_name_version + Constants.JSON_EXTENSION))
            if kind := Constants.path_to_kind(path):
                published = SchemaInfo.is_in_remote(kind)
                if published:
                    Logger.log_error_or_warning(f'The type {self.entity_name_version} is already published '
                                                f'and cannot be {what}.', immediate=True)
                    color = wx.RED
                else:
                    color = self.std_color if ok else wx.RED
                self.env_txt_ctrl.SetForegroundColour(color)
                ok = ok and not published  # must not be published
            if self.dialog_type == self.RENAME_TYPE:
                exists = self.__check_existence(self.rename_to)
                if exists:
                    Logger.log_error_or_warning(f'The entity {self.rename_to} already exists and used.',
                                                immediate=True)
                    color = wx.RED
                else:
                    m = re.match(self.PATTERN, self.rename_to)
                    color = wx.RED if m is None else self.std_color
                self.mv_txt_ctrl.SetForegroundColour(color)
                ok = ok and not exists and color != wx.RED  # must not exist at all locally
        return ok

    def __validate_version(self) -> bool:
        old_v = self.entity_name_version.split('.')[-3:]
        new_v = self.version.split('.')
        if len(old_v) != 3 or len(new_v) != 3:
            return False
        for i, v in enumerate(old_v):
            if not v.isdigit() or not new_v[i].isdigit():
                return False
        return (
                int(old_v[0]) < int(new_v[0])
                or (int(old_v[0]) == int(new_v[0]) and int(old_v[1]) < int(new_v[1]))
                or (
                        int(old_v[0]) == int(new_v[0])
                        and int(old_v[1]) == int(new_v[1])
                        and int(old_v[2]) < int(new_v[2])
                )
        )

    def __on_version_edit(self, event):
        txt = event.EventObject.GetValue()
        self.version = txt
        self.__validate()

    def __check_existence(self, entity_name_version) -> bool:
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        key = f'{self.group_type}{Constants.SEPARATOR_UNESCAPED}{entity_name_version}'
        if self.dialog_type == self.DELETE_TYPE:
            return key not in EntityDependencies.ENTITY_DEPENDENCIES.keys()
        return key in EntityDependencies.ENTITY_DEPENDENCIES.keys()


class ActivityTemplateDialog(wx.Dialog):
    """Dialog for creating new ActivityTemplate proposals"""

    PATTERN = "^[A-Za-z][A-Za-z0-9_-]*$"
    VERSION_PATTERN = "^[0-9]+\.[0-9]+\.[0-9]+$"

    # Define domain hierarchy
    DOMAIN_HIERARCHY = {
        'Generic': ['LegalAgreement', 'DataQuality', 'Entitlements', 'Environment',
                    'Location', 'Organisation', 'ProcessSafety',
                    'ProjectActivityStudyLifecycle', 'Catalogs'],
        'Subsurface': ['GeologyPetrophysics', 'Geophysics', 'Reservoir'],
        'Well': ['Well', 'Wellbore', 'Completion', 'WellPlan', 'WellActivity',
                 'Materials', 'WellEquipment'],
        'SurfaceFacilities': ['Facility', 'ProcessEquipment',
                              'FacilityEquipmentOperationsMaintenance'],
        'Production': ['ProductionAccounting', 'ProductionOptimization', 'ProductionForecast'],
        'Mining': ['Mining']  # Special case - L1 and L2 are same
    }

    def __init__(self, parent):
        title = 'Create ActivityTemplate Proposal'
        size = wx.Size(500, 250)
        super().__init__(parent=parent, title=title, size=size,
                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER)

        self.template_name = 'TestWorkflow'
        self.domain_l1 = 'Subsurface'
        self.domain_l2 = 'Geophysics'
        self.version = '1.0.0'

        self.SetMinSize(size)
        self.panel = wx.Panel(self)
        self.buttonOk = wx.Button(self, wx.ID_OK)
        self.buttonCancel = wx.Button(self, wx.ID_CANCEL)

        self.sizerB = wx.StdDialogButtonSizer()
        self.sizerB.AddButton(self.buttonCancel)
        self.sizerB.AddButton(self.buttonOk)
        self.sizerB.Realize()

        self.sizer = wx.BoxSizer(wx.VERTICAL)
        panel_sizer = wx.BoxSizer(wx.VERTICAL)

        # Template Name
        bs0 = wx.BoxSizer(wx.HORIZONTAL)
        label_name = wx.StaticText(self.panel, label="Template Name:", style=wx.ALIGN_RIGHT)
        self.std_color = label_name.GetForegroundColour()
        l_size = label_name.GetSize()
        bs0.Add(label_name, 1, wx.EXPAND | wx.ALL, 5)

        self.name_txt_ctrl = wx.TextCtrl(self.panel, value=self.template_name, size=(300, -1))
        self.name_txt_ctrl.Bind(wx.EVT_TEXT, self.__on_name_change)
        bs0.Add(self.name_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs0, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        # Version
        bs1 = wx.BoxSizer(wx.HORIZONTAL)
        label_ver = wx.StaticText(self.panel, label="Version:", style=wx.ALIGN_RIGHT, size=l_size)
        bs1.Add(label_ver, 1, wx.EXPAND | wx.ALL, 5)

        self.version_txt_ctrl = wx.TextCtrl(self.panel, value=self.version, size=(300, -1))
        self.version_txt_ctrl.Bind(wx.EVT_TEXT, self.__on_version_change)
        bs1.Add(self.version_txt_ctrl, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs1, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        # Domain Level 1
        bs2 = wx.BoxSizer(wx.HORIZONTAL)
        label_l1 = wx.StaticText(self.panel, label="Domain Level 1:", style=wx.ALIGN_RIGHT, size=l_size)
        bs2.Add(label_l1, 1, wx.EXPAND | wx.ALL, 5)

        # L1 domains from hierarchy
        domains_l1 = list(self.DOMAIN_HIERARCHY.keys())
        style = 0 if OsduApp.on_windows() else wx.CB_READONLY
        self.l1_combo = wx.ComboBox(self.panel, choices=domains_l1, style=style, size=(300, -1))
        self.l1_combo.ChangeValue(self.domain_l1)
        self.l1_combo.Bind(wx.EVT_COMBOBOX, self.__on_l1_select)  # Note: EVT_COMBOBOX for dropdown selection
        self.l1_combo.Bind(wx.EVT_TEXT, self.__on_l1_change)
        bs2.Add(self.l1_combo, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs2, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        # Domain Level 2
        bs3 = wx.BoxSizer(wx.HORIZONTAL)
        label_l2 = wx.StaticText(self.panel, label="Domain Level 2:", style=wx.ALIGN_RIGHT, size=l_size)
        bs3.Add(label_l2, 1, wx.EXPAND | wx.ALL, 5)

        # L2 domains - will be populated based on L1 selection
        self.l2_combo = wx.ComboBox(self.panel, choices=[], style=style, size=(300, -1))
        self.l2_combo.Bind(wx.EVT_TEXT, self.__on_l2_change)
        bs3.Add(self.l2_combo, 2, wx.EXPAND | wx.ALL, 5)
        panel_sizer.Add(bs3, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)

        # Validation message
        self.validation_label = wx.StaticText(self.panel, label="", style=wx.ALIGN_LEFT)
        panel_sizer.Add(self.validation_label, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=10)

        self.sizer.Add(self.panel, border=5, flag=wx.EXPAND | wx.ALIGN_LEFT | wx.ALL)
        self.panel.SetSizer(panel_sizer)
        self.sizer.Add(self.sizerB, border=5, flag=wx.ALIGN_RIGHT | wx.ALL)
        self.SetSizer(self.sizer)

        # Initialize L2 based on default L1
        self.__update_l2_choices(self.domain_l1)

        self.__validate()

    def __update_l2_choices(self, l1_domain):
        """Update L2 dropdown choices based on L1 selection"""
        if l1_domain in self.DOMAIN_HIERARCHY:
            l2_choices = self.DOMAIN_HIERARCHY[l1_domain]
            self.l2_combo.Clear()
            for choice in l2_choices:
                self.l2_combo.Append(choice)

            # Set default L2 to first option
            if l2_choices:
                self.l2_combo.ChangeValue(l2_choices[0])
                self.domain_l2 = l2_choices[0]
        else:
            # Fallback - empty choices
            self.l2_combo.Clear()
            self.domain_l2 = ''

    def __on_name_change(self, event):
        self.template_name = self.name_txt_ctrl.GetValue()
        self.__validate()

    def __on_version_change(self, event):
        self.version = self.version_txt_ctrl.GetValue()
        self.__validate()

    def __on_l1_select(self, event):
        """Handle L1 dropdown selection - update L2 choices"""
        self.domain_l1 = self.l1_combo.GetValue()
        self.__update_l2_choices(self.domain_l1)
        self.__validate()

    def __on_l1_change(self, event):
        """Handle L1 text change"""
        self.domain_l1 = self.l1_combo.GetValue()
        self.__validate()

    def __on_l2_change(self, event):
        self.domain_l2 = self.l2_combo.GetValue()
        self.__validate()

    def __validate(self):
        """Validate inputs and enable/disable OK button"""
        import re

        errors = []

        if not self.template_name:
            errors.append("Template name is required")
        elif not re.match(self.PATTERN, self.template_name):
            errors.append("Template name must start with a letter")

        if not self.version:
            errors.append("Version is required")
        elif not re.match(self.VERSION_PATTERN, self.version):
            errors.append("Version must be in format X.Y.Z (e.g., 1.0.0)")

        if not self.domain_l1:
            errors.append("Domain Level 1 is required")
        elif self.domain_l1 not in self.DOMAIN_HIERARCHY:
            errors.append("Domain L1 must be a valid domain")

        if not self.domain_l2:
            errors.append("Domain Level 2 is required")
        elif self.domain_l1 in self.DOMAIN_HIERARCHY:
            valid_l2s = self.DOMAIN_HIERARCHY[self.domain_l1]
            if self.domain_l2 not in valid_l2s:
                errors.append("Domain L2 must be valid for selected L1")

        if errors:
            self.validation_label.SetLabel("⚠️ " + "; ".join(errors))
            self.validation_label.SetForegroundColour(wx.RED)
            self.buttonOk.Enable(False)
        else:
            self.validation_label.SetLabel("✅ Ready to create proposal")
            self.validation_label.SetForegroundColour(wx.Colour(0, 128, 0))
            self.buttonOk.Enable(True)

        self.panel.Layout()


class OsduApp(wx.Frame):
    ARGUMENTS = None
    __ENABLE_BRANCH_REPORT = False

    def __init__(self):
        self.__start_date = datetime.datetime.now(datetime.timezone.utc)
        self.action_to_checkbox = {}
        self.widget_to_function = {}
        self.schema_repo_branch = None
        self.__previous_branch = ''
        self.schema_branch_combo = None
        self.community = None
        self.milestone_sync_repo = None
        min_size = wx.Size(970, 650)
        self.paired_repos = PairedRepos()
        community_repo = self.paired_repos.get_community_mirror()
        if community_repo is not None:
            os.environ['COMMUNITY_SCHEMA_REPO'] = community_repo
        if self.on_windows():
            wx.Frame.__init__(self, None, title="OSDU Schema Generation")
        else:
            wx.Frame.__init__(self, None, title="OSDU Schema Generation", size=min_size)
        self.SetMinSize(min_size)
        self._schema_repo_sid = None
        self.panel = wx.Panel(self)
        self.v_sizer = wx.BoxSizer(wx.VERTICAL)
        self.panel.SetSizer(self.v_sizer)
        self.schema_repo = LocalRepo()
        ItemsRequiringUpdates.change_branch(self.schema_repo.branch_name)
        HintsDialog.update_actions()
        self.__set_up_menubar()
        self.__schema_repo()
        self.__community_repo()
        self.force = None
        self.speculative = None
        self.validate_worked_examples = None
        self.auto_generated_examples = None
        self.re_parse_ref_value_workbooks = None
        self.integrity_tests = None
        self.skip_er = None
        self.skip_md = None
        self.__options()
        size = self.__compose_btn()
        self.__reference_value_gauge(size)
        self.__example_gauge(size)
        self.__documentation_gauge(size)
        self.__guide_examples_gauge(size)
        self.__upgrade_resources_gauge(size)
        self.__log_window()
        repo = CommunityRepo()
        if repo.ok:
            ok = NewMilestone.launch(self.panel, repo)
            if not ok:
                exit('The next milestone type must be set. Exit')
            SchemaInfo.load_remote_schema_status(repo.path)

    @staticmethod
    def on_windows() -> bool:
        return os.name == 'nt'

    def __info_error_message_popup(self, msg: str, yes_no=False) -> bool:
        if msg.strip().endswith('?'):
            icon = wx.ICON_QUESTION
        else:
            icon = wx.ICON_ERROR if msg.startswith('Error') or msg.startswith('Fatal Error') else wx.ICON_INFORMATION
        ctrl = wx.CANCEL | wx.YES | wx.NO if yes_no else wx.OK
        with wx.GenericMessageDialog(self, msg, style=icon | ctrl) as message:
            selected = message.ShowModal()
            result = selected == wx.ID_OK | wx.ID_YES
        Logger.log_error_or_warning(msg)
        return result

    def __compose_btn(self) -> wx.Size:
        bs = wx.BoxSizer(wx.HORIZONTAL)
        btn = wx.Button(self.panel, label='Run Schema Generation')
        btn.Bind(wx.EVT_BUTTON, self.__on_start)
        bs.Add(btn, 1, wx.EXPAND | wx.ALL, 10)
        self.composer_to_run = self.__create_check_box(bs, HintsDialog.ACTIONS[ItemsRequiringUpdates.SCHEMAS])
        self.action_to_checkbox[ItemsRequiringUpdates.SCHEMAS] = self.composer_to_run
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_schemas(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)
        return btn.GetSize()

    def __reference_value_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Reference Values:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.reference_values_to_run = \
            self.__create_check_box(bs, HintsDialog.ACTIONS[ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS])
        self.action_to_checkbox[ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS] = self.reference_values_to_run
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_reference_values(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __example_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Examples:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.example_to_run = self.__create_check_box(bs, HintsDialog.ACTIONS[ItemsRequiringUpdates.GENERATED_EXAMPLES])
        self.action_to_checkbox[ItemsRequiringUpdates.GENERATED_EXAMPLES] = self.example_to_run
        gauge = wx.Gauge(self.panel)
        Progress.set_gauge_examples(gauge)
        bs.Add(gauge, 3, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __documentation_gauge(self, size: wx.Size):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self.panel, label="Documentation:", style=wx.ALIGN_RIGHT, size=size)
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        self.documentation_to_run = \
            self.__create_check_box(bs, HintsDialog.ACTIONS[ItemsRequiringUpdates.DOCUMENTATION_MDS])
        self.action_to_checkbox[ItemsRequiringUpdates.DOCUMENTATION_MDS] = self.documentation_to_run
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
        self.stage_info = wx.StaticText(self.panel, label='',
                                        style=wx.ALIGN_LEFT | wx.SUNKEN_BORDER | wx.ST_NO_AUTORESIZE)
        Logger.stage_info_widget_set(self.stage_info)
        vbs.Add(self.stage_info, 1, wx.EXPAND | wx.ALL, 5)
        label = wx.StaticText(self.panel, label="Error and Warning Messages:", style=wx.ALIGN_LEFT)
        vbs.Add(label, 2, wx.EXPAND | wx.ALL, 5)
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
        self.__setup_proposal_options(menu_bar)
        self.__manifest_generator_option_widgets = self.__setup_manifest_generator_options(menu_bar)
        self.__set_up_help(menu_bar)
        self.SetMenuBar(menu_bar)

    def __set_up_help(self, menu_bar: wx.MenuBar):
        help_menu = wx.Menu()
        help_menu_item = help_menu.Append(wx.ID_ANY, 'Help', 'Open the help documentation in the browser')
        self.Bind(wx.EVT_MENU, self.__on_help, help_menu_item)
        menu_bar.Append(help_menu, "&Help")

    def __setup_function_menu(self, menu_bar: wx.MenuBar):
        functions_menu = wx.Menu()
        label = 'Report Orphan Types'
        c_hlp = 'Report types, which are not explicitly referred to by any other type.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__on_report_orphans,
                                               f'Function "{label}"\n{c_hlp}')
        label = 'Analyse and report reference values schemas/workbooks/manifests'
        c_hlp = 'Report types, which do not have schema and/or  reference-value workbook and/or manifest. ' \
                'Also report duplicate workbook and manifest files (Authoring/Published or FIXED/OPEN/LOCAL/Missing).'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__report_reference_value_problems,
                                               f'Function "{label}"\n{c_hlp}')
        label = 'Validate Internal Links'
        c_hlp = 'Look for broken hyperlinks in the repository.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, ValidateHyperLinks().validate_internal_links,
                                               f'Function "{label}"\n{c_hlp}')
        label = 'Validate External Links (takes a long time)'
        c_hlp = 'Look for broken external hyperlinks in the repository.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, ValidateHyperLinks().validate_external_urls,
                                               f'Function "{label}"\n{c_hlp}')
        label = 'Domain Update: augment Entity - Domain Association CSV and update Domain pages'
        c_hlp = ('Add new entities to the entity to domain association CSV '
                 '(_doc/_Domain/Domains-and-datatypes-Registry.csv.csv). '
                 'Please follow the instructions in _doc/_Domain/README.md; update the Domain pages.')
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__update_entity_domain_associations,
                                               f'Function "{label}"\n{c_hlp}')
        functions_menu.AppendSeparator()
        label = 'Create Reference Value workbooks for new reference-data schemas'
        c_hlp = 'Create empty Reference Value workbooks for new reference-data schemas ' \
                'with schema properties as sheet columns.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__create_missing_reference_value_workbooks,
                                               f'Function "{label}"\n{c_hlp}')
        functions_menu.AppendSeparator()
        label = 'Report active entities (non-deprecated)'
        c_hlp = 'Create a sorted list of group-type|IndividualType for all ' \
                'schemas, which have not been superseded by higher versions.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__report_active_entities,
                                               f'Function "{label}"\n{c_hlp}')
        label = 'Report all superseded entities'
        c_hlp = 'Create a list of kinds, which have been superseded.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__report_superseded_types,
                                               f'Function "{label}"\n{c_hlp}')

        label = 'Update PreferredSchemaVersions.1 with defaults'
        c_hlp = 'Create default content for osdu:wks:reference-data--PreferredSchemaVersions:1 ' \
                'with preferred (latest), maximum (latest) and minimum schema version numbers.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__report_active_entities_preferred,
                                               f'Function "{label}"\n{c_hlp} - please be patient...')

        label = f'Update {Constants.ALL_REFERENCE_VALUES_WB} and {Constants.ALL_ENTITIES_PROPERTIES_WB}'
        c_hlp = (f'Update the content for the {Constants.ALL_REFERENCE_VALUES_WB} and '
                 f'{Constants.ALL_ENTITIES_PROPERTIES_WB} workbooks.')
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__make_all_reference_value_workbook,
                                               f'Function "{label}"\n{c_hlp} - please be patient...')

        label = 'Rework WorkedExample JSON and markdown using superseded entities'
        c_hlp = 'Check all WorkedExample JSON and markdown files for kinds,' \
                'which have been superseded. Replace with latest kind.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__rework_worked_examples_referring_to_superseded_types,
                                               f'Function "{label}"\n{c_hlp}')
        functions_menu.AppendSeparator()
        label = 'Create Bootstrap Resources'
        c_hlp = 'Create the Schema Service bootstrap resources in ./SchemaRegistrationResources/shared-schemas/osdu.'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__bootstrap,
                                               f'Function "{label}"\n{c_hlp}')
        functions_menu.AppendSeparator()
        label = 'Prepare Milestone Publishing'
        c_hlp = 'Prepare the Milestone Publishing - switch to master, generate, commit to Community mirror branch'
        m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__create_milestone,
                                               f'Function "{label}"\n{c_hlp}')
        menu_bar.Append(functions_menu, "&Functions")
        if self.__ENABLE_BRANCH_REPORT:
            functions_menu.AppendSeparator()
            label = 'Create Remote Branch Report'
            c_hlp = 'Create Remote Branch Report to identify stale branches.'
            m_widget = functions_menu.Append(wx.ID_ANY, label, c_hlp)
            self.__populate_widget_function_lookup(m_widget, self.__branch_report,
                                                   f'Function "{label}"\n{c_hlp}')

    def __setup_proposal_options(self, menu_bar):
        options = wx.Menu()
        label = 'Create new proposal'
        c_hlp = 'Create a new proposal workbook by specifying group-type and EntityType version ' \
                '(file name format EntityType.1.0.0).'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__new_proposal,
                                               f'Proposals menu "{label}"\n{c_hlp}')
        label = 'Create new version proposal from an existing schema'
        c_hlp = 'Create a new, incremental proposal workbook version for an existing schema version.'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__update_proposal,
                                               f'Proposals menu "{label}"\n{c_hlp}')
        options.AppendSeparator()
        label = 'Delete a work-in-progress proposal/schema'
        c_hlp = 'Delete a not yet published, work-in-progress proposal workbook and or schemas and documentation.'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__delete_proposal,
                                               f'Proposals menu "{label}"\n{c_hlp}')
        label = 'Rename a work-in-progress proposal/schema'
        c_hlp = 'Rename a not yet published, work-in-progress proposal workbook and or schemas and documentation.'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__rename_proposal,
                                               f'Proposals menu "{label}"\n{c_hlp}')
        # ActivityTemplate menu items
        options.AppendSeparator()
        label = 'Create ActivityTemplate Proposal...'
        c_hlp = 'Create a new ActivityTemplate proposal workbook for defining workflow templates.'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__create_activity_template_proposal,
                                               f'Proposals menu "{label}"\n{c_hlp}')

        label = 'Parse ActivityTemplate Proposals'
        c_hlp = 'Scan for ActivityTemplate_Proposal_*.xlsx files and parse them to JSON with documentation.'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(m_widget, self.__parse_activity_template_proposals,
                                               f'Proposals menu "{label}"\n{c_hlp}')

        options.AppendSeparator()
        label = 'Generate ActivityTemplate Documentation'
        c_hlp = 'Generate or regenerate documentation for all ActivityTemplates. ' \
                'Creates markdown files and updates WorkedExamples index.'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(
            m_widget,
            self.__generate_activity_template_docs,
            f'Proposals menu "{label}"\n{c_hlp}')

        label = 'Validate ActivityTemplate(s)'
        c_hlp = 'Validate ActivityTemplate JSON files for OSDU compliance. ' \
                'Checks structure, parameter definitions, and reference integrity.'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        self.__populate_widget_function_lookup(
            m_widget,
            self.__validate_activity_templates,
            f'Proposals menu "{label}"\n{c_hlp}')

        menu_bar.Append(options, "&Proposals")

    def __setup_manifest_generator_options(self, menu_bar) -> dict:
        options = wx.Menu()
        label = 'Compare manifests against Community Repo'
        c_hlp = 'Check reference value manifests against Community Repository and ' \
                'compute changed, added and dropped records (the latter are clearly undesirable).'
        m_widget = options.Append(wx.ID_ANY, label, c_hlp)
        result = {'CommunityCompare': m_widget.Id}
        self.__populate_widget_function_lookup(m_widget, self.__manifest_generator_community_compare,
                                               f'Manifest Generation function "{label}"\n{c_hlp}')
        menu_bar.Append(options, "&Manifest Changes")
        return result

    def __manifest_generator_arguments(self) -> argparse.Namespace:
        args = ManifestGenerator.external_arguments()
        args.no_integrity_tests = not self.integrity_tests.GetValue()
        args.force = self.re_parse_ref_value_workbooks.GetValue()
        args.community_repo_path = self.paired_repos.get_community_mirror()
        return args

    def __er_analyzer_arguments(self) -> argparse.Namespace:
        args = ErAnalyzerArguments()
        args.drop_diagrams = self.skip_er.GetValue()
        args.only_milestone = self.skip_md.GetValue()
        return args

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

    def __update_branch_name(self):
        if isinstance(self.schema_branch_combo, wx.ComboBox):
            previous_branch = self.schema_repo.branch_name
            self.schema_repo = LocalRepo()
            self.schema_branch_combo.ChangeValue(self.schema_repo.branch_name)
            if previous_branch != self.schema_repo.branch_name:
                print(f'Changed branch from {previous_branch} to {self.schema_repo.branch_name}')
                self.schema_branch_combo.SetValue(self.schema_repo.branch_name)
                ItemsRequiringUpdates.change_branch(self.schema_repo.branch_name)

    def __community_repo(self):
        bs = wx.BoxSizer(wx.HORIZONTAL)
        btn = wx.Button(self.panel, label='Local OSDU Community Mirror Repository...')
        btn.Bind(wx.EVT_BUTTON, self.__on_community_select)
        bs.Add(btn, 1, wx.EXPAND | wx.ALL, 10)
        self.community = wx.TextCtrl(self.panel, value=str(self.paired_repos.get_community_mirror()),
                                     style=wx.SUNKEN_BORDER | wx.TE_READONLY | wx.TE_NO_VSCROLL)
        bs.Add(self.community, 2, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=5)

    def __create_combo(self, bs: wx.BoxSizer, label: wx.StaticText, repo: LocalRepo) -> wx.ComboBox:
        branches = [str(branch) for branch in repo.repo.heads]
        bs.Add(label, 1, wx.EXPAND | wx.ALL, 10)
        style = 0 if self.on_windows() else wx.CB_READONLY
        combo = wx.ComboBox(self.panel, choices=branches, style=style, name=str(LocalRepo))
        combo.ChangeValue(repo.branch_name)
        bs.Add(combo, 2, wx.EXPAND | wx.ALL, 5)
        self.v_sizer.Add(bs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=5)
        combo.Bind(wx.EVT_COMBOBOX, self.__on_schema_repo_branch_select)
        combo.Bind(wx.EVT_COMBOBOX_DROPDOWN, self.__on_schema_repo_dropdown)
        return combo

    def __options(self):
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        vbs = self.__generate_options()
        hbs.Add(vbs, 1, wx.EXPAND | wx.LEFT, 0)
        vbs = self.__example_options()
        hbs.Add(vbs, 2, wx.EXPAND | wx.LEFT, 0)
        vbs = self.__ref_val_manifest_options()
        hbs.Add(vbs, 3, wx.EXPAND | wx.LEFT, 0)
        vbs = self.__documentation_options()
        hbs.Add(vbs, 4, wx.EXPAND | wx.LEFT, 0)
        self.v_sizer.Add(hbs, flag=wx.EXPAND | wx.LEFT, border=15)

    def __generate_options(self) -> wx.BoxSizer:
        vbs = wx.BoxSizer(wx.VERTICAL)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.force = wx.CheckBox(self.panel, label='Re-parse Proposal Workbooks')
        hbs.Add(self.force, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.speculative = wx.CheckBox(self.panel, label='Proposal parsing is speculative')
        self.speculative.SetValue(ItemsRequiringUpdates.get_speculative_parsing_mode())
        hbs.Add(self.speculative, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        return vbs

    def __example_options(self) -> wx.BoxSizer:
        vbs = wx.BoxSizer(wx.VERTICAL)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.validate_worked_examples = wx.CheckBox(self.panel, label='Validate WorkedExamples')
        hbs.Add(self.validate_worked_examples, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.auto_generated_examples = wx.CheckBox(self.panel, label='Create auto-generated examples')
        self.auto_generated_examples.SetValue(True)  # default on
        hbs.Add(self.auto_generated_examples, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        return vbs

    def __ref_val_manifest_options(self) -> wx.BoxSizer:
        vbs = wx.BoxSizer(wx.VERTICAL)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.re_parse_ref_value_workbooks = wx.CheckBox(self.panel, label='Re-parse Reference Value Workbooks')
        hbs.Add(self.re_parse_ref_value_workbooks, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.integrity_tests = wx.CheckBox(self.panel, label='Run Integrity Tests on Reference Value Manifests')
        hbs.Add(self.integrity_tests, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        return vbs

    def __documentation_options(self) -> wx.BoxSizer:
        vbs = wx.BoxSizer(wx.VERTICAL)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.skip_er = wx.CheckBox(self.panel, label='Skip E-R diagram generation')
        hbs.Add(self.skip_er, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        hbs = wx.BoxSizer(wx.HORIZONTAL)
        self.skip_md = wx.CheckBox(self.panel, label='Only md new in milestone')
        hbs.Add(self.skip_md, 1, wx.EXPAND | wx.ALL, 1)
        vbs.Add(hbs, flag=wx.EXPAND | wx.LEFT | wx.RIGHT, border=0)
        return vbs

    def __on_schema_repo_branch_select(self, event):
        cid = event.EventObject.GetId()
        if self.schema_repo.repo.is_dirty():
            self.schema_branch_combo.SetValue(self.schema_repo_branch)  # force back to current branch
            return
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
        if repo.repo.is_dirty():
            self.__branch_dirty_error()

    def __branch_dirty_error(self):
        msg = (f'Error:\n\nThe current branch "{self.schema_repo_branch}" contains uncommitted changes.\n'
               f'Please commit or shelve the changes before changing branch.')
        self.__info_error_message_popup(msg)

    def __set_branch(self, cid: int, branch: str):
        if cid != self._schema_repo_sid:
            return
        previous_branch = self.schema_repo_branch
        if self.__try_set_branch(None, branch):
            self.schema_repo_branch = branch
            ItemsRequiringUpdates.change_branch(branch)
            HintsDialog.update_actions()
            self.__update_action_checkboxes()
        else:
            self.schema_repo_branch = previous_branch
        if self.schema_branch_combo is not None and self.schema_repo_branch is not None:
            self.schema_branch_combo.ChangeValue(self.schema_repo_branch)

    def __try_set_branch(self, repo_path: Union[str, None], branch: str) -> bool:
        repo = LocalRepo(repo_path)
        if branch not in repo.repo.heads:
            self.__info_error_message_popup(f'Error: Branch {branch} no longer exists')
            return False
        try:
            br = repo.repo.heads[branch]
            br.checkout()
        except GitCommandError as err:
            self.__info_error_message_popup(f'Error: GitLab Error\n{str(err)}')
            return False
        return True

    def __on_save(self, event):
        with wx.FileDialog(self, "Save the log", wildcard="XYZ files (*.log)|*.txt",
                           style=wx.FD_SAVE) as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return  # the user changed their mind
            pathname = fileDialog.GetPath()
            if pathname.endswith('.md.txt'):
                pathname = pathname[:-4]
            try:
                lines = self.logs.GetValue().split('\n')
                with open(pathname, 'w') as file:
                    file.writelines('\n'.join(lines))
                if self.__info_error_message_popup(msg='Do you want to clear the Error and Warning Message Area?',
                                                   yes_no=True):
                    self.logs.Clear()
            except IOError:
                wx.LogError(f"Cannot open file '{pathname}'.")

    def __on_exit(self, event):
        self.Close()

    @staticmethod
    def __on_help(event):
        doc_url = ('https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/'
                   '_doc/OsduSchemaComposer.md')
        webbrowser.open(doc_url, new=0, autoraise=True)

    def __on_menu_bar_callback(self, event):
        mid = event.GetId()
        if mid in self.widget_to_function:
            try:
                self.__execute_menubar_function(mid)
            except FatalOsduComposerException as err:
                self.__info_error_message_popup(f'Fatal Error\n{str(err)}')
            except Exception as err:
                self.__log_exception_traceback(err)
        else:
            Logger.log_error_or_warning('Error: Could not figure out which function to execute.')

    def __execute_menubar_function(self, mid):
        menubar_function, message = self.widget_to_function[mid]
        Logger.reset()
        self.__start_and_finish_logging(start=True, message=message)
        menubar_function(mid)
        Logger.report(report_spelling=False, what=message)
        self.__start_and_finish_logging(start=False)

    @staticmethod
    def __on_report_orphans(mid):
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
                    readme = os.path.join('E-R', Constants.README_MD)
                    sha, _ = repo.last_commit(readme)
                    if sha is None:
                        msg = "Error: The repository doesn't seem to be correct."
                    else:
                        self.community.Clear()
                        self.community.AppendText(pathname)
                        self.paired_repos.set_community_mirror(pathname)
                        community_repo = CommunityRepo(pathname)
                        ok = NewMilestone.launch(self.panel, community_repo)
                        if not ok:
                            exit('The next milestone type must be set. Exit')
                except git.InvalidGitRepositoryError as err:
                    msg = f'Error: GitLab error:\n{str(err)}'
            if msg is not None:
                self.__info_error_message_popup(msg)

    def __initialize_milestone_sync_repo(self, repo_name: str, local_repo_setup: LocalRepoSetup):
        pathname = local_repo_setup.clones[repo_name].path
        repo = LocalRepo(path=pathname)
        repo_ok = LocalRepoSelector.validate_named_repo(repo_name, repo)
        if repo_ok:
            msg = ''
            _, _, branch_name = LocalRepoSetup.issue_and_branch_name(repo_name)
            self.milestone_sync_repo = MilestoneSyncRepo(repo_name, pathname, branch_name)
        else:
            msg = f"The repository {LocalRepoSetup.DD_MIRROR_BRANCH} doesn't seem to be correct."
        return msg

    def __on_start(self, event):
        ok = self.__generate_all(True)
        if ok and HintsDialog.launch(self.panel):  # drop the hints on crash
            self.__update_action_checkboxes()

    def __generate_all(self, start: bool) -> bool:
        ok = True
        Utility.milestone_status()
        self.__update_branch_name()
        if start:
            self.__reset_and_start()
            if isinstance(Logger.WIDGET, wx.TextCtrl):
                if self.schema_repo_branch != self.__previous_branch:
                    Logger.WIDGET.Clear()
                    self.__previous_branch = self.schema_repo_branch
        try:
            self.__execute_selected_steps()
        except FatalOsduComposerException as err:
            self.__info_error_message_popup(f'Fatal Error\n{str(err)}')
            ok = False  # the method above exists with error, we should never get here.
        except Exception as err:  # catch all crashes and record traceback
            self.__log_exception_traceback(err)
            ok = False
        self.__start_and_finish_logging(start=False)
        return ok

    def __update_action_checkboxes(self):
        for action, enabled in HintsDialog.ACTIONS.items():
            if check_box := self.action_to_checkbox.get(action):
                check_box.SetValue(enabled)
        self.speculative.SetValue(ItemsRequiringUpdates.get_speculative_parsing_mode())

    def __execute_selected_steps(self):
        self.__is_community_path_set()  # give an opportunity to set the path
        SchemaInfo.load_remote_schema_status(self.paired_repos.get_community_mirror())
        ItemsRequiringUpdates.set_speculative_parsing_mode(self.speculative.GetValue())
        if self.composer_to_run.GetValue():
            Logger.stage_info_push('Schema Generation')
            if self.__schema_generator_arguments().force:
                ItemsRequiringUpdates.reset_state(ItemsRequiringUpdates.SCHEMAS)
            OsduSchemaComposer(arguments=self.__schema_generator_arguments())
            Progress.increment_schemas(finish=True)
            Logger.stage_info_pop()
        if self.reference_values_to_run.GetValue():
            Logger.stage_info_push('Reference Value Manifests')
            arguments = self.__manifest_generator_arguments()
            if self.__schema_generator_arguments().force:
                ItemsRequiringUpdates.reset_state(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS)
            ManifestGenerator(arguments)
            Logger.stage_info_pop()
        if self.example_to_run.GetValue():
            Logger.stage_info_push('Examples')
            example_args = self.__example_arguments()
            if example_args.validate_worked_examples and example_args.auto_generate_examples:
                ItemsRequiringUpdates.reset_state(ItemsRequiringUpdates.GENERATED_EXAMPLES)
            MainExampleGenerator(example_args)
            Progress.increment_examples(finish=True)
            Logger.stage_info_pop()
        if self.documentation_to_run.GetValue():
            Logger.stage_info_push('Documentation')
            DdmsFootprintInventory.reset()  # force refresh
            er_arguments = self.__er_analyzer_arguments()
            if not er_arguments.drop_diagrams and not er_arguments.only_milestone:
                ItemsRequiringUpdates.reset_state(ItemsRequiringUpdates.DOCUMENTATION_MDS)
            ErAnalyzer(er_arguments)
            Progress.increment_documentations(finish=True)
            Logger.stage_info_pop()
        if self.guides_to_run.GetValue():
            self.__update_guides_and_worked_examples()
        if self.upgrades_to_run.GetValue():
            self.__run_schema_upgrades()
        ItemsRequiringUpdates.save()

    @staticmethod
    def __update_guides_and_worked_examples():
        Logger.stage_info_push('Update/inject record examples')
        # start
        ug_mds = UsageGuide.all_guide_mds()
        all_mds = MarkdownJsonFragmentMerger.all_markdowns_to_check_for_merging()
        Progress.GUIDES_EXAMPLES_RANGE = len(all_mds) + len(ug_mds)
        for md in all_mds:
            MarkdownJsonFragmentMerger.merge_json_fragments(md)
            Progress.increment_guides_examples()
        Logger.stage_info_pop()
        Logger.stage_info_push('Update Schema Usage Guide')
        #  next UsageGuide
        ug = UsageGuide(ug_mds)
        Logger.stage_info_pop()
        Logger.stage_info_push('Update Schema Usage Glossary')
        Glossary(ug)
        Logger.stage_info_pop()
        Logger.stage_info_push('Validate Internal Hyperlinks')
        ValidateHyperLinks().validate_internal_links()
        #  done
        Progress.increment_guides_examples(finish=True)
        Logger.stage_info_pop()
        Logger.report(report_spelling=False, what='Guides/JSON Injection')

    def __run_schema_upgrades(self):
        Logger.stage_info_push('Schema Upgrade Configurations')
        configuration = SchemaUpgradeConfiguration()
        configuration.save()
        Logger.stage_info_pop()
        Logger.stage_info_push('Reference Value Upgrade-Lookup')
        SchemaUpgradeReferenceCatalog()
        Logger.stage_info_pop()
        Logger.stage_info_push('Schema Upgrade Configuration Testing')
        SchemaUpgradeTester(configuration, not self.skip_md.GetValue() or self.force.GetValue())
        Logger.report(report_spelling=False, what='Schema Upgrade/Reference Value Look-Up')
        Progress.increment_schema_upgrade(finish=True)
        Logger.stage_info_pop()

    @staticmethod
    def __create_missing_reference_value_workbooks(mid):
        EntityDependencies.reset()
        EntityDependencies()
        generator = GenerateProposedReferenceValueWorkbooks()
        if generator.count_created == 0:
            Logger.log_error_or_warning('Warning: No missing reference-value workbooks found.')
        else:
            Logger.WIDGET.AppendText('\nCreated:\n{}\n'.format('\n'.join(generator.generated)))

    @staticmethod
    def __report_active_entities(mid):
        EntityDependencies.reset()
        EntityDependencies()
        lns = ['']
        lns.extend(
            f'{g_t.get(EntityDependencies.ENTITY_GROUP, "")}|{g_t.get(EntityDependencies.ENTITY_NAME, "")}'
            for g_t in EntityDependencies.list_active_entities()
        )
        lns.append('')
        Logger.WIDGET.AppendText('\n'.join(lns))

    @staticmethod
    def __report_active_entities_preferred(mid):
        PreferredSchemaVersion()
        DomainDescriptions().report()  # also update the report by linking the to the latest schema versions

    @staticmethod
    def __make_all_reference_value_workbook(mid, write_file=True) -> bool:
        what = 'Updating' if write_file else 'Checking'
        Logger.stage_info_push(f'{what} the {Constants.ALL_REFERENCE_VALUES_WB} workbook... please be patient', True)
        wrote_ref = ReferenceValueExamples.reference_value_inventory(write_file)
        Logger.stage_info_pop()
        Logger.stage_info_push(f'{what} the {Constants.ALL_ENTITIES_PROPERTIES_WB} workbook... please be patient', True)
        aep = AllEntitiesProperties(write_file)
        wrote_prp = aep.update_required
        Logger.stage_info_pop()
        return wrote_ref or wrote_prp

    @staticmethod
    def __report_superseded_types(mid):
        EntityDependencies.reset()
        EntityDependencies()
        lns = ['']
        lns.extend(iter(EntityDependencies.list_superseded_kinds()))
        lns.append('')
        Logger.WIDGET.AppendText('\n'.join(lns))

    @staticmethod
    def __rework_worked_examples_referring_to_superseded_types(mid):
        EntityDependencies.reset()
        EntityDependencies()
        lns = ['', 'Reworking Worked example JSON files if necessary...', '']
        kinds = EntityDependencies.list_superseded_kinds()
        files = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT)
        md_refs = {}
        for path in files:
            if 'Updates' in path:
                continue
            text = json.dumps(Utility.load_json(path))
            for kind in kinds:
                superseded = EntityDependencies.latest_superseded_minor_version_kind(kind)
                if superseded == kind:  # no action required
                    continue
                superseded_key = EntityDependencies.entity_key_by_kind(superseded)
                kind_key = EntityDependencies.entity_key_by_kind(kind)
                new_md = f'{superseded_key.replace(Constants.SEPARATOR_UNESCAPED, "/")}.md'
                old_md = f'{kind_key.replace(Constants.SEPARATOR_UNESCAPED, "/")}.md'
                md_refs[old_md] = new_md
                if kind in text:
                    lns.append(f'{path}: refers to {kind}, replaced by {superseded}')
                    text = text.replace(kind, superseded)
                    Utility.save_json(json.loads(text), path)
        for folders in [Constants.WORKED_EXAMPLES_FOLDER, UsageGuide.GUIDE_CHAPTERS]:
            OsduApp.__rework_md_version_references(folders, md_refs, lns)
        Logger.WIDGET.AppendText('\n'.join(lns))

    @staticmethod
    def __rework_md_version_references(folders: list[str], md_refs: dict[str, str], lines_to_report: list[str]):
        lines_to_report.extend(['', f'Reworking markdown files in {folders[-1]} if necessary...', ''])
        files = Utility.find_files(folders, Constants.SCHEMA_ROOT, search_expression='*.md')
        for path in files:
            if 'Updates' in path:
                continue
            lines = Utility.load_md(path)
            text = '\n'.join(lines)
            changed = False
            for old_md, new_md in md_refs.items():
                if old_md in text:
                    lines = text.split('\n')
                    for i, line in enumerate(lines):
                        if old_md in line and 'MigrationGuides' not in line:
                            lines[i] = line.replace(old_md, new_md)
                            lines_to_report.append(f'{path}: refers to {old_md}, replaced by {new_md}')
                            changed = True
                    text = '\n'.join(lines)
            if changed:
                Utility.save_md(text.split('\n'), path)
        lines_to_report.append('')

    @staticmethod
    def __report_reference_value_problems(mid):
        if lines := ReferenceDataOrphanCheck().analyse():
            Logger.WIDGET.AppendText('\nProblems:\n{}\n'.format('\n'.join(lines)))
            Logger.log_error_or_warning('Some problems, see above')
        else:
            Logger.WIDGET.AppendText('No anomalies: perfect.')

    @staticmethod
    def __update_entity_domain_associations(mid):
        EntityDomainAssignments().augment_domain_assignment()
        DomainDescriptions().report()
        Logger.WIDGET.AppendText('Please review and compare\n'
                                 '_doc/_Domain/Domains-and-datatypes-Registry.csv.csv\n'
                                 '_doc/_Domain/Domains-and-datatypes-Registry.csv\n'
                                 'Then copy-by-value into _doc/_Domain/Domains-and-datatypes-Registry.xlsx\n'
                                 'and re-run this function to update the domain markdown pages.')

    def __start_and_finish_logging(self, start: bool, message=''):
        if not isinstance(Logger.WIDGET, wx.TextCtrl):
            return
        if start:
            self.__start_date = datetime.datetime.now(tz=get_localzone())
            if self.schema_repo_branch != self.__previous_branch:
                Logger.WIDGET.Clear()
                self.__previous_branch = self.schema_repo_branch
            text = f'Started {datetime.datetime.now(tz=get_localzone()).isoformat(timespec="seconds")}\n'
            if message:
                text = f'{text}{message}\n'
            Logger.WIDGET.AppendText(text)
        else:
            current = datetime.datetime.now(tz=get_localzone())
            delta = current - self.__start_date
            status = 'Finished'
            Logger.WIDGET.AppendText(f'\n\n{status} '
                                     f'{current.isoformat(timespec="seconds")}, '
                                     f'runtime: {int(delta.total_seconds())} seconds\n')

    @staticmethod
    def __log_a_message(message: str):
        if not isinstance(Logger.WIDGET, wx.TextCtrl):
            return
        Logger.WIDGET.AppendText(f'{message}\n')

    def __branch_report(self, mid):
        bsr = BranchStatusReport(None, Constants.REFERENCE_VALUES_REPO)
        with wx.ProgressDialog('Branch Report Progress', 'Computing Branch Status...', parent=self,
                               style=wx.PD_AUTO_HIDE | wx.PD_APP_MODAL | wx.CANCEL) as progress:
            bsr.report(progress)

    def __bootstrap(self, mid):
        arguments = SchemaServiceBootstrapper.external_arguments()
        SchemaServiceBootstrapper(arguments)

    def __create_milestone(self, mid):
        doc_url = ('https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/'
                   '_doc/MilestonePublishProcedure.md#milestone-instructions')
        webbrowser.open(doc_url, new=0, autoraise=True)
        paired_repo = PairedRepos()
        local_repo_setup = paired_repo.get_local_repo_setup()
        with LocalRepoSelector(self.panel, local_repo_setup) as dlg:
            if dlg.ShowModal() != wx.ID_OK:
                return  # give up
            elif dlg.is_complete:
                local_repo_setup = dlg.get_local_repo_setup
                paired_repo.set_local_repo_setup(local_repo_setup)
            else:
                missing = []
                for clone in dlg.get_local_repo_setup.clones.values():
                    if not clone.defined:
                        missing.append(f'"{clone.name}"')
                missing_lst = ', '.join(missing)
                self.__info_error_message_popup(f'Error: All local git repositories must be defined.\n'
                                                f'Please clone the missing repositories {missing_lst}.')
                return
        self.__sync_schema_service_resources(mid, local_repo_setup)
        self.__sync_dd_mirror_milestone(mid, local_repo_setup)

    def __sync_schema_service_resources(self, mid, local_repo_setup: LocalRepoSetup):
        self.__initialize_milestone_sync_repo(LocalRepoSetup.SYS_SCHEMA, local_repo_setup)
        if not self.milestone_sync_repo:
            return
        local_repo = self.milestone_sync_repo.checkout_master_locally()
        if not local_repo:
            Logger.log_error_or_warning('Error: could not check out local master.')
            return
        self.__bootstrap(mid)
        branch = self.milestone_sync_repo.branch.name
        Logger.stage_info_push(f'Synchronizing to {LocalRepoSetup.SYS_SCHEMA} branch "{branch}".')
        self.milestone_sync_repo.synchronize_all()
        Logger.stage_info_pop()

    def __sync_dd_mirror_milestone(self, mid, local_repo_setup: LocalRepoSetup):
        self.__initialize_milestone_sync_repo(LocalRepoSetup.DD_MIRROR_BRANCH, local_repo_setup)
        if not self.milestone_sync_repo:
            return
        local_repo = self.milestone_sync_repo.checkout_master_locally()
        if not local_repo:
            Logger.log_error_or_warning('Error: could not check out local master.')
            return
        if self.__make_all_reference_value_workbook(mid, write_file=False):
            msg = (f'Error: {Constants.ALL_REFERENCE_VALUES_WB} and/or {Constants.ALL_ENTITIES_PROPERTIES_WB} '
                   f'must be regenerated and committed.')
            self.__info_error_message_popup(msg)
            self.milestone_sync_repo.checkout_previous_local_branch(local_repo)
            return
        if self.__preferred_schema_version_update_required():
            self.milestone_sync_repo.checkout_previous_local_branch(local_repo)
            return
        self.__reset_and_start()

        self.__bootstrap(mid)
        self.__set_generate_all_options()
        self.__generate_all(False)
        branch = self.milestone_sync_repo.branch.name
        Logger.stage_info_push(f'Synchronizing to {LocalRepoSetup.DD_MIRROR_BRANCH} branch "{branch}".')
        self.milestone_sync_repo.synchronize_all()
        Logger.stage_info_pop()

    def __reset_and_start(self):
        OsduSpellChecker.reset()  # clear the word list
        Progress.reset()
        Logger.reset()
        self.__start_and_finish_logging(start=True)

    def __preferred_schema_version_update_required(self) -> bool:
        psv = PreferredSchemaVersion(write=False)
        if psv.update_required:
            msg = (f'Error: The {os.path.basename(psv.PREFERRED_SCHEMA_VERSION_WORKBOOK)} must be updated first, '
                   f'committed, followed by re-generating Reference Value manifests.')
            self.__info_error_message_popup(msg)
        return psv.update_required

    def __set_generate_all_options(self):
        self.composer_to_run.SetValue(True)
        self.speculative.SetValue(False)
        self.force.SetValue(True)

        self.reference_values_to_run.SetValue(True)
        self.integrity_tests.SetValue(True)

        self.example_to_run.SetValue(True)
        self.validate_worked_examples.SetValue(True)
        self.auto_generated_examples.SetValue(True)

        self.documentation_to_run.SetValue(True)
        self.skip_er.SetValue(False)
        self.skip_md.SetValue(False)

        self.guides_to_run.SetValue(True)
        self.upgrades_to_run.SetValue(True)

    def __manifest_generator_community_compare(self, mid):
        if self.__manifest_generator_option_widgets['CommunityCompare'] == mid:
            self.__run_manifest_generator_community_compare()

    def __run_manifest_generator_community_compare(self):
        if mirror := self.paired_repos.get_community_mirror():
            Logger.stage_info_push('Comparing reference values with Community repo')
            path = os.path.join(mirror, Constants.REFERENCE_VALUES)
            args = ManifestGenerator.external_arguments()
            args.report_community = path
            ManifestGenerator(args)
            Logger.stage_info_pop()
        else:
            Logger.log_error_or_warning('Error: No comparison possible. '
                                        'No path to the "Local OSDU Community Mirror Repository" selected.')

    def __schema_generator_arguments(self) -> argparse.Namespace:
        args = OsduSchemaComposer.arguments() if self.ARGUMENTS is None else self.ARGUMENTS
        args.speculative = self.speculative.GetValue()
        args.force = self.force.GetValue()
        return args

    def __example_arguments(self) -> argparse.Namespace:
        args = ExampleGeneratorArguments()
        args.validate_worked_examples = self.validate_worked_examples.GetValue()
        args.auto_generate_examples = self.auto_generated_examples.GetValue()
        return args

    def __new_proposal(self, mid):
        with ProposalSelector(self.panel, ProposalSelector.NEW_TYPE) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                print(f'Ok selected: group-type: {dlg.group_type}--{dlg.entity_name_version}')
                args = Arguments()
                args.g = dlg.group_type
                args.e = dlg.entity_name_version
                pg = ProposalGenerator(args)
                kind = Constants.path_to_kind(pg.workbook_path)
                Logger.WIDGET.AppendText(f'Created proposal for kind {kind}')
                fn = os.path.basename(pg.workbook.path)
                gt = os.path.basename(os.path.dirname(pg.workbook_path))
                info = f'Please open the workbook {fn}\nin folder {gt}\n' \
                       f'and save it before continuing with the schema generation.'
                self.__info_error_message_popup(info)
            else:
                Logger.log_error_or_warning('Gave up creating a new proposal workbook', immediate=True)

    def __delete_proposal(self, mid):
        with ProposalSelector(self.panel, ProposalSelector.DELETE_TYPE) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                entity_version = f'{dlg.group_type}{Constants.SEPARATOR_UNESCAPED}{dlg.entity_name_version}'
                print(f'Ok selected for deletion: group-type: {entity_version}')
                path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, dlg.group_type,
                                        dlg.entity_name_version + Constants.JSON_EXTENSION))
                kind = Constants.path_to_kind(path)
                info = f'Deletion of work-in-progress {kind}'
                Logger.log_error_or_warning(info, immediate=True)
                info = info + '\n' + self.schema_repo.delete_schema(entity_version)
                self.__info_error_message_popup(info)
                self.__clean_dependencies()
            else:
                Logger.log_error_or_warning('Gave up deleting a work-in-progress proposal/schema', immediate=True)

    def __generate_activity_template_docs(self, mid):
        """Generate documentation for all ActivityTemplates"""
        Logger.stage_info_push('ActivityTemplate Documentation Generation')

        # Create documentation generator
        doc_gen = ActivityTemplateDocumentationGenerator()

        # Find ActivityTemplates directory
        templates_dir = os.path.join(
            Constants.SCHEMA_ROOT,
            'OsduStandardRecords',
            'ActivityTemplates'
        )

        if not os.path.exists(templates_dir):
            info = f'ActivityTemplates directory not found: {templates_dir}'
            Logger.log_error_or_warning(info, immediate=True)
            self.__info_error_message_popup(info)
            Logger.stage_info_pop()
            return

        count = 0
        errors = []

        # Walk through all ActivityTemplate JSON files
        for root, dirs, files in os.walk(templates_dir):
            for file in files:
                if not file.endswith('.json'):
                    continue

                template_json_path = os.path.join(root, file)

                # Find corresponding example
                example_json_path = self.__find_example_for_template(template_json_path)

                # Determine state (default to Accepted for existing templates)
                state = 'Accepted'

                try:
                    Logger.WIDGET.AppendText(f'Generating docs for {file}...')

                    # Generate documentation (both Type 1 and Type 2)
                    results = doc_gen.generate_all_documentation(
                        template_json_path,
                        example_json_path,
                        state
                    )

                    count += 1

                    # Log what was generated
                    for doc_type, path in results.items():
                        Logger.WIDGET.AppendText(f'  ✅ {doc_type}: {os.path.basename(path)}')

                except Exception as e:
                    error_msg = f"Error generating docs for {file}: {str(e)}"
                    errors.append(error_msg)
                    Logger.log_error_or_warning(error_msg)

        Logger.stage_info_pop()

        # Show summary
        info = f'ActivityTemplate Documentation Generation Complete!\n\n'
        info += f'Templates processed: {count}\n'
        if errors:
            info += f'\nErrors encountered: {len(errors)}\n'
            for error in errors[:5]:  # Show first 5 errors
                info += f'  - {error}\n'
            if len(errors) > 5:
                info += f'  ... and {len(errors) - 5} more errors\n'
        else:
            info += '\nNo errors!'

        Logger.WIDGET.AppendText(info)
        self.__info_error_message_popup(info)

    def __find_example_for_template(self, template_json_path):
        """Find the corresponding example JSON for an ActivityTemplate"""
        # Extract domain and filename from template path
        # e.g., /path/OsduStandardRecords/ActivityTemplates/Subsurface.Geology-Petrophysics/TemplateName.1.json
        parts = template_json_path.split(os.sep)

        if 'ActivityTemplates' in parts:
            idx = parts.index('ActivityTemplates')
            if idx + 1 < len(parts):
                domain = parts[idx + 1]  # e.g., "Subsurface.Geology-Petrophysics"
                filename = parts[-1]

                # Convert template filename to example filename
                # TemplateName.1.json → TemplateName_Example.1.json
                base_name = filename.replace('.json', '_Example.json')

                # Build example path
                example_path = os.path.join(
                    Constants.SCHEMA_ROOT,
                    'Examples',
                    'WorkedExamples',
                    'OsduStandardActivityExamples',
                    domain,
                    base_name
                )

                if os.path.exists(example_path):
                    return example_path

        return None

    def __validate_activity_templates(self, mid):
        """Validate all ActivityTemplate JSON files"""
        Logger.stage_info_push('ActivityTemplate Validation')

        # Create validator
        validator = ActivityTemplateValidator()

        # Find ActivityTemplates directory
        templates_dir = os.path.join(
            Constants.SCHEMA_ROOT,
            'OsduStandardRecords',
            'ActivityTemplates'
        )

        if not os.path.exists(templates_dir):
            info = f'ActivityTemplates directory not found: {templates_dir}'
            Logger.log_error_or_warning(info, immediate=True)
            self.__info_error_message_popup(info)
            Logger.stage_info_pop()
            return

        total_count = 0
        passed_count = 0
        failed_count = 0
        warning_count = 0

        # Walk through all ActivityTemplate JSON files
        for root, dirs, files in os.walk(templates_dir):
            for file in files:
                if not file.endswith('.json'):
                    continue

                template_json_path = os.path.join(root, file)
                total_count += 1

                Logger.WIDGET.AppendText(f'\nValidating {file}...')

                try:
                    # Validate template
                    is_valid = validator.validate_template(template_json_path)

                    if is_valid:
                        if len(validator.validation_warnings) > 0:
                            warning_count += 1
                            Logger.WIDGET.AppendText(f'  ✅ Passed (with {len(validator.validation_warnings)} warnings)')
                        else:
                            passed_count += 1
                            Logger.WIDGET.AppendText(f'  ✅ Passed')
                    else:
                        failed_count += 1
                        Logger.WIDGET.AppendText(f'  ❌ Failed')

                except Exception as e:
                    failed_count += 1
                    error_msg = f"  ❌ Validation error for {file}: {str(e)}"
                    Logger.log_error_or_warning(error_msg)
                    Logger.WIDGET.AppendText(error_msg)

        Logger.stage_info_pop()

        # Show summary
        info = f'ActivityTemplate Validation Complete!\n\n'
        info += f'Total templates: {total_count}\n'
        info += f'✅ Passed: {passed_count}\n'
        info += f'⚠️  Passed with warnings: {warning_count}\n'
        info += f'❌ Failed: {failed_count}\n\n'

        if failed_count == 0 and warning_count == 0:
            info += 'All templates are valid with no issues!'
        elif failed_count == 0:
            info += 'All templates passed validation (some have warnings)'
        else:
            info += 'Some templates have errors that need to be fixed'

        Logger.WIDGET.AppendText(f'\n{info}')
        self.__info_error_message_popup(info)

    def __update_proposal(self, mid):
        with ProposalSelector(self.panel, ProposalSelector.UPD_TYPE) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                args = Arguments()
                args.g = dlg.group_type
                args.e = dlg.entity_name_version
                args.v = dlg.version
                pg = ProposalGenerator(args)
                fn = os.path.basename(pg.workbook.path)
                gt = os.path.basename(os.path.dirname(pg.workbook_path))
                kind = Constants.path_to_kind(pg.workbook_path)
                Logger.WIDGET.AppendText(f'Created proposal for kind {kind}')
                if gt == Constants.ABSTRACT:
                    self.__dependent_proposals_create_commands(args)
                print(f'Ok selected: group-type: {dlg.group_type}--{dlg.entity_name_version} '
                      f'new version {dlg.version}')
                info = f'Please open the workbook {fn}\nin folder {gt}\n' \
                       f'and save it before continuing with the schema generation.'
                self.__info_error_message_popup(info)
            else:
                Logger.log_error_or_warning('Gave up incrementing a schema version', immediate=True)

    def __rename_proposal(self, mid):
        with ProposalSelector(self.panel, ProposalSelector.RENAME_TYPE) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                src_ev = f'{dlg.group_type}{Constants.SEPARATOR_UNESCAPED}{dlg.entity_name_version}'
                src_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, dlg.group_type,
                                            dlg.entity_name_version + Constants.JSON_EXTENSION))
                src_kind = Constants.path_to_kind(src_path)
                trg_ev = f'{dlg.group_type}{Constants.SEPARATOR_UNESCAPED}{dlg.rename_to}'
                trg_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, dlg.group_type,
                                            dlg.rename_to + Constants.JSON_EXTENSION))
                trg_kind = Constants.path_to_kind(trg_path)
                print(f'Ok selected for renaming: group-type: {src_kind}  to {trg_path}')
                info = f'Preparing rename of work-in-progress {src_kind} to {trg_kind}'
                Logger.WIDGET.AppendText(info)
                info = self.schema_repo.rename_schema(src_ev, trg_ev)
                self.__clean_dependencies()
                self.__info_error_message_popup(info)
            else:
                Logger.log_error_or_warning('Gave up renaming a work-in-progress proposal/schema', immediate=True)

    def __create_activity_template_proposal(self, mid):
        """Create a new ActivityTemplate proposal workbook"""
        with ActivityTemplateDialog(self.panel) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                try:
                    Logger.log_error_or_warning(
                        f'Creating ActivityTemplate proposal: {dlg.template_name} v{dlg.version}',
                        immediate=True)

                    # Create domain subdirectory
                    schema_root = Constants.SCHEMA_ROOT
                    domain_folder = f'{dlg.domain_l1}.{dlg.domain_l2}'
                    proposals_dir = os.path.join(schema_root, 'Proposals', 'activity-templates', domain_folder)

                    # Create directory if it doesn't exist
                    if not os.path.exists(proposals_dir):
                        os.makedirs(proposals_dir)
                        Logger.log_error_or_warning(f'Created directory: {proposals_dir}', immediate=True)

                    # Create the proposal
                    generator = ActivityTemplateProposalGenerator()
                    workbook_path = generator.create_proposal(
                        template_name=dlg.template_name,
                        version=dlg.version,
                        domain_l1=dlg.domain_l1,
                        domain_l2=dlg.domain_l2,
                        output_dir=proposals_dir
                    )

                    filename = os.path.basename(workbook_path)

                    # Success message
                    info = (f'✅ ActivityTemplate proposal created!\n\n'
                            f'File: {filename}\n'
                            f'Location: {proposals_dir}\n\n'
                            f'Next steps:\n'
                            f'1. Open the workbook in Excel\n'
                            f'2. Fill in parameter definitions\n'
                            f'3. Save and close the workbook\n'
                            f'4. Use "Parse ActivityTemplate Proposals" to generate JSON')

                    self.__info_error_message_popup(info)
                    Logger.log_error_or_warning(f'✅ Created: {filename}', immediate=True)

                    # Open the workbook automatically
                    if OsduApp.on_windows():
                        os.startfile(workbook_path)
                    else:
                        import subprocess
                        subprocess.call(['open', workbook_path])

                except Exception as e:
                    error_msg = f'❌ Error creating ActivityTemplate proposal:\n{str(e)}'
                    Logger.log_error_or_warning(error_msg, immediate=True)
                    self.__info_error_message_popup(error_msg)
            else:
                Logger.log_error_or_warning('Cancelled ActivityTemplate proposal creation', immediate=True)

    def __parse_activity_template_proposals(self, mid):
        """Scan for and parse all ActivityTemplate proposal workbooks"""
        try:
            Logger.log_error_or_warning('🔍 Scanning for ActivityTemplate proposals...', immediate=True)

            schema_root = Constants.SCHEMA_ROOT
            proposals_base = os.path.join(schema_root, 'Proposals', 'activity-templates')
            proposal_files = []

            # Check if base directory exists
            if not os.path.exists(proposals_base):
                msg = f'⚠️ ActivityTemplate proposals directory not found.\n\nExpected location: {proposals_base}'
                Logger.log_error_or_warning(msg, immediate=True)
                self.__info_error_message_popup(msg)
                return

            # Scan all domain subdirectories
            for domain_folder in os.listdir(proposals_base):
                domain_path = os.path.join(proposals_base, domain_folder)

                # Skip if not a directory
                if not os.path.isdir(domain_path):
                    continue

                # Scan for proposal files in this domain folder
                for file in os.listdir(domain_path):
                    if file.startswith('ActivityTemplate_Proposal_') and file.endswith('.xlsx'):
                        if not file.startswith('~$'):
                            file_path = os.path.join(domain_path, file)
                            proposal_files.append(file_path)
                            Logger.log_error_or_warning(
                                f'  Found: {domain_folder}/{file}',
                                immediate=True)

            if not proposal_files:
                msg = f'⚠️ No ActivityTemplate proposals found.\n\nSearched in: {proposals_base}\n\nLooking for: */ActivityTemplate_Proposal_*.xlsx'
                Logger.log_error_or_warning(msg, immediate=True)
                self.__info_error_message_popup(msg)
                return

            Logger.log_error_or_warning(
                f'📄 Found {len(proposal_files)} ActivityTemplate proposal(s)',
                immediate=True)

            # Parse each proposal
            parser = ActivityTemplateParser()
            success_count = 0
            error_count = 0

            for proposal_path in proposal_files:
                filename = os.path.basename(proposal_path)
                domain = os.path.basename(os.path.dirname(proposal_path))
                Logger.log_error_or_warning(f'\n📊 Parsing: {domain}/{filename}', immediate=True)

                try:
                    # Parse the proposal
                    result = parser.parse_excel_workbook(proposal_path)

                    if result:
                        success_count += 1
                        Logger.log_error_or_warning(f'  ✅ Parsed successfully', immediate=True)
                    else:
                        error_count += 1
                        Logger.log_error_or_warning(f'  ❌ Parsing failed', immediate=True)

                except Exception as e:
                    error_count += 1
                    Logger.log_error_or_warning(f'  ❌ Error: {str(e)}', immediate=True)

            # Summary
            summary = (f'\n{"=" * 80}\n'
                       f'📊 ActivityTemplate Parsing Summary:\n'
                       f'  ✅ Successful: {success_count}\n'
                       f'  ❌ Failed: {error_count}\n'
                       f'  📁 Total: {len(proposal_files)}\n'
                       f'{"=" * 80}')

            Logger.log_error_or_warning(summary, immediate=True)

            if success_count > 0:
                output_msg = (f'✅ Successfully parsed {success_count} ActivityTemplate(s)!\n\n'
                              f'Generated files:\n'
                              f'• ActivityTemplate JSON in OsduStandardRecords/ActivityTemplates/\n'
                              f'• Documentation in OsduStandardRecords/ActivityTemplates/\n'
                              f'• Diagrams in OsduStandardRecords/ActivityTemplates/_diagrams/\n'
                              f'• Activity examples in Examples/WorkedExamples/OsduStandardActivityExamples/')
                self.__info_error_message_popup(output_msg)

        except Exception as e:
            error_msg = f'❌ Error during ActivityTemplate parsing:\n{str(e)}'
            Logger.log_error_or_warning(error_msg, immediate=True)
            self.__info_error_message_popup(error_msg)

    @staticmethod
    def __clean_dependencies():
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        # the following removes renamed/deleted items
        EntityDependencies.save_dependencies(EntityDependencies.ENTITY_DEPENDENCIES)

    @staticmethod
    def __dependent_proposals_create_commands(in_args: Arguments):
        new_v = in_args.v.split('.')
        old_v = in_args.e.split('.')[-3:]
        if new_v[0] != old_v[0]:
            increment = 'major'
        elif new_v[1] != old_v[1]:
            increment = 'minor'
        else:
            increment = 'patch'
        if commands := EntityDependencies.update_proposal_commands_for_fragment(in_args.e,
                                                                                increment=increment, status='Accepted'):
            lines = ['-', 'The updated schema fragment is included by other fragments/entities.',
                     'To update the consuming fragments/entities, run the following command(s) at the repository root:',
                     '-', *commands, '-']
        else:
            lines = [f'{in_args.e} was not used']
        Logger.WIDGET.AppendText('\n'.join(lines))

    def __is_community_path_set(self):
        warning = ('No path to a OSDU community repo clone set. '
                   'This way the current working branch must not be pushed to the remote branch.')
        if isinstance(self.community, wx.TextCtrl):
            community_path = self.community.GetValue()
            if community_path == str(None):
                if self.__info_error_message_popup(f'Error: Community path undefined\n\n{warning}\n'
                                                   f'Do you want to select the path now?', yes_no=True):
                    self.__on_community_select(None)
                if self.community.GetValue() == str(None):
                    Logger.WIDGET.AppendText(warning)

    def __log_exception_traceback(self, err: BaseException):
        """Log the traceback of an unhandled exception (crash)."""
        trace_back = ''.join(traceback.TracebackException.from_exception(err).format())
        msg = f'Fatal Error (unhandled script error, please submit an issue):\n{str(err)}\n\n{trace_back}'
        self.__info_error_message_popup(msg)
        Logger.log_error_or_warning(msg, True)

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


if __name__ == '__main__':
    OsduApp.launch_app()
