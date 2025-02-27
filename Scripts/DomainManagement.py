import os
import csv
import pathlib
from typing import Tuple, Union  # , Self in 3.11
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.EntityDependencies import EntityDependencies
from Scripts.DdmsFootprint import DdmsFootprintInventory


class DomainConstants(object):
    NAME = 'Name'
    CODE = 'Code'
    DESCRIPTION = 'Description'
    PARENT_DOMAIN = 'ParentDomain'
    SUB_DOMAINS = 'SubDomains'
    GT_ET = 'group-type--EntityType'
    CONSUMED = 'Consumed'
    L1 = 'L1'
    L2 = 'L2'
    CATALOG_SPEC = os.path.join(Constants.SCHEMA_ROOT, '_doc', '_Domain', 'reference-data--Catalogs-Selection.json')

    @staticmethod
    def load_catalog_types() -> list[str]:
        if os.path.isfile(DomainConstants.CATALOG_SPEC):
            catalog_entities = Utility.load_json(DomainConstants.CATALOG_SPEC)
            if isinstance(catalog_entities, list):
                return catalog_entities
        return []


class Domain(object):

    def __init__(self, name: str, code: str, description: str, parent_domain: Tuple[str, None]):
        self.__name = name
        self.__code = code
        self.__description = description
        self.__parent_domain = parent_domain
        self.__sub_domains = []

    def add_sub_domain(self, sub_domain):
        if isinstance(sub_domain, Domain):
            self.__sub_domains.append(sub_domain)

    def to_dict(self) -> dict:
        sub_domains = [dom.to_dict() for dom in self.__sub_domains]
        result = {DomainConstants.NAME: self.__name,
                  DomainConstants.DESCRIPTION: self.__description}
        if self.__parent_domain:
            result[DomainConstants.PARENT_DOMAIN] = self.__parent_domain
        if sub_domains:
            result[DomainConstants.SUB_DOMAINS] = sub_domains
        return result

    def is_root(self) -> bool:
        return self.__parent_domain is None

    @property
    def name(self) -> str:
        return self.__name

    @property
    def code(self) -> str:
        return self.__code

    @property
    def description(self) -> str:
        return self.__description

    @property
    def sub_domains(self) -> list:  # list[Self]:
        return self.__sub_domains

    @property
    def parent_domain(self) -> Union[str, None]:
        if isinstance(self.__parent_domain, str):
            return ':'.join(self.__parent_domain.split(':')[2:])
        return None

    def __str__(self):
        return self.__code

    def __repr__(self):
        return f'Domain {self.__code}'


class DomainAssignment(object):
    def __init__(self, group_type__entity_type: str, from_dict: dict):
        self.__e_t = group_type__entity_type
        self.__d_a = from_dict

    def group_type__entity_type(self) -> str:
        return self.__e_t

    def data_domain_l1(self) -> str:
        return self.__d_a.get(DomainConstants.L1, '')

    def data_domain_l2(self) -> str:
        return self.__d_a.get(DomainConstants.L2, '')

    def data_domain(self) -> str:
        return self.data_domain_l2() or self.data_domain_l1()

    def consuming_domains(self) -> list[str]:
        return self.__d_a.get(DomainConstants.CONSUMED, [])

    @staticmethod
    def domain_hyperlink(domain_code: str, from_md: str) -> str:
        path = DomainDescriptions.sub_domain_path(domain_code)
        rel_path = pathlib.Path(Utility.get_relative_path(path, os.path.dirname(from_md))).as_posix()
        return Constants.ARROW_LINK.format(domain_code.replace('.', ' '), rel_path)

    def __str__(self):
        return f'{self.group_type__entity_type()}' \
               f';DataDom={self.data_domain()}' \
               f';ConsumedBy={",".join(self.consuming_domains())}'

    def __repr__(self):
        return f'DomainAssignment {self.group_type__entity_type()}'


