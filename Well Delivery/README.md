# Drilling Domain Entities (WKEs?)

This area contains Drilling specific domain entity types. There is considerable overlap and 
dependencies to the [**Well Domain**](../well/README.md).

## Drilling Domain Entity-Relationships
![Drilling Domain E-R](../../doc/diagrams/drilling_e_r.png)

## Structure of the Drilling area:
* `template` contains the templates for the well-known entities. ***These***
templates should be edited. They refer to shared definitions in the
[definitions](../../definitions)  folder. By running the Python scripts in the [validator](./validator) folder the templates are merged into the JSON schema file in the [json_schema](./json_schema) folder.
  * `rig` [template](./template/slb_wke_rig.tmpl.json)
  * `DrillPlan Summary` [template](./template/slb_drillPlanSummary.tmpl.json)
  * `Drilling Risk` [template](./template/slb_wke_drillingRisk.tmpl.json)
  * `wellbore_activity`
    [template](./template/slb_wke_wellbore_activity.tmpl.json)
  * `wellboreGeometry`
    [template](./template/slb_wke_wellboreGeometry.tmpl.json)
  * `wellboreSection`
    [template](./template/slb_wke_wellboreSection.tmpl.json)
  * `tubular`
    [template](./template/slb_wke_tubular.tmpl.json)
  * `tubularComponent`
    [template](./template/slb_wke_tubularComponent.tmpl.json)
* `doc` contains the schema documentation
  * `DrillPlan Summary` [documentation](./doc/slb_drillPlanSummary.md)
  * `Drilling Risk` [documentation](./doc/slb_wke_drillingRisk.md)
  * `rig` [documentation](./doc/slb_wke_rig.md)
  * `wellbore_activity` [documentation](./doc/slb_wke_wellbore_activity.md)
  * `wellboreSection` [documentation](./doc/slb_wke_wellboreSection.md)
  * `tubular` [documentation](./doc/slb_wke_tubular.md)
  * `tubularComponent` [documentation](./doc/slb_wke_tubularComponent.md)
* `json_data` contains example records
  * `DrillPlan Summary` [Example record](./json_data/slb_drillPlanSummary.data.json)
  * `Drilling Risk` [Example record](./json_data/slb_wke_drillingRisk.data.json)
  * `rig` [Example record](./json_data/slb_wke_rig.data.json)
  * `wellbore_activity`
    [example](./json_data/slb_wke_wellbore_activity.data.json)
  * `wellboreSection`
    [example](./json_data/slb_wke_wellboreSection.data.json)
  * `tubular`
    [example](./json_data/slb_wke_tubular.data.json)
  * `tubularComponent`
    [example](./json_data/slb_wke_tubularComponent.data.json)
* `json_schema` contains the WKE schema for the entities
  * `DrillPlan Summary` [JSON schema](./json_schema/slb_drillPlanSummary.json) and 
    [DE search schema](./json_schema/de-slb_drillPlanSummary.json)
  * `Drilling Risk` [JSON schema](./json_schema/slb_wke_drillingRisk.json) and 
    [DE search schema](./json_schema/de-slb_wke_drillingRisk.json)
  * `rig` [JSON schema](./json_schema/slb_wke_rig.json) and 
    [DE search schema](./json_schema/de-slb_wke_rig.json)
  * `wellbore_activity`
    [JSON schema](./json_schema/slb_wke_wellbore_activity.json) and
    [DE search schema](./json_schema/de-slb_wke_wellbore_activity.json)
  * `wellboreSection`
    [JSON schema](./json_schema/slb_wke_wellboreSection.json) and
    [DE search schema](./json_schema/de-slb_wke_wellboreSection.json)
  * `wellboreGeometry`
    [JSON schema](./json_schema/slb_wke_wellboreGeometry.json) and
    [DE search schema](./json_schema/de-slb_wke_wellboreGeometry.json)
  * `tubular`
    [JSON schema](./json_schema/slb_wke_tubular.json) and
    [DE search schema](./json_schema/de-slb_wke_tubular.json)
  * `tubularComponent`
    [JSON schema](./json_schema/slb_wke_tubularComponent.json) and
    [DE search schema](./json_schema/de-slb_wke_tubularComponent.json)
* Finally, `validator` contains the code to create the documentation from the schema 
  and example generation.
  * `DrillPlan Summary` [code](./validator/drillPlanSummary.py)
  * `drillingRisk.py` [code](./validator/drillingRisk.py)
  * `rig.py` [code](./validator/rig.py)
  * `wellboreActivity` [code](./validator/wellboreActivity.py)
  * `wellboreSection` [code](./validator/wellboreSection.py)
  * `tubular` [code](./validator/tubular.py)
  * `tubularComponent` [code](./validator/tubularComponent.py)

