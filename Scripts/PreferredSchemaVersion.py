import os
import openpyxl
import warnings
from openpyxl.styles import Alignment

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.EntityDependencies import EntityDependencies
from Scripts.ManifestGenerator import ManifestGenerator, ReferenceCatalogs, RvConstants


class PreferredSchemaVersion(object):
    PREFERRED_SCHEMA_VERSION = 'PreferredSchemaVersion.1'
    PREFERRED_SCHEMA_VERSION_MANIFEST = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                                         *Constants.MANIFESTS_FOLDER,
                                                         Constants.REFERENCE_DATA_GROUP_TYPE,
                                                         'LOCAL', f'{PREFERRED_SCHEMA_VERSION}.json'))
    PREFERRED_SCHEMA_VERSION_WORKBOOK = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                                         RvConstants.AUTHORING, f'{PREFERRED_SCHEMA_VERSION}.xlsx'))

    COLUMNS = ['Name', 'Description', 'Code',
               EntityDependencies.MIN_KIND_VER, EntityDependencies.MAX_KIND_VER, EntityDependencies.PRF_KIND_VER,
               EntityDependencies.PREFERRED_MAJOR]

    def __init__(self, write=True):
        self.__header_row = -1
        self.__header_lut = {}
        self.__sheet = None
        self.__alignment = Alignment(wrap_text=True, vertical='top')
        self.__wb_path = PreferredSchemaVersion.PREFERRED_SCHEMA_VERSION_WORKBOOK
        self.__wb = None
        self.__update_required = False
        EntityDependencies.reset()
        defaults = EntityDependencies.preferred_schema_version_defaults()
        previous_records = (
            ReferenceCatalogs.load_manifest_records(PreferredSchemaVersion.PREFERRED_SCHEMA_VERSION_MANIFEST))
        lut = {}
        for i, record in enumerate(previous_records):
            code = record.get(Constants.SYS_DATA, {}).get('Code')
            lut[code] = i
        write_it = True
        for code, prp in defaults.items():
            if code in lut:
                write_it = not self.__are_record_and_default_identical(previous_records[lut[code]], prp)
            else:
                write_it = True
            if write_it:
                break
        self.__update_required = write_it
        read_it = self.__read()
        if write_it and read_it:
            self.__populate(defaults)
            if write:
                self.__wb_save()
        elif write_it and not read_it:
            Logger.error_abort(f'Error: Problems reading {self.__wb_path}, workbook not updated.')
        else:
            Logger.log_error_or_warning(f'No update to {self.__wb_path} required.')

    @property
    def update_required(self) -> bool:
        return self.__update_required

    def __are_record_and_default_identical(self, record: dict, default: dict) -> bool:
        for test in self.COLUMNS:
            rv = record.get(Constants.SYS_DATA, {}).get(test)
            dv = default.get(test)
            if (rv is not None and dv is not None) and rv == dv:
                continue
            return False
        return True

    def __read(self) -> bool:
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        if os.path.isfile(self.__wb_path):
            self.__wb = openpyxl.load_workbook(filename=self.__wb_path, data_only=True)
            return self.__read_header()
        return self.__wb is not None

    def __read_header(self) -> bool:
        must_find = {}
        for c in PreferredSchemaVersion.COLUMNS:
            must_find[c] = False
        sheet = None
        for sheet in self.__wb.sheetnames:
            if sheet.startswith(self.__wb_path.split('.')[0]):
                break
        self.__sheet = self.__wb[sheet]
        for row in self.__wb[sheet]:
            for cell in row:
                column_name = str(cell.value)
                if column_name in must_find:
                    must_find[column_name] = True
                    self.__header_row = cell.row
            if self.__header_row != -1:
                all_there = True
                for value in must_find.values():
                    all_there = all_there and value
                if not all_there:
                    print('Having trouble finding the headers.')
                    return False
            for cell in row:
                self.__header_lut[cell.column] = str(cell.value)
                self.__header_lut[str(cell.value)] = cell.column
        return self.__header_row != -1

    def __populate(self, defaults: dict[dict]):
        keys = list(sorted(defaults.keys(), key=str.casefold))
        row = self.__header_row
        for key in keys:
            default = defaults[key]
            row += 1
            for k, v in default.items():
                col = self.__header_lut[k]
                cell = self.__sheet.cell(row, col, v)
                cell.alignment = self.__alignment
                self.__sheet.column_dimensions[cell.column_letter].width = 50.0

    def __wb_save(self):
        if self.__wb is not None:
            try:
                self.__wb.save(self.__wb_path)
                Logger.log_error_or_warning(f'Updated {self.__wb_path}\n'
                                            f'Please run "Reference Values" manifest regeneration.')
            except PermissionError:
                Logger.log_error_or_warning(f'Error: no permission to write {self.__wb_path} - file opened in Excel?')
