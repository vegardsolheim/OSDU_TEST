import os
import csv
from typing import Tuple
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class Domain(object):
    NAME = 'Name'
    CODE = 'Code'
    DESCRIPTION = 'Description'
    PARENT_DOMAIN = 'ParentDomain'
    SUB_DOMAINS = 'SubDomains'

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
        result = {self.NAME: self.__name,
                  self.DESCRIPTION: self.__description}
        if self.__parent_domain:
            result[self.PARENT_DOMAIN] = self.__parent_domain
        if sub_domains:
            result[self.SUB_DOMAINS] = sub_domains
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
    def sub_domains(self) -> list:
        return self.__sub_domains


class DomainDescriptions(object):
    ROOT_REPORT = 'Domains.md'
    ROOT_PATH = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, ROOT_REPORT)
    DOMAIN_FOLDER = '_SubDomains'
    COLLAPSIBLE = '<details><summary>{}</summary>{}</details>'

    def __init__(self):
        path = os.path.join(Constants.REFERENCE_VALUES_REPO, *Constants.MANIFESTS_FOLDER,
                            Constants.REFERENCE_DATA_GROUP_TYPE, 'FIXED', 'OsduDomain.1.0.0.json')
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
                name = data.get(Domain.NAME)
                code = data.get(Domain.CODE)
                description = data.get(Domain.DESCRIPTION)
                parent_id = parent_id[:-1] if parent_id else parent_id  # strip trailing :
                domain = Domain(name, code, description, parent_id)
                domains[rid] = domain
                if parent_id:
                    if pd := domains.get(parent_id):
                        pd.add_sub_domain(domain)
                else:
                    root_domains.append(domain)
        self.root_domains = root_domains

    def report(self):
        lines = ['# OSDU Domains', '',
                 '| Domain Name | Description | Sub Domains |',
                 '|-------------|-------------|-------------|']
        self.__loop_over_subdomains(self.root_domains, os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER), lines)
        path = os.path.join(self.ROOT_PATH)
        Utility.save_md(lines, path)
        if self.root_domains:
            lines = ['# OSDU Domains', '',
                     '| Domain Name | Description | Sub Domains |',
                     '|-------------|-------------|-------------|']
            self.__loop_over_subdomains(self.root_domains, os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER), lines)
            path = os.path.join(self.ROOT_PATH)
            Utility.save_md(lines, path)

    @staticmethod
    def __loop_over_subdomains(domains: list[Domain], path: str, lines: list[str]):
        for domain in domains:
            DomainDescriptions.__report_sub_domain(domain)
            dom_path = DomainDescriptions.__sub_domain_path(domain.code)
            rel_path = Utility.get_relative_path(dom_path, path)
            cells = [f'[{domain.name}]({rel_path})', domain.description.replace('\n', '<br>')]
            cell = DomainDescriptions.__sub_domains_to_cell(domain, path)
            cells.append(cell)
            lines.append(f'| {" | ".join(cells)} |')

    @staticmethod
    def __report_sub_domain(domain: Domain):
        if domain.sub_domains:
            lines = [f'# Sub Domain {domain.name}', '',
                     '| Subdomain Name | Description | Sub Domains |',
                     '|----------------|-------------|-------------|']
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, DomainDescriptions.DOMAIN_FOLDER)
            DomainDescriptions.__loop_over_subdomains(domain.sub_domains, path, lines)
        else:
            lines = [f'# Sub Domain {domain.name}', '', f'**Description:** {domain.description}']
        lines.extend(['', 'Details to follow.'])
        path = DomainDescriptions.__sub_domain_path(domain.code)
        Utility.save_md(lines, path)

    @staticmethod
    def __sub_domain_path(code: str) -> str:
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, DomainDescriptions.DOMAIN_FOLDER,
                            f'Domain-{code}.md')

    @staticmethod
    def __sub_domains_to_cell(domain: Domain, path: str) -> str:
        if not domain.sub_domains:
            return 'No subdomains.'
        sds = []
        for sd in domain.sub_domains:
            target_path = DomainDescriptions.__sub_domain_path(sd.code)
            rel_path = Utility.get_relative_path(target_path, path)
            sds.append(f'<li>[{sd.name}]({rel_path})</li>')
        ul = f'<ul>{"".join(sds)}</ul>'
        return DomainDescriptions.COLLAPSIBLE.format(f'Sub Domains for {domain.name}', ul)



