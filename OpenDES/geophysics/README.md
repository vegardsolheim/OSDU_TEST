# Geophysics Domain WKEs
This site collects the well-known schemas for the geophysics domain
entities:

* Seismic 3D Cube (`seismic3d`), Seismic 2D line (`seismic2d`)
* Seismic 3D Survey (`seismicSurvey3d`), Seismic 2D Survey
  (`seismicSurvey2d`)
* 3D Bin Grid Geometry (`binGrid`)
* 2D Line Geometry (`lineNavigation`) 
* The seismic loading parameters entity is currently just an empty
  entity schema, which needs to be populated with the actual parameters.

The entities `activity`, `association` and `collection` are located in
the cross-domain area.

## Seismic Domain E-R
![Seismic domain E-R](seismic_e_r.png)

## Structure of the `geophysics` area:
* The internal `template` folder contains the templates for the
  well-known entities. ***These*** templates are manipulated during the
  design phase and regarded as internal. They refer to shared
  definitions in the [definitions](../definitions) folder. A Python
  script is used to merge the definitions into a single schema file. The
  output schema properties are alphabetically sorted. The final JSON
  schemas are located in the [json_schema](./json_schema) folder.
  * `seismic3d` [template](./template/slb_wke_seismic3d.tmpl.json)
  * `seismic2d` [template](./template/slb_wke_seismic2d.tmpl.json)
  * `binGrid` [template](./template/slb_wke_binGrid.tmpl.json)
  * `lineNavigation` [template](./template/slb_wke_lineNavigation.tmpl.json)
  * `seismicSurvey3d` [template](./template/slb_wke_seismicSurvey3d.tmpl.json)
  * `seismicSurvey2d` [template](./template/slb_wke_seismicSurvey2d.tmpl.json)
* The public `doc` folder contains the schema documentation for people
  not familiar reading JSON schemas:
  * `seismic3d` [documentation](./doc/slb_wke_seismic3d.md)
  * `seismic2d` [documentation](./doc/slb_wke_seismic2d.md)
  * `binGrid` [documentation](./doc/slb_wke_binGrid.md)
  * `lineNavigation` [documentation](./doc/slb_wke_lineNavigation.md)
  * `seismicSurvey3d` [documentation](./doc/slb_wke_seismicSurvey3d.md)
  * `seismicSurvey2d` [documentation](./doc/slb_wke_seismicSurvey2d.md)
*  The public `json_data` folser contains example records to engage with
   consumers:
  * `seismic3d`  [example record](./json_data/slb_wke_seismic3d.data.json)
  * `seismic2d`  [example record](./json_data/slb_wke_seismic2d.data.json)
  * `binGrid`  [example record](./json_data/slb_wke_binGrid.data.json)
  * `lineNavigation`  [example record](./json_data/slb_wke_lineNavigation.data.json)
  * `seismicSurvey3d`  [example record](./json_data/slb_wke_seismicSurvey3d.data.json)
  * `seismicSurvey2d`  [example record](./json_data/slb_wke_seismicSurvey2d.data.json)
* The public folder `json_schema` contains the well-known schemas for
  the entities and the fraction currently exposed in discoverability
  (OpenDES search schema):
  * `seismic3d` [JSON schema](./json_schema/slb_wke_seismic3d.json) / 
    [OpenDES search schema](./json_schema/de-slb_wke_seismic3d.json)
  * `seismic2d` [JSON schema](./json_schema/slb_wke_seismic2d.json) / 
    [OpenDES search schema](./json_schema/de-slb_wke_seismic2d.json)
  * `binGrid` [JSON schema](./json_schema/slb_wke_binGrid.json) / 
    [OpenDES search schema](./json_schema/slb_wke_binGrid.json)
  * `lineNavigation`
    [JSON schema](./json_schema/slb_wke_lineNavigation.json) /
    [OpenDES search schema](./json_schema/slb_wke_lineNavigation.json)
  * `seismicSurvey3d`
    [JSON schema](./json_schema/slb_wke_seismicSurvey3d.json) /
    [OpenDES search schema](./json_schema/de-slb_wke_seismicSurvey3d.json)
  * `seismicSurvey2d`
    [JSON schema](./json_schema/slb_wke_seismicSurvey2d.json) /
    [OpenDES search schema](./json_schema/de-slb_wke_seismicSurvey2d.json)

