<a name="TOC"></a>

[[_TOC_]]

# Introduction

- “Horizon” is one of many cases of Seismic domain data types. We see similar cases of apparently “repeated representations” for Bingrid, Fault and likely some more. Some of these are derived, from Seismic Interpretation.
- For handling data types such as this, learning curve is steep.
  - Start with learning what is covered by with dd Geophysics (SeismicHorizon)
  - Then understand dd Reservoir (HorizonInterpretation – need as umbrella record “catch all”)
  - Also understand RESQML Data Model
  - Beyond REST API (which is common for OSDU DP), understand ETP and set up your own ETP client (may even be local ETP server)
- Primary handling of “Horizon” data is in Reservoir DDMS. However there is one possibility of “Manifest generation” that can leave footprint in Core OSDU DP by way of creating suitable catalog records.
- Keep in mind that there are no common Industry standard formats applicable for “Horizon” data. Some users find Horizon data in CPS-3 format, else in Operator’s own proprietary format. Consider using fesapi/fetapi from F2FConsulting – which has been used by TotalEnergies, DGI and other member companies.
  - Unlike SegY-to-oVDS converter, there is no ready loader of Horizon data from CSV format. The users will benefit even if initially only one known format (ex: CPS3) is considered for building such solution.
- Need to consider three types of information: 
  - Business Meta Data 
  - Meta data to describe data
  - Data Values
  - For “shared Entities between DDMS (eg: Seismic Horizon, Well logs) Business meta data should be delivered in the Catalog, MetaData to describe data in the catalog and DataValues in “Core datasets” or “DDMS Datasets”.


# System of Record

- ETP client can be used for both read and write. This is more common in Reservoir community.
- Free library (fesapi/fetapi) from F2F Solutions can be used from programs, if desired, as an alternative.
- Res DDMS now offers Domain (REST) API - Json approach for write and read of input - can be considered as alternative, only for light weight data. “Read” option is easy. “Write” option requires good understanding of RESQML data model and is not trivial.
- Shell workflow example – used own RESQML builder (python code) to convert Horizon data from ASCII into Json structure, then Jupyter Notebook (Python code) to ingest data into Res DDMS, later use Jupyter Notebook (Python code) to retrieve Horizon data. For both Res DDMS Domain (REST) API was used.
- TotalEnergies workflow example – used ETP client for both write and read.

See diagram

![Illustrations/Horizon-slide01.png](Illustrations/Horizon-slide01.png)
