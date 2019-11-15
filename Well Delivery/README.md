## Initial Entities for Well Delivery
These files constitue the initial work for Tubulars for Well Delivery. Other objects being worked on include, but are not limited to
    Well, Rig, WellheadAndBOP, Risk, DrillingActivity, Section, BHA_Run ...

## Structure of the Drilling area:
* `template` contains the templates for the well-known entities. ***These***
templates should be edited. They refer to shared definitions in the
[definitions](../../definitions)  folder. By running the Python scripts in the [validator](./validator) folder the templates are merged into the JSON schema file in the [json_schema](./json_schema) folder.
  * `tubular`
    [template](./template/slb_wke_tubular.tmpl.json)
* `doc` contains the schema documentation
  * `tubular` [documentation](./doc/slb_wke_tubular.md)
* `json_data` contains example records
  * `tubular`
    [example](./json_data/slb_wke_tubular.data.json)
* `json_schema` contains the WKE schema for the entities
  * `tubular`
    [JSON schema](./json_schema/slb_wke_tubular.json) and
    [DE search schema](./json_schema/de-slb_wke_tubular.json)