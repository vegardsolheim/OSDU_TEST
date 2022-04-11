# Governance Change to OPEN for `osdu:wks:reference-data--PlayType:1.0.0`

TODO: this is about WellPlayType. Is there appetite to change PlayType at all? Should the WellPlayType content go into 
PlayType and the value `CarbonCaptureStorage` deprecated and replaced by `CarbonCaptureAndStorage`?

The schema [`osdu:wks:reference-data--PlayType:1.0.0`](../../../E-R/reference-data/PlayType.1.0.0.md)
has not changed but the governance changes to OPEN, meaning: _Custom values should not conflict with Forum values. This
level of governance is used for reference data types that will benefit from some amount of interoperability but also are
uncontrolled enough that companies can add their own values._

This list has, until now, been governed as LOCAL. Some implementations will have the PPDM values that have simply been
example values, but are now formalized as OPEN. Other implementations will have locally-provided values, so work will
have to be done on a case-by-case basis to migrate those local custom values to the values now in the OPEN list, ideally
in a way that ensures no custom values overlap the meaning of OSDU-provided values. Should this be the case, consider
deprecating the legacy codes and migrate to the synonymous, official OSDU/PPDM values.

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)