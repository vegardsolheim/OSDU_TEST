import logging
import os, sys
from datetime import datetime
import requests
import json
import joblib
import argparse
import pandas as pd
import sys

# This program must run in the Publisher folder, one up from the Generator.
# For publishing it requires a file with CRS and/or CT manifests (intially output by EpsgManifestGenerator, then combined with OsduSchemaComposer).
# For delete first use -check. This will create file records.csv in a folder 'Records'.
# Next, running it without -check will perform the delete of specified records in that file.

# Don't know why path needs to be appended like this but it works (it seems to import Constants file):
sys.path.append('../')

from EpsgManifestGenerator import EpsgManifestGenerator, Constants


class CrsObject:
    def __init__(self, kind, id, name, revision_date):
        self.kind = kind
        self.id = id
        self.name = name
        self.revision_date = revision_date


class EpsgManifestPublisher(object):
    CSV_FOLDER = './Records'
    CSV_FILE = './Records/records.csv'
    SRN_NAMESPACE_PREFIX = '{{NAMESPACE}}'
    SCHEMA_AUTHORITY_SOURCE = 'osdu:wks'
    DATA_OWNERS_GROUP = '{{DATA_OWNERS_GROUP}}'
    DATA_VIEWERS_GROUP = '{{DATA_VIEWERS_GROUP}}'
    ISO_3166_ALPHA_2_CODE = '{{ISO_3166_ALPHA_2_CODE}}'
    LEGAL_TAG = '{{LEGAL_TAG}}'
    TAGS_TO_SWAP = [SRN_NAMESPACE_PREFIX, DATA_OWNERS_GROUP,
                    DATA_VIEWERS_GROUP, ISO_3166_ALPHA_2_CODE, LEGAL_TAG]

    def __init__(self):

        # Parse command line arguments input
        parser = argparse.ArgumentParser(
            description="Publish CRS and/or CT manifests to an OSDU instance, or delete CRS or CT "
                        "reference data from the instance. "
                        "This program must be run in the EpsgManifestPublisher folder. "
                        "For the publish option, it takes as input a JSON file with a list of CRS and/or CT manifests "
                        "(as initially output by the EpsgManifestGenerator, and then combined in a single file with referential integrity by OsduSchemaComposer). "
                        "The Publisher compares the Revision Date in the given Manifest against that in the OSDU instance for "
                        "the record. "
                        "If the date is newer or the record does not yet exist in OSDU then it will be published using "
                        "the standard airflow workflow. If the Revision Date is the same or older it will not create a new version of the record (unless force_publish is specified). "
                        "For the delete option, a file ./Records/records.csv is required as input with a list of record ids "
                        "to be removed from the OSDU instance. "
                        "This records.csv file can be generated with the -check option. "
                        "This program requires some OSDU parameters such as acl control. These are defaulted but can be overwritten by environment "
                        "variables and command line arguments.")
        parser.add_argument('-url', type=str, required=True,
                            help='base url for the OSDU instance, for example https://prod.osdu.operator.com',
                            default=None)
        parser.add_argument('-token', type=str, required=True,
                            help="authentication token for the OSDU service using a client ID and client secret.",
                            default=None)
        parser.add_argument('-operation', type=str, choices=['publish', 'force_publish', 'delete'], required=True,
                            help="if 'publish' then read input_manifests_file and publish new or updated manifests using airflow. "
                                 "if 'force_publish', then no check will be done whether Manifest is updated. "
                                 "if 'delete', the record id is read from file './Records/records.csv' for rows marked with 'delete'. "
                                 "Use the -check option to create the records file in an initial run (showing all records in the OSDU instance).",
                            default=None)
        parser.add_argument('-input_manifest_file', type=str, metavar='input_file',
                            help="JSON file with a list of CRS and/or CT manifests to be published. "
                                 "This file should have referential integrity, as created by the OsduSchemaComposer, but direct output of EpsgManifestGenerator can be input as well. "
                                 "However, if the input file has dependencies that are out of order, e.g., a BoundCRS referencing a CT record, while that record occurs later in the list and "
                                 "does not exist (yet) in the OSDU instance, then such record will not be published. "
                                 "This file is only used for publish option, and not for delete which checks only the records in the OSDU instance. "
                                 "By default the file path is set to the CRS_CT.json default output location from OsduSchemaComposer, "
                                 "relative to the Publisher folder this script is normally run in. "
                                 "(default: %(default)s).",
                            default='..\..\..\Manifests\\reference-data\LOCAL\CRS_CT.json')
        parser.add_argument('-publish_invalid', action='store_true',
                            help="for operation 'publish' or 'force_publish'. "
                                 "By default invalid (deprecated) entities in the input Manifests will not be published to OSDU, "
                                 "unless this option is specified. Invalid (deprecated) records in OSDU are indicated by "
                                 "data.InactiveIndicator=True.")
        parser.add_argument('-check', action='store_true',
                            help="if specified then no commands are executed that change data in OSDU. This argument "
                                 "shows what data would be deleted or published by writing the "
                                 "record ids to file './Records/records.csv'. "
                                 "To delete records from the osdu instance, first run EpsgManifestPublisher with arguments `-operation delete -check`. "
                                 "Then inspect the records file and ensure that all records to be deleted are marked with 'delete' in the csv file. "
                                 "Then run EpsgManifestPublisher omitting the -check option to actually delete the identified records from the OSDU instance. "
                                 "If -check is specified in combination with -operation publish then the Action indicated is None for records that have a newer or equal RevisionDate in OSDU, "
                                 "Create for those that do not exist in OSDU or are older, and delete for records in OSDU but not in the input manifest file.")
        parser.add_argument('-SRN_NAMESPACE', type=str, metavar='partion_id',
                            help="mandatory for operation publish. "
                                 "Defaults to 'osdu' unless environment variable SRN_NAMESPACE is defined ('NAMESPACE' in the input Manifests). "
                                 "(default: %(default)s).",
                            default='osdu' if (q := os.getenv('SRN_NAMESPACE')) is None else q)
        parser.add_argument('-DATA_OWNERS_GROUP', type=str, metavar='acl_group',
                            help="mandatory for operation publish. "
                                 "Defaults to 'data.rdm.owners@osdu.operator.com' unless environment variable DATA_OWNERS_GROUP is defined. "
                                 "(default: %(default)s).",
                            default='data.rdm.owners@osdu.operator.com' if (q := os.getenv(
                                'DATA_OWNERS_GROUP')) is None else q)
        parser.add_argument('-DATA_VIEWERS_GROUP', type=str, metavar='acl_group',
                            help="mandatory for operation publish. "
                                 "Defaults to 'data.default.viewers@osdu.operator.com' unless environment variable DATA_VIEWERS_GROUP is defined. "
                                 "(default: %(default)s).",
                            default='data.default.viewers@osdu.operator.com' if (q := os.getenv(
                                'DATA_VIEWERS_GROUP')) is None else q)
        parser.add_argument('-LEGAL_TAG', type=str, metavar='LegalTag',
                            help="mandatory for operation publish. "
                                 "Defaults to 'osdu-ReferenceData' unless environment variable LEGAL_TAG is defined. "
                                 "(default: %(default)s).",
                            default='osdu-ReferenceData' if (q := os.getenv('LEGAL_TAG')) is None else q)
        parser.add_argument('-ISO_3166_ALPHA_2_CODE', type=str, metavar='Alpha2Code',
                            help="mandatory for operation publish. "
                                 "Defaults to 'US' unless environment variable ISO_3166_ALPHA_2_CODE is defined. "
                                 "(default: %(default)s).",
                            default='US' if (q := os.getenv('ISO_3166_ALPHA_2_CODE')) is None else q)

        # Check input
        arguments = parser.parse_args()
        self.url = arguments.url
        self.token = arguments.token
        self.operation = arguments.operation
        self.publish_invalid = arguments.publish_invalid
        self.check = arguments.check
        self.srn_namespace = arguments.SRN_NAMESPACE
        self.data_owner_group = arguments.DATA_OWNERS_GROUP
        self.data_viewer_group = arguments.DATA_VIEWERS_GROUP
        self.legal_tag = arguments.LEGAL_TAG
        self.iso_code = arguments.ISO_3166_ALPHA_2_CODE
        self.input_manifest_file = arguments.input_manifest_file
        SRN_NAMESPACE_PREFIX_VALUE = self.srn_namespace
        DATA_OWNERS_GROUP_VALUE = self.data_owner_group
        DATA_VIEWERS_GROUP_VALUE = self.data_viewer_group
        ISO_3166_ALPHA_2_CODE_VALUE = self.ISO_3166_ALPHA_2_CODE
        LEGAL_TAG_VALUE = self.legal_tag
        self.VALUES_FOR_TAGS = [SRN_NAMESPACE_PREFIX_VALUE, DATA_OWNERS_GROUP_VALUE,
                                DATA_VIEWERS_GROUP_VALUE, ISO_3166_ALPHA_2_CODE_VALUE, LEGAL_TAG_VALUE]

        # Following would need updating if schema version is upped (but no point in making it an input argument):
        self.crs_ct_publish = ["osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0",
                               "osdu:wks:reference-data--CoordinateTransformation:1.1.0"]
        self.crs_ct_delete = ["osdu:wks:reference-data--CoordinateReferenceSystem:*",
                              "osdu:wks:reference-data--CoordinateTransformation:*"]

        # Start of main program
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        logging.info('Start EpsgManifestPublisher.')
        logging.info('OSDU URL:        ' + self.url)
        logging.info('Operation:       ' + self.operation)
        logging.info('Check option:    ' + str(self.check))

        # Publish or delete
        if self.operation == 'publish' or self.operation == 'force_publish':
            logging.info('Publish_invalid: ' + str(self.publish_invalid))
            logging.info('Input file:      ' + self.input_manifest_file)
            self.read_manifest(self)
        elif self.operation == 'delete':
            logging.info('Input file (not used for delete): ' + self.input_manifest_file)
            self.delete_manifest_in_parallel(self)
        else:
            logging.error('Exiting. Invalid option for -operation.')
            exit()
        logging.info('End EpsgManifestPublisher.')

    @staticmethod
    def get_kind_value(self):
        if self.operation == 'delete':
            self.kind = self.crs_ct_delete
            self.print_msg = 'Total number of records (any schema version): '
        else:
            self.kind = self.crs_ct_publish
            self.print_msg = 'Total number of records with schema version 1.1.0: '

    @staticmethod
    def get_ct_crs_from_osdu(self):
        logging.info('\n')
        logging.info('Making call to OSDU Search Service to get all CRS and CT records.')
        logging.info('RevisionDate is used to compare. Expected format: 2016-12-15T00:00:00+00:00')
        # Use query with cursor to get all records without duplicates (bug in query with offset).
        url = self.url + '{}'.format('/api/search/v2/query_with_cursor')
        self.get_kind_value(self)
        payload = json.dumps({
            "kind": self.kind,
            "limit": 99999,
            "returnedFields": ["kind", "id", "data.RevisionDate", "data.Name"]
        })

        headers = {
            'Content-Type': 'application/json',
            'data-partition-id': self.srn_namespace,
            'Authorization': '{} {}'.format('Bearer', self.token)

        }
        crs_ct_dict = [{}]
        try:
            response = requests.request("POST", url, headers=headers, data=payload, verify=False)
            if response.status_code == 401:
                logging.error('Invalid token/token expired')
                exit()
            elif response.status_code == 200:
                response_obj = json.loads(response.text)
                crs_ct_dict = response_obj['results']
                cursor_value = response_obj['cursor']
                result_count = len(crs_ct_dict)
                total_count = response_obj['totalCount']
                logging.info(self.print_msg + ' ' + str(total_count))
                # OSDU Search service only returns 1000 records max. Hence iterate until all records are retrieved.
                # Note that the while loop is potentially error prone if the totalCount is not aligned with the query
                # e.g., if the total includes invalid hidden records never returned.
                # it would be better to break this while loop when result_count does not increment anymore
                while result_count < total_count and result_count != 99999:
                    payload = json.dumps({
                        "kind": self.kind,
                        "cursor": cursor_value,
                        "limit": 99999 - result_count,
                        "returnedFields": [
                            "kind",
                            "id",
                            "data.RevisionDate",
                            "data.Name"
                        ]
                    })
                    response = requests.request("POST", url, headers=headers, data=payload, verify=False)
                    if response.status_code == 200:
                        response_obj = json.loads(response.text)
                        cursor_value2 = response_obj['cursor']
                        logging.info(cursor_value + ' ' + cursor_value2)
                        if cursor_value != cursor_value2:
                            logging.error("Cursor Value not matched")
                            exit()
                        crs_ct_dict2 = response_obj['results']
                        crs_ct_dict.extend(crs_ct_dict2)
                        result_count = len(crs_ct_dict)
                    elif response.status_code == 429:
                        logging.error('Error on request {}: {}.'.format(url, str(response.text)))
                        sys.exit()
                    else:
                        logging.error('Error on request {}: {}.'.format(url, str(response.text)))
            return crs_ct_dict
        except requests.exceptions.RequestException as err:
            logging.error('Error on request {}: {}.'.format(url, str(err)))
        except json.decoder.JSONDecodeError as err:
            logging.error('Error decoding JSON {}: {}.'.format(url, str(err)))

    @staticmethod
    def read_manifest(self):
        try:
            list_from_ManifestInputFile = []
            osdu_crs_ct_obj = self.get_ct_crs_from_osdu(self)
            if os.path.exists(self.input_manifest_file):
                logging.info('Reading input manifests: ' + self.input_manifest_file)
                with open(os.path.join(self.input_manifest_file), "r", encoding='UTF8') as text_file:
                    object_from_ManifestInputFile = json.load(text_file)
                    list_from_ManifestInputFile = object_from_ManifestInputFile['ReferenceData']
                    list_from_ManifestInputFile = EpsgManifestPublisher.__swap_placeholders(self,
                                                                                            list_from_ManifestInputFile)
            else:
                logging.error("Exiting. Input_manifests not found: " + self.input_manifest_file)
                exit()
        except Exception as e:
            logging.error(e)
            exit()

        deltas = []
        array_dict = [{}]
        if self.operation == 'force_publish':
            self.publish_crs_ct_data_osdu(self, list_from_ManifestInputFile)
            logging.info('End EpsgManifestPublisher.')
            exit()
        logging.info('Comparing Input Manifest record_id and Revision Date with the data in OSDU.')
        id_list = []
        for id_dict in osdu_crs_ct_obj:
            id_list.append(id_dict['id'])

        # By default only publish valid records, unless overwritten by publish_invalid
        # This is buggy in itself because it assumes if InactiveIndactor is in the manifest it is never False.
        for manifest_from_EpsgManifestGenerator in list_from_ManifestInputFile:
            if 'InactiveIndicator' not in manifest_from_EpsgManifestGenerator['data']:
                array_dict, deltas = self.compare_and_prepare_deltas(manifest_from_EpsgManifestGenerator, id_list,
                                                                     osdu_crs_ct_obj,
                                                                     array_dict,
                                                                     deltas)
            elif 'InactiveIndicator' in manifest_from_EpsgManifestGenerator['data'] and self.publish_invalid == "True":
                logging.info('InactiveIndicator present for ' + str(manifest_from_EpsgManifestGenerator['id']))
                array_dict, deltas = self.compare_and_prepare_deltas(manifest_from_EpsgManifestGenerator, id_list,
                                                                     osdu_crs_ct_obj,
                                                                     array_dict,
                                                                     deltas)
        final_array_dict = self.add_osdu_data_to_excel(list_from_ManifestInputFile, osdu_crs_ct_obj, array_dict)
        if self.check:
            self.write_deltas_to_csv_file(self, final_array_dict)
        else:
            self.publish_crs_ct_data_osdu(self, deltas)

    ### Substitute variables in input file
    @staticmethod
    def __swap_placeholders(self, records: list) -> list:
        logging.info('Replacing variables in the input file with values.')
        serialized = json.dumps(records, indent=0)
        for idx, tag in enumerate(EpsgManifestPublisher.TAGS_TO_SWAP):
            swap = self.VALUES_FOR_TAGS[idx]
            if tag != swap:
                serialized = serialized.replace(tag, swap)
        # print("printing serialized", str(serialized)) #debug
        return json.loads(serialized)

    @staticmethod
    def add_osdu_data_to_excel(list_from_ManifestInputFile, osdu_crs_ct_obj, array_dict):
        manifest_from_EpsgManifestGenerator_id_list = []
        osdu_crs_list = []
        for crs_dict in osdu_crs_ct_obj:
            try:
                osdu_crs_list.append(
                    CrsObject(crs_dict['kind'], crs_dict['id'], crs_dict['data']['Name'],
                              crs_dict['data']['RevisionDate']))
            except:
                osdu_crs_list.append(
                    CrsObject(crs_dict['kind'], crs_dict['id'], 'OSDU record has no Name',
                              'OSDU record has no RevisionDate'))
        for manifest in list_from_ManifestInputFile:
            manifest_from_EpsgManifestGenerator_id_list.append(manifest['id'])
        # By default set action to "delete" if manifest is not in input list so that they can be removed easily to sync, followed by a force_publish workflow.
        for osdu_crs in osdu_crs_list:
            if osdu_crs.id not in manifest_from_EpsgManifestGenerator_id_list:
                try:
                    osdu_date = datetime.strptime(osdu_crs.revision_date.split('+')[0], '%Y-%m-%dT%H:%M:%S').date()
                except:
                    osdu_date = '1970-01-01T00:00:00'
                    osdu_date = datetime.strptime(osdu_date, '%Y-%m-%dT%H:%M:%S').date()
                array_dict.append(
                    {'Record_Id': osdu_crs.id,
                     'Action': 'delete',
                     'Name_In_Input_Manifest': '',
                     'Name_In_OSDU': osdu_crs.name,
                     'RevisionDate_In_Input_Manifest': '',
                     'RevisionDate_In_OSDU': osdu_date,
                     'Kind': osdu_crs.kind
                     })
        return array_dict

    @staticmethod
    def compare_and_prepare_deltas(manifest_from_EpsgManifestGenerator, id_list, osdu_crs_ct_obj, array_dict, deltas):
        # Dates are expected like: 1970-01-01T00:00:00+00:00
        # If date is newer in the Manifest then it will be published (unless -force_publish is set which always publishes the given records)
        if manifest_from_EpsgManifestGenerator['id'] in id_list:
            manifest_from_EpsgManifestGenerator_date = \
                manifest_from_EpsgManifestGenerator['data']['RevisionDate'].split('+')[0]
            manifest_from_EpsgManifestGenerator_date = datetime.strptime(manifest_from_EpsgManifestGenerator_date,
                                                                         '%Y-%m-%dT%H:%M:%S').date()
            for dict_value in osdu_crs_ct_obj:
                if dict_value['id'] == manifest_from_EpsgManifestGenerator['id']:
                    # Account for issue if records in OSDU have no RevisionDate
                    try:
                        osdu_date = dict_value['data']['RevisionDate'].split('+')[0]
                        osdu_date = datetime.strptime(osdu_date, '%Y-%m-%dT%H:%M:%S').date()
                    except:
                        osdu_date = '1970-01-01T00:00:00'
                        osdu_date = datetime.strptime(osdu_date, '%Y-%m-%dT%H:%M:%S').date()
                    try:
                        osdu_name = dict_value['data']['Name']
                    except:
                        osdu_name = 'OSDU record has no Name'
                    if manifest_from_EpsgManifestGenerator_date == osdu_date or manifest_from_EpsgManifestGenerator_date < osdu_date:
                        array_dict.append({'Record_Id': manifest_from_EpsgManifestGenerator['id'],
                                           'Action': 'None',
                                           'Name_In_Input_Manifest': manifest_from_EpsgManifestGenerator['data'][
                                               'Name'],
                                           'Name_In_OSDU': osdu_name,
                                           'RevisionDate_In_Input_Manifest': manifest_from_EpsgManifestGenerator_date,
                                           'RevisionDate_In_OSDU': osdu_date,
                                           'Kind': manifest_from_EpsgManifestGenerator['kind']
                                           })
                    else:
                        deltas.append(manifest_from_EpsgManifestGenerator)
                        array_dict.append(
                            {'Record_Id': manifest_from_EpsgManifestGenerator['id'],
                             'Action': 'Update',
                             'Name_In_Input_Manifest': manifest_from_EpsgManifestGenerator['data']['Name'],
                             'Name_In_OSDU': osdu_name,
                             'RevisionDate_In_Input_Manifest': manifest_from_EpsgManifestGenerator_date,
                             'RevisionDate_In_OSDU': osdu_date,
                             'Kind': manifest_from_EpsgManifestGenerator['kind']
                             })
        else:
            deltas.append(manifest_from_EpsgManifestGenerator)
            array_dict.append(
                {'Record_Id': manifest_from_EpsgManifestGenerator['id'],
                 'Action': 'Create',
                 'Name_In_Input_Manifest': manifest_from_EpsgManifestGenerator['data']['Name'],
                 'Name_In_OSDU': " ",
                 'RevisionDate_In_Input_Manifest':
                     datetime.strptime(manifest_from_EpsgManifestGenerator['data']['RevisionDate'].split('+')[0],
                                       '%Y-%m-%dT%H:%M:%S').date(),
                 'RevisionDate_In_OSDU': " ",
                 'Kind': manifest_from_EpsgManifestGenerator['kind']
                 })

        return array_dict, deltas

    @staticmethod
    def write_deltas_to_csv_file(self, array_dict):
        if len(array_dict) == 0:
            logging.info('These are no deltas between the input Manifests and those in OSDU (same RevisionDate).')
        else:
            try:
                if os.path.exists(EpsgManifestPublisher.CSV_FILE) and os.path.isfile(EpsgManifestPublisher.CSV_FILE):
                    os.remove(EpsgManifestPublisher.CSV_FILE)
                logging.info('Start writing data to csv file: %s', EpsgManifestPublisher.CSV_FILE)
                # Handle 'force_publish'
                if self.operation == 'publish' or self.operation == 'delete':
                    del array_dict[0]
                df = pd.DataFrame(array_dict)
                os.makedirs(EpsgManifestPublisher.CSV_FOLDER, exist_ok=True)
                df.to_csv(EpsgManifestPublisher.CSV_FILE, index=False, mode='w')
                logging.info('Finished writing data to csv file.')
            except PermissionError:
                logging.error('Error: no permission to write - file opened in Excel?')
        return

    @staticmethod
    def publish_crs_ct_data_osdu(self, manifest):
        url = self.url + '{}'.format('/api/workflow/v1/workflow/Osdu_ingest/workflowRun')
        payload = json.dumps({
            "runId": "SST_CRS_CT_INGEST" + str(datetime.now()),
            "executionContext": {
                "acl": {
                    "owners": [
                        self.data_owner_group

                    ],
                    "viewers": [
                        self.data_viewer_group
                    ]
                },
                "legal": {
                    "legaltags": [
                        self.legal_tag
                    ],
                    "otherRelevantDataCountries": [
                        self.iso_code
                    ]
                },
                "Payload": {
                    "AppKey": "test-app",
                    "data-partition-id": self.srn_namespace
                },
                "manifest": {"kind": Constants.MANIFEST_KIND,
                             "ReferenceData": manifest
                             }
            }
        })
        headers = {
            'Content-Type': 'application/json',
            'data-partition-id': self.srn_namespace,
            'Authorization': '{} {}'.format('Bearer', self.token)
        }
        logging.info("Run id to check the publish job status in airflow: %s", json.loads(payload)['runId'])
        response = requests.request("POST", url, headers=headers, data=payload)
        if response.status_code == 200:
            logging.info("Manifest published successfully.")
        else:
            logging.info("Manifest failed to publish.")

    @staticmethod
    def delete_manifest_data_from_osdu(self, manifest_id: str):
        url = self.url + '{}/{}:{}'.format('/api/storage/v2/records', manifest_id, 'delete')
        headers = {
            'Content-Type': 'application/json',
            'data-partition-id': self.srn_namespace,
            'Authorization': '{} {}'.format('Bearer', self.token)
        }
        payload = {}
        response = requests.request("POST", url, headers=headers, data=payload)
        if response.status_code == 204:
            print("... INFO: Record deleted successfully: id = " + manifest_id)
        else:
            print('... ERROR: Deletion failed :' + json.loads(response.text)['message'])

    @staticmethod
    def delete_manifest_in_parallel(self):
        array_dict = [{}]
        if self.check:
            list_dict_crs_ct = self.get_ct_crs_from_osdu(self)
            # If revision_date is not present, then we are setting '1970-01-01T00:00:00' as revision_date_in_osdu
            revision_date_in_osdu = '1970-01-01T00:00:00'
            for dictionary in list_dict_crs_ct:
                if 'data' in dictionary and 'RevisionDate' in dictionary['data']:
                    revision_date_in_osdu = dictionary['data']['RevisionDate'].split('+')[0]

                array_dict.append({'Record_Id': dictionary['id'],
                                   'Action': 'delete',
                                   'Name_In_Input_Manifest': " ",
                                   'Name_In_OSDU': dictionary['data']['Name'],
                                   'RevisionDate_In_Input-Manifest': " ",
                                   'RevisionDate_In_OSDU': datetime.strptime(revision_date_in_osdu,
                                                                             '%Y-%m-%dT%H:%M:%S').date(),
                                   'Kind': dictionary['kind']
                                   })
            if len(array_dict) > 0:
                self.write_deltas_to_csv_file(self, array_dict)
        else:
            logging.info('reading values from the record.csv file')
            df = pd.read_csv(EpsgManifestPublisher.CSV_FILE)
            if 'Action' in df:
                filtered_df = df[df['Action'].str.casefold() == 'delete']
                id_list_file = filtered_df['Record_Id'].tolist()
                joblib.Parallel(n_jobs=10)(
                    joblib.delayed(self.delete_manifest_data_from_osdu)(self, manifest_id) for manifest_id in
                    id_list_file)


if __name__ == '__main__':
    EpsgManifestPublisher()
