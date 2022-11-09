<a name="TOC"></a>

[[_TOC_]]

# Additions to `osdu:wks:AbstractFileSourceInfo:1.1.0`

The schema fragment [`osdu:wks:AbstractFileSourceInfo:1.1.0`](../../../E-R/abstract/AbstractFileSourceInfo.1.1.0.md) 
used in [AbstractFile:1.1.0](../../../E-R/abstract/AbstractFile.1.1.0.md) and
[AbstractFileCollection:1.1.0](../../../E-R/abstract/AbstractFileCollection.1.1.0.md) is extended to support capturing
checksum values computed for the first N bytes of the file.

No migration required as this schema version supports a new feature. The previous values of Checksum are still valued
and refer to the **_entire_** file. 

| Cumulative Name                      | Value Type | Title              | Description                                                                                                                                                                                                                                                                                                     | Change Note         |
|--------------------------------------|------------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Checksum                             | string     | Checksum           | Checksum of entire file size - a hexadecimal number with even number of bytes. This property is empty for large files or datasets. In such cases the PartialChecksums array should contain at least one element with a partial checksum and the number of bytes that were used to compute the partial checksum. | Description changed |
| ChecksumAlgorithm                    | string     | Checksum Algorithm | The name of the checksum algorithm e.g. MD5, SHA-256. This property is empty for large files or datasets. The PartialChecksums should be populated instead.                                                                                                                                                     | Description changed |
| _PartialChecksums[]_                 | _object_   | _PartialChecksum_  | _An optional array of objects containing partial checksums in case the file or dataset is too large. Fragment Description: A nested object holding a partial checksum associated with the checksum method and the number of bytes, which have been used to compute the checksum._                               | New nested object   |
| PartialChecksums[].NumberOfBytes     | integer    | Number of Bytes    | The number of bytes used to compute the checksum for the file or dataset.                                                                                                                                                                                                                                       | New property        |
| PartialChecksums[].Checksum          | string     | Checksum           | The checksum computed based on the first NumberOfBytes of the file or dataset. A hexadecimal number with even number of bytes.                                                                                                                                                                                  | New property        |
| PartialChecksums[].ChecksumAlgorithm | string     | Checksum Algorithm | The name of the checksum algorithm e.g. MD5, SHA-256.                                                                                                                                                                                                                                                           | New property        |

[Back to TOC](#TOC)

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
