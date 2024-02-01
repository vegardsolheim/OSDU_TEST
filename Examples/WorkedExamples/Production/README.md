# PRODUCTION REPORTING - WORKED EXAMPLE FOR PRODUCTION DATA

## DATASET DESCRIPTION
- This Dataset is an extract from a Public Data - Accessible from the UK North Sea authorities (NSTA) - from the field Singleton.
- This has been prepared from HCL.
- The content is shared on the _HCL-load-prod-data.xlsx_ file - we focused on 13 series - for 5 measurements
    * Date-Time [Column N]
    * Oil Production Mass [Column O]
    * Oil Production Volume [Column P]
    * Oil Production Rate [Column Q]
    * Oil Production Density [Column R]
    * Associated Gas Production Mass [Column S]
    * Associated Gas Production Volume in KiloStandardCubicMeter [Column T]
    * Associated Gas Production Rate [Column U]
    * Associated Gas Production Density [Column V]
    * Injection Water Volume [Column AM]
    * Injection Water Rate [Column AN]
    * Production Water Volume [Column AO]
    * Production Water Rate [Column AP]

## PAYLOADS EXPLAINED
### 3 USAGES
- There are three different payload examples - as the WPC can be used in multiple ways:
    * The content can be stored in the Production DDMS.
    * The content can be stored in a report file - attached the WPC.
    * In the less favorable case - which may cause performance issues - the content can be directly stored with the WPC schema itself.
- For the whole cases:
    * Indexing properties will be filled up within the WPC
    * On the two former cases (content stored outside the WPC) - the description of the recorded series will be hosted within the _"ProductionValuesObservationDescription"_
    * In the latter case - the series themselves will overload this _"ProductionValuesObservationDescription"_ attribute

#### CONTENT STORED EITHER IN DDMS OR IN FILE
- Example for Content stored in DDMS : [ProductionValues.1.0.0_DDMS.json]
- Example for Content stored in a datafile : [ProductionValues.1.0.0_File.json]
- In that case - each individual property will be described individually in the attribute _"ProductionValuesObservationDescription"_ with:
    * Its Name
    * Its Type
    * Its Count (number of value per individual record - in case of storing an array of arrays)
    * Unit Quantity (the physical growth measured)
    * Unit Of Measure
    * Its Type - made of
        + A property type from reference ProductionValues
        + A name (such as 'Oil Production Volume)
    * Its 'Facet' - eg. the "role" descritption - made of
        + A Type (Here, mainly "What" as we're dealing with measurements of something)
        + A Role (Here the measured fluid)


#### CONTENT STORED DIRECTLY IN THE STORAGE RECORD (WPC)
- Example for Content stored in the WPC itself : [ProductionValues.1.0.0_NoFile_NoDDMS.json]
- In this specific case - we'll capture the measeurement themeselves, per column in the attribute _"ProductionValuesObservationDescription"_.
<a name="TOC"></a>

**Table of Contents**

[[_TOC_]]

# Production Reporting