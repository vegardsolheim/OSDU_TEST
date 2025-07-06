<a name="TOC"></a>

[[_TOC_]]

# Introduction

- “Horizon” is one of many Seismic domain data types ex. Trace data, Bin grid, Fault and likely some more.  Some of these are derived, from Seismic Interpretation.
- For handling data types such as this, learning curve is steep.
  - Start with learning what is covered by Geophysics Data Definition ([SeismicHorizon](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/E-R/work-product-component/SeismicHorizon.2.0.0.md))
  - Then understand Reservoir Data Definition ([HorizonInterpretation](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/E-R/work-product-component/HorizonInterpretation.1.2.0.md))
  - Also understand RESQML Data Model
  - Beyond REST API (which is common for OSDU DP), understand ETP and set up your own ETP client (may even be local ETP server)
- Primary handling of “Horizon” data is offered from Reservoir DDMS. However there is one possibility of “Manifest generation” that can leave footprint in Core OSDU DP by way of creating suitable catalog records.
- While there isn't a common Industry standard exchange format for “Seismic Horizon” data, there are several prevalent ones such as CPS3, Charisma, EarthVision, GeoQuest/IESX and others. When building your own converter, consider using fesapi/fetapi from F2FConsulting – which has been used by TotalEnergies, DGI and other member companies.
  - Unlike SegY-to-oVDS converter, there is no ready loader of Horizon data from CSV format. The users will benefit even if initially only one known format (ex: CPS3) is considered for building such solution.
- Need to consider three types of information: 
  - Business Meta Data 
  - Meta data to describe data
  - Data Values
  - For “shared Entities between DDMS (eg: Seismic Horizon, Well logs) Business meta data should be delivered in the Catalog, MetaData to describe data in the catalog and DataValues in “Core datasets” or “DDMS Datasets”.
- At point of ingestion, there should be a functionality to generate an ingestion manifest to index individual horizon files.
- Once loaded, the horizon(s) needs to be **discoverable** by OSDU-aware 3rd party app(s) **via a catalogue search**


# System of Record (SOR)

- ETP client can be used for both read and write. This is more common in Reservoir community.
- Free library (fesapi/fetapi) from F2F Solutions can be used from programs, if desired, as an alternative.
- Reservoir DDMS now offers Domain (REST) API - Json approach for write and read of input - can be considered as alternative, only for light weight data. “Read” option is easy. “Write” option requires good understanding of RESQML data model and is not trivial.
- Shell workflow example – used own RESQML builder (python code) to convert Horizon data from ASCII into Json structure, then Jupyter Notebook (Python code) to ingest data into Reservoir DDMS, later use Jupyter Notebook (Python code) to retrieve Horizon data. For both steps, Reservoir DDMS Domain (REST) API was used.
- TotalEnergies workflow example – used ETP client for both write and read.
- Geosiris workflow example – Use demo data (Volve dataset), then created catalog records (SeismicHorizon, ColumnBasedTable, Dataset tabular) using python code. Then used (a) Core services to discover data from catalog and actual data file and/or (b) use Python code to convert Horizon data into RESQML V2.2 entities in Json, then optionally ingest into Reservoir DDMS using Domain ETP API. Finally read from Reservoir DDMS using Geosiris GitHub code.


# Typical workflow (SOR)
See diagram. Steps have prefix of "R" (for Reservoir DDMS).

![Illustrations/Horizon-slide01.png](Illustrations/Horizon-slide01.png)

# Discussions in "Capability Portfolio" group

- How do the Applications communicate the Horizon information? 
  - Files *.dat Formats ( CPS3, others)
  - RESQML V2.0.1 XML.Epc+Hdf5
  - RESQML V2.0.1 AND V2.2  JSON Format
  - Inside OpenVDS or OpenZgy files
- How to ingest Horizon data?
  - By ETP API. Transfer of RESQML V2.* objects
  - By Reservoir DDMS HTTP REST API. Transfer of RESQML V2.* objects


![Illustrations/Horizon-slide01.png](Illustrations/Horizon-from-CP.png)
