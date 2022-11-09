<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.1.0`

New opportunities in [`osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.1.0`](../../../E-R/dataset/FileCollection.Bluware.OpenVDS.1.1.0.md):
1. Optional recording of partial checksums via the [AbstractFileSourceInfo:1.1.0](../../../E-R/abstract/AbstractFileSourceInfo.1.1.0.md).
2. The Checksum for the entire file stays unchanged in [AbstractFileSourceInfo:1.1.0](../../../E-R/abstract/AbstractFileSourceInfo.1.1.0.md).
3. The Checksum at top level, included via [AbstractFileCollection:1.1.0](../../../E-R/abstract/AbstractFileCollection.1.1.0.md) is deprecated as it is redundant and lacks the checksum method, which is present in the [AbstractFileSourceInfo:1.1.0](../../../E-R/abstract/AbstractFileSourceInfo.1.1.0.md).

Details in [AbstractFileSourceInfo](AbstractFileSourceInfo.1.0.0.md).

[Back to TOC](#TOC)

---

# Links

* [Back to Milestone](../M15/README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
