"""
Example python script on how to use EpsgManifestPublisher for uploading CRS and CT manifest to OSDU.
Need to be run in the same folder as EpsgManifestPublisher.py.
"""

import os
import subprocess
from typing import Literal
from OSDU_auth import cred
from os import environ as env
from dotenv import load_dotenv
load_dotenv(override=True)




def publish_crs_ct_manifest(operation: Literal["publish", "force_publish"],
                           path_to_manifest: str,
                           check_only: bool,
                           chunk_size=100):
    """
    Publish the manifest to OSDU.
    """

    TOKEN = cred.get_access_token()
    SRN_NAMESPACE  = env["SRN_NAMESPACE"]
    DATA_OWNERS_GROUP = env["DATA_OWNERS_GROUP"]
    DATA_VIEWERS_GROUP = env["DATA_VIEWERS_GROUP"]
    LEGAL_TAG = env["LEGAL_TAG"]
    ISO_3166_ALPHA_2_CODE = env["ISO_3166_ALPHA_2_CODE"]
    URL = env["OPERATOR_URL"]


    # Define arguments
    args = ["-url",f"{URL}",
            "-token",f"{TOKEN}",
            "-operation",f"{operation}",
            "-input_manifest_file",path_to_manifest,
            "-SRN_NAMESPACE",f"{SRN_NAMESPACE}",
            "-DATA_OWNERS_GROUP",f"{DATA_OWNERS_GROUP}",
            "-DATA_VIEWERS_GROUP",f"{DATA_VIEWERS_GROUP}",
            "-LEGAL_TAG",f"{LEGAL_TAG}",
            "-ISO_3166_ALPHA_2_CODE",f"{ISO_3166_ALPHA_2_CODE}",
            "-CHUNK_SIZE",f"{chunk_size}"]

    if check_only:
        args.append('-check')

    # Join the args list into a single string with spaces in between
    args_str = " ".join(args)
    path_to_epsg_pub = os.path.dirname(__file__)
    # Call the subprocess with the args string
    subprocess.call(f"python EpsgManifestPublisher.py {args_str}", cwd=path_to_epsg_pub, shell=True)

    return


if __name__ == "__main__":
    path_to_manifest = "../Manifests/reference-data/CRS_CT.json"
    publish_crs_ct_manifest("publish", path_to_manifest, check_only=False, chunk_size=70)