class EntityDomainAssignments(object):
    DOMAIN_REGISTRY = os.path.join('_doc', '_Domain', 'Domains-and-datatypes-Registry.csv')
    __GT = 'group-type'
    __NM = 'EntityType'
    __ST = 'Status'
    __GC = 'Generated Comments'
    __MC = 'Manual Comments'
    __X1 = 'X1'
    __X2 = 'X2'
    __X3 = 'X3'
    __P = 'P'
    __C = 'C'
    __CU = 'Cu'
    __CONSUMED_UNI = 'ConsumedUniversally'
    __SEP = '; '
    __DUPLICATION = ' duplication: '
    __LINK = '**{}** &mdash; [{}]({})<br>_{}_{}'
    __BACK_TO_TOC = ['', '[Back to TOC](#TOC)', '', '---']

    def __init__(self):
        path = os.path.join(Constants.SCHEMA_ROOT, self.DOMAIN_REGISTRY)
        self.__path = path
        self.ok = os.path.isfile(self.__path)
        self.__extensions = []
        self.__assignments = {}
        self.__domain_assignments = {}
        self.__header = {}
        self.__columns = {}
        EntityDependencies.reset()
        self.__active_entities = EntityDependencies.list_active_entities()
        self.__active_entities_list = []
        for g_t in self.__active_entities:
            key = f'{g_t.get(EntityDependencies.ENTITY_GROUP, "")}' \
                  f'{Constants.SEPARATOR_UNESCAPED}{g_t.get(EntityDependencies.ENTITY_NAME, "")}'
            self.__active_entities_list.append(key)
        if self.ok:
            with open(self.__path, newline='', encoding='utf-8-sig') as csvfile:  # suppress byte order mark (BOM)
                csv_reader = csv.reader(csvfile)
                for row in csv_reader:
                    if not self.__header:
                        self.__set_header(row)
                    else:
                        self.__set_entity_row(row)

    def report_entity(self, domain: Domain, path: str) -> list[str]:
        gov_lines = self.__report_entities_governed_by(domain, path)
        use_lines = self.__report_entities_consumed_by(domain, path)
        if gov_lines:
            gov_lines = ['', f'## Types Governed by the "{domain.name}" Data Domain', '', *gov_lines,
                         *self.__BACK_TO_TOC]
        if use_lines:
            use_lines = ['', f'## Types Consumed by the "{domain.name}" Data Domain', '', *use_lines,
                         *self.__BACK_TO_TOC]
        return [*gov_lines, *use_lines] if gov_lines or use_lines else []

    def __report_entities_governed_by(self, domain, path):
        lines = []
        for da in self.__domain_assignments.values():
            if domain.code == da.data_domain():
                self.__add_entity_kind_description_report(da, path, lines)
        return lines

    def __report_entities_consumed_by(self, domain, path):
        lines = []
        for da in self.__domain_assignments.values():
            if domain.code in da.consuming_domains():
                self.__add_entity_kind_description_report(da, path, lines)
        return lines

    def __add_entity_kind_description_report(self, da, path, lines):
        if kind_path_dict := \
                EntityDependencies.get_latest_description_and_e_r_md_for_entity_key(
                    da.group_type__entity_type(),
                    os.path.dirname(path)):
            lines.extend(
                f'* {self.__LINK.format(da.group_type__entity_type(), kind, description_and_path.get(Constants.RELATIVE_PATH, ""), description_and_path.get(Constants.DESCRIPTION, ""), DdmsFootprintInventory.wks_covered_by_ddms_info(kind))}'
                for kind, description_and_path in kind_path_dict.items()
            )

    def augment_domain_assignment(self):
        p = f'{self.__path}.csv'
        self.__augment_entity_list()
        self.__remove_migrated_entities()
        self.save(p)

    def __set_header(self, row: list[str]):
        n = 0
        for i, cell in enumerate(row):
            self.__header[i] = cell.strip()
            self.__columns[cell.strip()] = i
            n = i
        for key in [self.__X1, self.__X2, self.__X3]:
            if key not in self.__columns:
                self.__columns[key] = n + 1
                n += 1

    def __set_entity_row(self, row: list[str]):
        extensions = {}
        gt = row[self.__columns[self.__GT]]
        et = row[self.__columns[self.__NM]]
        key = f'{gt}{Constants.SEPARATOR_UNESCAPED}{et}'
        record = {}
        for i, cell in enumerate(row):
            if c := cell.strip():
                if i not in [self.__columns[self.__GT], self.__columns[self.__NM],
                             self.__columns[self.__ST], self.__columns[self.__GC], self.__columns[self.__MC],
                             self.__columns[self.__X1], self.__columns[self.__X2], self.__columns[self.__X3]]:
                    domain = self.__header[i]
                    level = f'L{domain.count(".") + 1}'
                    self.__set_producer_consumer(c, domain, level, record)
                elif i == self.__columns[self.__MC]:
                    record[self.__MC] = c
                elif i == self.__columns[self.__X1]:
                    extensions[self.__X1] = c
                elif i == self.__columns[self.__X2]:
                    extensions[self.__X2] = c
                elif i == self.__columns[self.__X3]:
                    extensions[self.__X3] = c
        if extensions:
            self.__extensions.append(extensions)
        self.__check_uniformly_consumed(record)
        self.__assignments[key] = record
        self.__domain_assignments[key] = DomainAssignment(key, record)

    def domain_assignment(self, kind_or_group_type_entity_type: str) -> Union[DomainAssignment, None]:
        gt_et = kind_or_group_type_entity_type.split(':')[2] if ':' in kind_or_group_type_entity_type \
            else kind_or_group_type_entity_type
        return self.__domain_assignments.get(gt_et)

    def __set_producer_consumer(self, cell: str, domain: str, level: str, record: dict[str, str]):
        if cell == self.__P:
            if level in record:
                comments = record.get(self.__GC).split(self.__SEP) if self.__GC in record else []
                comments.append(f'Level {level}{self.__DUPLICATION}{record[level]}, {domain}')
                record[self.__GC] = self.__SEP.join(comments)
            else:
                record[level] = domain
        elif cell == self.__C:
            consumed = record.get(DomainConstants.CONSUMED, [])
            consumed.append(domain)
            record[DomainConstants.CONSUMED] = consumed
        elif cell == self.__CU:
            consumed = record.get(self.__CONSUMED_UNI, [])
            consumed.append(domain)
            record[self.__CONSUMED_UNI] = consumed

    def __check_uniformly_consumed(self, record: dict):
        consumed = record.get(DomainConstants.CONSUMED, [])
        for key, values in record.items():
            if key == self.__CONSUMED_UNI:
                for value in values:
                    for domain in self.__header.values():
                        if domain != value and domain.split('.')[0] == value and domain not in consumed:
                            consumed.append(domain)
        if consumed:
            record[DomainConstants.CONSUMED] = consumed

    def save(self, path):
        with open(path, 'w', newline='') as csv_file:
            writer = csv.writer(csv_file, delimiter=',',
                                quotechar='"', quoting=csv.QUOTE_MINIMAL)
            writer.writerow(self.__columns.keys())
            keys = sorted(self.__assignments.keys())
            i = 0
            for key in keys:
                if key in self.__active_entities_list:
                    record = self.__assignments[key]
                    row = self.__fill_a_row(i, key, record)
                    writer.writerow(row)
                    i += 1

    def __fill_a_row(self, n: int, key: str, record: dict[str, str]) -> list[str]:
        ok = False
        row = ['' for _ in range(len(self.__header))]
        if n < len(self.__extensions):
            extension = self.__extensions[n]
            for k, v in extension.items():
                row[self.__columns[k]] = v
        row[self.__columns[self.__GT]] = key.split(Constants.SEPARATOR_UNESCAPED)[0]
        row[self.__columns[self.__NM]] = key.split(Constants.SEPARATOR_UNESCAPED)[-1]
        for k, v in record.items():
            if v in self.__header.values():
                i = self.__columns[v]
                row[i] = self.__P
                ok = True
            elif k == DomainConstants.CONSUMED:
                for d in v:
                    if d in self.__header.values():
                        i = self.__columns[d]
                        row[i] = self.__C
            elif k == self.__CONSUMED_UNI:
                for d in v:
                    if d in self.__header.values():
                        i = self.__columns[d]
                        row[i] = self.__CU
            elif k in self.__header.values():
                i = self.__columns[k]
                row[i] = v
        if self.__GC in record:
            self.__reset_duplicates(record, row)
        else:
            row[self.__columns[self.__ST]] = 'Ok' if ok else '--'
        return row

    def __reset_duplicates(self, record, row: list[str]):
        g_comment = record[self.__GC]
        row[self.__columns[self.__GC]] = g_comment
        if m_comment := record.get(self.__MC):
            row[self.__columns[self.__MC]] = m_comment
        row[self.__columns[self.__ST]] = 'Err'
        for duplicate in g_comment.split(self.__SEP):
            for part in duplicate.split(self.__DUPLICATION)[-1].split(','):
                p = part.strip()
                if p in self.__header.values():
                    i = self.__columns[p]
                    row[i] = self.__P

    def __augment_entity_list(self):
        catalog_types = DomainConstants.load_catalog_types()
        EntityDependencies.reset()
        EntityDependencies()
        entities = []
        entities.extend(
            f'{g_t.get(EntityDependencies.ENTITY_GROUP, "")}'
            f'{Constants.SEPARATOR_UNESCAPED}{g_t.get(EntityDependencies.ENTITY_NAME, "")}'
            for g_t in self.__active_entities
        )
        for i, et in enumerate(entities):
            gt_to_process = (et.split(Constants.SEPARATOR_UNESCAPED)[0] in [Constants.MASTER_DATA_GROUP_TYPE,
                                                                            Constants.WPC_GROUP_TYPE]
                             or et in catalog_types)
            if i > 0 and gt_to_process and et not in self.__assignments:
                self.__assignments[et] = {}
                self.__domain_assignments[et] = DomainAssignment(et, {})

    def __remove_migrated_entities(self):
        n_da = {}
        for key, domain_assignment in self.__domain_assignments.items():
            if key in self.__active_entities_list:
                n_da[key] = domain_assignment
        self.__domain_assignments = n_da

    def report_entities_missing_domain_assignments(self) -> str:
        self.__augment_entity_list()
        missing = []
        for key, domain_assignment in self.__domain_assignments.items():
            if not domain_assignment.data_domain():
                missing.append(key)
        if missing:
            lbr = '\n'
            return f"Warning: Missing Domain Assignment in {self.DOMAIN_REGISTRY} for{lbr}{lbr.join(missing)}"
        return ''


