import os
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


if __name__ == '__main__':
    DomainDescriptions().report()
