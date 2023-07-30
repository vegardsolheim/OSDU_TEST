# Sub Domain Completion

**Description:** Completion is a overloaded term that means many different things depending on context.  It has to do with all the things that have to be done between a borehole being finished drilling to TD, to the well being put on production. We have avoided using the term "Completion" in OSDU, preferring "Perforated Interval", "Isolated Interval", "Wellbore Opening Interval", "Well Equipment" as less ambiguous terms.

## Types Governed by the "Completion" Data Domain

* **master-data--IsolatedInterval** &mdash; [osdu:wks:master-data--IsolatedInterval:1.1.0](../master-data/IsolatedInterval.1.1.0.md)<br>_A hydraulic/pressure isolated interval in one or more Wellbores that functions to produce or inject fluids. The isolated interval must be capable of isolating a fluid flow for continuous measurement._
* **master-data--PerforationInterval** &mdash; [osdu:wks:master-data--PerforationInterval:1.1.0](../master-data/PerforationInterval.1.1.0.md)<br>_A Perforation Interval is associated to a Perforation Job. An interval is the Top & Base depth range that a specific Perforating Gun suite was fired in unison to produce Openings. An interval should be created for each Gun suite fired. A interval should also be created for a specific Tubing Punch firing also._