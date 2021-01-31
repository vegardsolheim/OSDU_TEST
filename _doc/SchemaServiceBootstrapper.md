# Schema Service Bootstrap Resource Generator

The Schema Service expect particular payloads for the registration
of schema fragments and complete type schemas. Since data Definition
frequently uses and re-uses schema fragments, an evaluation of the
loading sequence is required. Fragments referred to in higher-level
schemas must be registered first.

The script [SchemaServiceBootstrapper.py](../SchemaServiceBootstrapper.py)
performs this task. The usage is described via:

```commandline
python SchemaServiceBootstrapper.py -h
usage: SchemaServiceBootstrapper.py [-h] [-a A] [-p] [-l L]

Given the generated schemas, create bootstrap records for the Schema Service.

optional arguments:
  -h, --help  show this help message and exit
  -a A        The schema authority or data-partition, which becomes the first
              part of the kind. no argument: osdu
  -p          PUBLISHED Schema Status (default false=DEVELOPMENT)
  -l L        The name of the load_sequence file version (default 1.0.0)

```

The output is located in the `SchemaServiceBootstrap/shared-schemas/osdu`. 
This location matches  the 
[Schema Service repository](https://community.opengroup.org/osdu/platform/system/schema-service/-/tree/master/deployments/shared-schemas/osdu)
from which the build pipeline picks up the resources for the bootstrapping.
