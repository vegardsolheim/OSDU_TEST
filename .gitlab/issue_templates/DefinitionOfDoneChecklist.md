# Definition of Done for [---]

The Data Definitions & Modeling (DD&M) Subcommittee "Definition of Done Criteria" functions as a checklist for the DD&M team to ensure that each new data type submitted for the OSDU platform has been fully modeled, vetted, documented, tested, and otherwise prepared for the OSDU forum and platform to use it.
Gitlab Issues/Milestones will be used to track the status of items on this checklist.
For general questions on the DD&M Subcommittee or the Definition of Done, contact Pierrick Gaudin.

## Definition of Done Criteria
- [ ] Schema Review Complete
- [ ] Definitions
- [ ] Required Properties
- [ ] Relationships
- [ ] Reference Data
- [ ] File Formats
- [ ] JSON Object Created
- [ ] Index Schema
- [ ] Frame of Reference
- [ ] Related Objects Identified
- [ ] Documentation, including WorkedExamples, Schema Usage Guide
- [ ] Model-Process Alignment Review
- [ ] Review of Existing Standards

Further details to the checklist above:

### Schema Review Complete
Object and Properties reviewed, and all proposals vetted. This includes the validity of the object itself, current properties are reviewed and agreed with, or else proposed additions, changes, and removals are completed. The proposals themselves are discussed an agreement is reached as to whether to accept or reject the proposal. Excel Proposal workbooks used to document the review feedback. Use `ProposalGenerator.py` to create templates.

### Definitions
Definitions are complete. Not only does the object and all its properties have definitions, but the definitions are clear and concise. Plan to leverage PPDM, as well as input from OpenDES and current OSDU definitions. Input is presented as Proposal Excel workbooks.

### Required Properties
Required Properties if applicable are identified
Clarification: A "property" is roughly equivalent to a data "attribute", which would be a column in a relational database architecture.

### Relationships
Relationships are defined and implemented according to the agreed upon approach (structural designs to be discussed)

### Reference Data
Reference Data objects are identified, and reference values are defined

### File Formats
Acceptable File Formats are proposed and template files where applicable are created. Are there `dataset--File` types to be created?

### JSON Object Created
JSON object is created in accordance with agreed syntax standard. This is done via the `python OsduSchemaComposer.py -app`, yet, the naming conventions have to be adhered to.

### Index Schema
Index schema is defined in terms of any additional de-normalizations to support search use cases. **Pay attention to arrays of objects.**

### Frame of Reference
Frame of Reference translations are defined – may already be defined if covered by existing frame of references

### Related Objects Identified
Any related objects required are identified and added to the backlog; e.g., new abstractions, or reference objects, etc.

### Documentation — including WorkedExamples, Schema Usage Guide
Required supporting documentation is created including for business context, schema definition proposal consensus, release notes, etc. (see OSDU Documentation Team for specific details). Also consider the creation of Worked Examples in the [WorkedExamples](../..//tree/master/Examples/WorkedExamples) folder. The [Schema Usage Guide is located here](../../tree/master/Guides/README.md).

### Model-Process Alignment Review
Understand the business workflows that will interface with the OSDU data platform and specifically the nature of the searches and delivery requests, with criteria and responses (Elasticsearch)

### Review of Existing Standards
Compare and contrast to existing industry exchange specifications and/or data schema standards (PPDM, Energistics, etc.)
Identify Master and Reference data entities as well as transaction data types (i.e., WPC), their associated logical file types, then their content formats

### DoD Project Team Alignment
The following matrix shows how the definition of done criteria are completed across the contributing teams within the Data Definitions & Modelling Subcommittee:

![DDM_organization_matrix_2020-Feb-12](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/wikis/uploads/de9b8d28f6db1c659fc67e9022732ee8/DDM_organization_matrix_2020-Feb-12.png)

### DoD Source Document(s)
Source document as of 2020-Feb-12:
[DoDCriteria.docx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/wikis/uploads/b7603750bd66deed30cd84d49a0815f6/DoDCriteria.docx)
