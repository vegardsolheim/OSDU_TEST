<a name="TOC"></a>

[[_TOC_]]

# Introduction

- “Horizon” is one of many Seismic domain data types ex. Trace data, Bin grid, Fault and likely some more.  Some of these are derived, from Seismic Interpretation.
- For handling data types such as this, learning curve is steep.
  - Start with learning what is covered by Geophysics Data Definition ([SeismicHorizon](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/E-R/work-product-component/SeismicHorizon.2.0.0.md))
  - Then understand Reservoir Data Definition ([HorizonInterpretation](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/E-R/work-product-component/HorizonInterpretation.1.2.0.md))
  - Also understand [RESQML Data Model](https://docs.energistics.org/#RESQML/RESQML_TOPICS/RESQML-000-220-0-C-sv2010.html)
  - Beyond REST API (which is common for OSDU DP), understand [ETP1.2](http://docs.energistics.org/EO_Resources/ETP_Specification_v1.2_Doc_v1.1.pdf) and set up your own ETP client (may even be local ETP server)
- Primary handling of “Horizon” data is offered from Reservoir DDMS. However there is one possibility of [“Manifest generation”](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir/home/-/blob/main/openApi.json?ref_type=heads) that can leave footprint in Core OSDU DP by way of creating suitable catalog records.
- While there isn't a common Industry standard exchange format for “Seismic Horizon” data, there are several prevalent ones such as CPS3, Charisma, EarthVision, GeoQuest/IESX and others. When building your own converter, consider using [fesapi](https://github.com/F2I-Consulting/fesapi)/[fetpapi](https://github.com/F2I-Consulting/fetpapi) from F2I-Consulting – which has been used by TotalEnergies, DGI and other member companies.
  - Unlike SegY-to-oVDS converter, there is no ready loader of Horizon data from CSV format. The users will benefit even if initially only one known format (ex: CPS3) is considered for building such solution.
- Need to consider three types of information: 
  - Business Meta Data 
  - Meta data to describe data
  - Data Values
  - For “shared Entities between DDMS (eg: Seismic Horizon, Well logs) Business meta data should be delivered in the Catalog, MetaData to describe data in the catalog and DataValues in “Core datasets” or “DDMS Datasets”.
- At point of ingestion, there should be a functionality to generate an ingestion manifest to index individual horizon files.
- Once loaded, the Seismic horizon(s) needs to be **discoverable** by OSDU-aware 3rd party app(s) **via a catalogue search**


# System of Record (SOR)

- ETP client can be used for both read and write. This is more common in Reservoir community.
- Free library ([fesapi](https://github.com/F2I-Consulting/fesapi)/[fetpapi](https://github.com/F2I-Consulting/fetpapi)) from F2I-Consulting can be used from programs, if desired, as an alternative.
- Reservoir DDMS now offers Domain (REST) API - Json approach for write and read of input - can be considered as an alternative, only for light weight data (typically for small in-field coverage and not for wider basin scale coverage). “Read” option is easy. “Write” option requires good understanding of RESQML data model and is not trivial.
- Shell workflow example – used own RESQML builder (python code) to convert Horizon data from ASCII into Json structure, then Jupyter Notebook (Python code) to ingest data into Reservoir DDMS, later use Jupyter Notebook (Python code) to retrieve Horizon data. For both steps, Reservoir DDMS Domain (REST) API was used.
- TotalEnergies workflow example – used ETP client for both write and read with RDDMS (SOE) then use Manifest generation and ingestion to publish RDDMS data into the catalog.
- Geosiris workflow example – Use demo data (Volve dataset), then created catalog records (SeismicHorizon, ColumnBasedTable, Dataset tabular) using python code. Then used (a) Core services to discover data from catalog and actual data file and/or (b) use Python code to convert Horizon data into RESQML V2.2 entities in Json, then optionally ingest into Reservoir DDMS using Domain ETP API. Finally read from Reservoir DDMS using Geosiris GitHub code.


# Typical workflow (SOR)
See diagram. Steps have prefix of "R" (for Reservoir DDMS).

![Illustrations/Horizon-slide01.png](Illustrations/Horizon-slide01.png)

# Linking an existing bin grid to a RDDMS seismic horizon 

When you create a seismic horizon on a bin grid in the RDDMS, it is possible to link this bin grid to an existing one in the OSDU catalog. In order to perform that, just give the OSDU Seismic Bin Grid identifier as an alias of the corresponding RESQML bin grid.

For instance, consider this existing OSDU Seismic bin grid with
```json
...
"id": "opendes:work-product-component--SeismicBinGrid:398541-583448"
...
```

Then, the corresponding RESQML bin grid should include the corresponding alias
```xml
<resqml2:Grid2dRepresentation uuid="a0c3c7a3-7ef9-40ca-b3f3-47be928c0df8">
  ...
  <eml20:Aliases authority="osdu">
    <eml20:Identifier>398541-583448</eml20:Identifier>
  </eml20:Aliases>
  ...
</resqml2:Grid2dRepresentation>
```

Finally you can link this RESQML bin grid to your RESQML horizon by means of UUID
```xml
<resqml2:Grid2dRepresentation uuid="4dd14a2a-6e25-4a81-a96c-0272e9df7050">
  ...
  <resqml20:Grid2dPatch>
    ...
    <resqml20:Geometry xsi:type="resqml20:PointGeometry">
      ...
      <resqml20:Points xsi:type="resqml20:Point3dZValueArray">
        ...
        <resqml20:SupportingGeometry xsi:type="resqml20:Point3dFromRepresentationLatticeArray">
          ...
          <resqml20:SupportingRepresentation>application/x-resqml+xml;version=2.0;type=obj_Grid2dRepresentation</eml20:ContentType>
            <eml20:Title>my bin grid</eml20:Title>
            <eml20:UUID>a0c3c7a3-7ef9-40ca-b3f3-47be928c0df8</eml20:UUID>
          </resqml20:SupportingRepresentation>
  ...
</resqml2:Grid2dRepresentation>
```
# Data Models (OSDU and RESQML)

Enclosed here is a high level overview of how Horizon (and related data types) are stored in OSDU and RESQML Data Models. This should help reader understand schema/entities in two Data Models. With such context, one can follow how OSDU records are created by "Manifest Generation" process of Reservoir DDMS (Step - R6 in SOR workflow, described earlier in this document).

![Illustrations/Horizon-Bingrid-in-OSDU-and-in-RESQML.png width="400" height="300"](Illustrations/Horizon-Bingrid-in-OSDU-and-in-RESQML.png)

# Discussions in "Capability Portfolio" group

- It is important to find out from "Seismic Interpretation" SMEs as to how they envisage **passing the Horizon information** to OSDU Data Platform? 
  - Files *.dat Formats ( CPS3, others)
  - RESQML V2.0.1 XML.Epc+Hdf5
  - RESQML V2.0.1 AND V2.2  JSON Format
  - Inside OpenVDS or OpenZgy files
- How do applications **ingest Horizon data** into OSDU Data Platform?
  - Common usage pattern - Reservoir DDMS approach - transfer of RESQML V2.* objects (using ETP API or HTTP REST API) and then create Catalog objects by use of "Manifest generation" step.
  - Alternatively, by using specific service to read file.Dat Format (or OpenVDS/OpenZgy file) and create Catalog records in OSDU DP.
- How do the Geomodeling applications intend to **retrieve actual Horizon information** from OSDU DP?
  - First search using Catalog objects. Then retrieval of detailed Horizon data will depend on how it was ingested and persisted into OSDU DP.
    - If Reservoir DDMS was used, then use ETP API or HTTP REST API.
    - If OpenVDS or OpenZgy was used, then use suitable library.
    - If ColumnBasedTable and Tabular Dataset were used, then use own program to retrieve data from *.dat files.

![Illustrations/Horizon-slide01.png](Illustrations/Horizon-from-CP.png)
