# Geophysics Domain WKEs
This site collects the well-known schema for the geophysics domain entities:

* RegularHeightField - this entity is used to be here but is moved to [geometry](../geometry/README.md).
* Seismic 3D Cube (`seismic3d`), Seismic 2D line (`seismic2d`)
* 3D Bin Grid Geometry (`binGrid`)
* 2D Line Geometry (`lineNavigation`)
* SeismicHorizon

## Seismic Domain E-R
![Seismic domain E-R](../../doc/diagrams/seismic_e_r.png)

## Structure of the `geophysics` area:
* `template` contains the templates for the well-known entities. ***These***
templates should be edited. They refer to shared definitions in the
[definitions](../../definitions)  folder. By running the Python scripts in the [validator](./validator) folder the templates are merged into the JSON schema file in the [json_schema](./json_schema) folder.
  * `seismicHorizon` [template](./template/slb_wke_seismicHorizon.tmpl.json)
  * `seismic3d` [template](./template/slb_wke_seismic3d.tmpl.json)
  * `seismic2d` [template](./template/slb_wke_seismic2d.tmpl.json)
  * `binGrid` [template](./template/slb_wke_binGrid.tmpl.json)
  * `lineNavigation` [template](./template/slb_wke_lineNavigation.tmpl.json)
  * `seismicSurvey3d` [template](./template/slb_wke_seismicSurvey3d.tmpl.json)
  * `seismicSurvey2d` [template](./template/slb_wke_seismicSurvey2d.tmpl.json)
* `doc` contains the schema documentation
  * `seismicHorizon` [documentation](./doc/slb_wke_seismicHorizon.md)
  * `seismic3d` [documentation](./doc/slb_wke_seismic3d.md)
  * `seismic2d` [documentation](./doc/slb_wke_seismic2d.md)
  * `binGrid` [documentation](./doc/slb_wke_binGrid.md)
  * `lineNavigation` [documentation](./doc/slb_wke_lineNavigation.md)
  * `seismicSurvey3d` [documentation](./doc/slb_wke_seismicSurvey3d.md)
  * `seismicSurvey2d` [documentation](./doc/slb_wke_seismicSurvey2d.md)
* `json_data` contains example records
  * `seismicHorizon` [example record](./json_data/slb_wke_seismicHorizon.data.json)
  * `seismic3d`  [example record](./json_data/slb_wke_seismic3d.data.json)
  * `seismic2d`  [example record](./json_data/slb_wke_seismic2d.data.json)
  * `binGrid`  [example record](./json_data/slb_wke_binGrid.data.json)
  * `lineNavigation`  [example record](./json_data/slb_wke_lineNavigation.data.json)
  * `seismicSurvey3d`  [example record](./json_data/slb_wke_seismicSurvey3d.data.json)
  * `seismicSurvey2d`  [example record](./json_data/slb_wke_seismicSurvey2d.data.json)
* `json_schema` contains the well-known schema for the entities
  * `seismic horizon` [JSON schema](./json_schema/slb_wke_seismicHorizon.json) [DE schema](./json_schema/de-slb_wke_seismicHorizon.json)
  * `seismic3d` [JSON schema](./json_schema/slb_wke_seismic3d.json) [DE schema](./json_schema/de-slb_wke_seismic3d.json)
  * `seismic2d` [JSON schema](./json_schema/slb_wke_seismic2d.json) [DE schema](./json_schema/de-slb_wke_seismic2d.json)
  * `binGrid` [JSON schema](./json_schema/slb_wke_binGrid.json) [DE schema](./json_schema/slb_wke_binGrid.json)
  * `lineNavigation` [JSON schema](./json_schema/slb_wke_lineNavigation.json) [DE schema](./json_schema/slb_wke_lineNavigation.json)
  * `seismicSurvey3d` [JSON schema](./json_schema/slb_wke_seismicSurvey3d.json) [DE schema](./json_schema/de-slb_wke_seismicSurvey3d.json)
  * `seismicSurvey2d` [JSON schema](./json_schema/slb_wke_seismicSurvey2d.json) [DE schema](./json_schema/de-slb_wke_seismicSurvey2d.json)
* Finally, `validator` contains the code to create the documentation from the schema and example generation.
  * `seismicHorizon.py` [code](./validator/seismicHorizon.py).
  * `seismic3d.py` [code](./validator/seismic3d.py).
  * `seismic2d.py` [code](./validator/seismic2d.py).
  * `binGrid.py` [code](./validator/binGrid.py).
  * `lineNavigation.py` [code](./validator/lineNavigation.py).
  * `seismicSurvey3d.py` [code](./validator/seismicSurvey3d.py).
  * `seismicSurvey2d.py` [code](./validator/seismicSurvey2d.py).