class EntityDomainAssignments(object):
    __GT = 'group-type'
    __ET = 'EntityType'
    __ST = 'Status'
    __CM = 'Comments'
    __P = 'P'
    __C = 'C'
    __CU = 'Cu'
    __CONSUMED = 'Consumed'
    __CONSUMED_UNI = 'ConsumedUniversally'
    __SEP = '; '
    __DUPLICATION = ' duplication: '

    def __init__(self):
        path = os.path.join(Constants.SCHEMA_ROOT, '_doc', '_Domain', 'Domains-and-datatypes-Registry.csv')
        self.__path = path
        self.ok = os.path.isfile(self.__path)
        self.__assignments = {}
        self.__header = {}
        self.__columns = {}
        if self.ok:
            with open(self.__path, newline='', encoding=Constants.UTF8) as csvfile:
                csv_reader = csv.reader(csvfile)
                for row in csv_reader:
                    if not self.__header:
                        self.__set_header(row)
                    else:
                        self.__set_entity_row(row)
        p = f'{self.__path}.csv'
        self.__augment_entity_list()
        self.save(p)

    def __set_header(self, row: list[str]):
        for i, cell in enumerate(row):
            self.__header[i] = cell.strip()
            self.__columns[cell.strip()] = i

    def __set_entity_row(self, row: list[str]):
        gt = row[self.__columns[self.__GT]]
        et = row[self.__columns[self.__ET]]
        key = f'{gt}{Constants.SEPARATOR_UNESCAPED}{et}'
        record = {}
        for i, cell in enumerate(row):
            c = cell.strip()
            if c and i not in [self.__columns[self.__GT], self.__columns[self.__ET],
                               self.__columns[self.__ST], self.__columns[self.__CM]]:
                domain = self.__header[i]
                level = f'L{domain.count(".") + 1}'
                self.__set_producer_consumer(c, domain, level, record)
        self.__assignments[key] = record

    def __set_producer_consumer(self, cell: str, domain: str, level: str, record: dict[str]):
        if cell == self.__P:
            if level in record:
                comments = record.get(self.__CM).split(self.__SEP) if self.__CM in record else []
                comments.append(f'Level {level}{self.__DUPLICATION}{record[level]}, {domain}')
                record[self.__CM] =  self.__SEP.join(comments)
            else:
                record[level] = domain
        elif cell == self.__C:
            consumed = record.get(self.__CONSUMED, [])
            consumed.append(domain)
            record[self.__CONSUMED] = consumed
        elif cell == self.__CU:
            consumed = record.get(self.__CONSUMED_UNI, [])
            consumed.append(domain)
            record[self.__CONSUMED_UNI] = consumed

    def save(self, path):
        with open(path, 'w', newline='') as csv_file:
            writer = csv.writer(csv_file, delimiter=',',
                                quotechar='"', quoting=csv.QUOTE_MINIMAL)
            writer.writerow(self.__columns.keys())
            keys = sorted(self.__assignments.keys()) #, key=str.casefold)
            for key in keys:
                record = self.__assignments[key]
                row = self.__fill_a_row(key, record)
                writer.writerow(row)

    def __fill_a_row(self, key: str, record: dict[str, str]) -> list[str]:
        ok = False
        row = ['' for _ in range(len(self.__header))]
        row[self.__columns[self.__GT]] = key.split(Constants.SEPARATOR_UNESCAPED)[0]
        row[self.__columns[self.__ET]] = key.split(Constants.SEPARATOR_UNESCAPED)[-1]
        for k, v in record.items():
            if v in self.__header.values():
                i = self.__columns[v]
                row[i] = self.__P
                ok = True
            elif k == self.__CONSUMED:
                for d in v:
                    if d in self.__header.values():
                        i = self.__columns[d]
                        row[i] = self.__C
            elif k == self.__CONSUMED_UNI:
                for d in v:
                    if d in self.__header.values():
                        i = self.__columns[d]
                        row[i] = self.__CU
        if self.__CM in record:
            self.__reset_duplicates(record, row)
        else:
            row[self.__columns[self.__ST]] = 'Ok' if ok else '--'
        return row

    def __reset_duplicates(self, record, row: list[str]):
        comment = record[self.__CM]
        row[self.__columns[self.__CM]] = comment
        row[self.__columns[self.__ST]] = 'Err'
        for duplicate in comment.split(self.__SEP):
            for part in duplicate.split(self.__DUPLICATION)[-1].split(','):
                p = part.strip()
                if p in self.__header.values():
                    i = self.__columns[p]
                    row[i] = self.__P

    def __augment_entity_list(self):
        path = os.path.join(os.path.dirname(self.__path), 'Entities.csv')
        with open(path, newline='', encoding=Constants.UTF8) as csvfile:
            csv_reader = csv.reader(csvfile)
            for i, row in enumerate(csv_reader):
                if i > 0:
                    et = f'{row[0]}{Constants.SEPARATOR_UNESCAPED}{row[1]}'
                    if et not in self.__assignments:
                        self.__assignments[et] = {}


if __name__ == '__main__':
    eda = EntityDomainAssignments()
    DomainDescriptions().report()