class DomainDescriptions(object):
    __E_D_ASSIGNMENTS = EntityDomainAssignments()
    ROOT_REPORT = 'Domains.md'
    ROOT_PATH = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, ROOT_REPORT))
    DOMAIN_FOLDER = '_SubDomains'
    COLLAPSIBLE = '<details><summary>{}</summary>{}</details>'
    __TABLE_HDR = ['# OSDU Domains', '',
                   '| Domain Name | Description | Subdomains |',
                   '|-------------|-------------|------------|']
    NO_SUB_DOMAINS = 'No subdomains.'
    TOC_PRELUDE = ['<a name="TOC"></a>**Table of Contents**', '', '[[_TOC_]]', '']
    BACK_TO_DOMAIN_OVERVIEW = '* Back to [Domain overview](../Domains.md).'
    BACK_TO_GETTING_STARTED = ('* Back to [OSDU Forum Getting Started]'
                               '(https://osduforum.org/getting-started/osdu-data-definition-documentation).')

    def __init__(self):
        path = str(os.path.join(Constants.REFERENCE_VALUES_REPO, *Constants.MANIFESTS_FOLDER,
                                Constants.REFERENCE_DATA_GROUP_TYPE, 'FIXED', 'OsduDomain.1.json'))
        root_domains = []
        self.root_domains = []
        if not os.path.isfile(path):
            return  # silently give up
        records = Utility.load_json(path).get(Constants.MANIFEST_REF_DATA, [])
        domains = {}
        for record in records:
            rid = record.get(Constants.SYS_ID)
            if data := record.get(Constants.SYS_DATA):
                parent_id = data.get('ParentID')
                name = data.get(DomainConstants.NAME)
                code = data.get(DomainConstants.CODE)
                description = data.get(DomainConstants.DESCRIPTION)
                parent_id = parent_id[:-1] if parent_id else parent_id  # strip trailing :
                domain = Domain(name, code, description, parent_id)
                domains[rid] = domain
                if parent_id:
                    if pd := domains.get(parent_id):
                        pd.add_sub_domain(domain)
                else:
                    root_domains.append(domain)
        self.root_domains = root_domains
        DomainDescriptions.__E_D_ASSIGNMENTS = EntityDomainAssignments()

    def report(self):
        lines = []
        lines.extend(self.__TABLE_HDR)
        self.__loop_over_subdomains(self.root_domains,
                                    str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER)), lines)
        lines.extend(['', '---', '', DomainDescriptions.BACK_TO_GETTING_STARTED])
        path = os.path.join(self.ROOT_PATH)
        Utility.save_md(lines, path)

    @staticmethod
    def __loop_over_subdomains(domains: list[Domain], path: str, lines: list[str]) -> bool:
        sub_domain_found = False
        for domain in domains:
            DomainDescriptions.__report_sub_domain(domain)
            dom_path = DomainDescriptions.sub_domain_path(domain.code)
            rel_path = pathlib.Path(Utility.get_relative_path(dom_path, path)).as_posix()
            cells = [f'[{domain.name}]({rel_path})', domain.description.replace('\n', '<br>')]
            cell = DomainDescriptions.__sub_domains_to_cell(domain, path)
            if cell != DomainDescriptions.NO_SUB_DOMAINS:
                cells.append(cell)
                sub_domain_found = True
            lines.append(f'| {" | ".join(cells)} |')
        return sub_domain_found

    @staticmethod
    def __report_sub_domain(domain: Domain):
        details = False
        if domain.sub_domains:
            lines = [f'# Domain {domain.name}', '']
            path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, DomainDescriptions.DOMAIN_FOLDER))
            table = []
            if DomainDescriptions.__loop_over_subdomains(domain.sub_domains, path, table):
                with_sub_domains = ['| Subdomain Name | Description | Subdomains |',
                                    '|----------------|-------------|------------|']
                lines.extend(with_sub_domains)
            else:
                without_sub_domains = ['| Subdomain Name | Description |',
                                       '|----------------|-------------|']
                lines.extend(without_sub_domains)
            lines.extend(table)
            lines.append('')
        else:
            details = True
            lines = [*DomainDescriptions.TOC_PRELUDE,
                     f'# Subdomain "{domain.name}"', '', f'**Description:** {domain.description}']
        if parent_domain := domain.parent_domain:
            lines.extend(['', f'* This subdomain belongs to the parent [{parent_domain}](Domain-{parent_domain}.md).'])
        lines.append(DomainDescriptions.BACK_TO_DOMAIN_OVERVIEW)
        lines.append(DomainDescriptions.BACK_TO_GETTING_STARTED)
        path = DomainDescriptions.sub_domain_path(domain.code)
        if details:
            if er_lines := DomainDescriptions.__E_D_ASSIGNMENTS.report_entity(domain, path):
                lines.extend(er_lines)
            else:
                lines.extend(['', f'No specific types are defined for {domain.name} just yet.'])

        Utility.save_md(lines, path)

    @staticmethod
    def sub_domain_path(code: str) -> str:
        return str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, DomainDescriptions.DOMAIN_FOLDER,
                                f'Domain-{code}.md'))

    @staticmethod
    def __sub_domains_to_cell(domain: Domain, path: str) -> str:
        if not domain.sub_domains:
            return DomainDescriptions.NO_SUB_DOMAINS
        sds = []
        for sd in domain.sub_domains:
            target_path = DomainDescriptions.sub_domain_path(sd.code)
            rel_path = pathlib.Path(Utility.get_relative_path(target_path, path)).as_posix()
            sds.append(f'<li>[{sd.name}]({rel_path})</li>')
        ul = f'<ul>{"".join(sds)}</ul>'
        return DomainDescriptions.COLLAPSIBLE.format(f'Subdomains for {domain.name}', ul)


if __name__ == '__main__':
    eda = EntityDomainAssignments()
    eda.augment_domain_assignment()
    DomainDescriptions().report()
