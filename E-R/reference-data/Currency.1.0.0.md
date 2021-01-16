<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# Currency 
Used to describe the type of currencies.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data/Currency:1.0.0`
* Governance Authorities: ISO
* Reference value type, governance model: OPEN
* Link to &rarr; [Authoring Schema Currency.1.0.0](../../Authoring/reference-data/Currency.1.0.0.json)
* Link to &rarr; [Generated Schema Currency.1.0.0](../../Generated/reference-data/Currency.1.0.0.json)
* Link to &rarr; [Example Record Currency.1.0.0](../../Examples/reference-data/Currency.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of Currency System Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\/Currency:.+$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|namespace:reference-data/Currency:d0e041f2-ce8c-5d13-a71f-0c9599ce0d3e
kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\/]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|osdu:wks:reference-data/Currency:1.0.0
version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|1562066009929332
_acl_|_[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)_|_object_|_required_|_Access Control List_|_The access control tags associated with this entity. This structure is included by the SystemProperties "acl", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_legal_|_[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)_|_object_|_required_|_Legal Meta Data_|_Legal meta data like legal tags, relevant other countries, legal status. This structure is included by the SystemProperties "legal", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|<code>^[A-Z]{2}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.status|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|<code>^(compliant&#124;uncompliant)$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHomeRegionID &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\/OSDURegion:.+:[0-9]*$</code> &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHostRegionIDs[] &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\/OSDURegion:.+:[0-9]*$</code> &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
createTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|2020-12-16T11:46:20.163Z
createUser| |string|optional|Resource Object Creation User Reference|The user reference, which created the first version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|some-user@some-company-cloud.com
modifyTime| |string|optional|Resource Object Version Creation DateTime|Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|2020-12-16T11:52:24.477Z
modifyUser| |string|optional|Resource Object Version Creation User Reference|The user reference, which created this version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|some-user@some-company-cloud.com
resourceCurationStatus &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|<code>^[\w\-\.]+:reference-data\/ResourceCurationStatus:.+:[0-9]*$</code> &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceLifecycleStatus &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|<code>^[\w\-\.]+:reference-data\/ResourceLifecycleStatus:.+:[0-9]*$</code> &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceSecurityClassification &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|<code>^[\w\-\.]+:reference-data\/ResourceSecurityClassification:.+:[0-9]*$</code> &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_A list of entity IDs in the data ecosystem, which act as legal parents to the current entity. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|[]
_meta[]_|_[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_Frame of Reference Meta Data Item_|_A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
source| |string|optional|Data Source|The entity that produced the record, or from which it is received; could be an organization, agency, system, internal team, or individual. For informational purposes only, the list of sources is not governed.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_tags_|_ _|_object_|_optional_|_Tag Dictionary_|_A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_{"Label": "Label Value"}_
tags| |object|optional|Tag Dictionary|A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"Label": "Label Value"}
existenceKind &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|<code>^[\w\-\.]+:reference-data\/ExistenceKind:.+:[0-9]*$</code> &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of Currency Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
_data_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)_|_object_|_optional_|_AbstractReferenceType_|_Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|1|(No example)
_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
data.NameAlias[].AliasName|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\/AliasNameType:.+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|<code>^[\w\-\.]+:master-data\/Organisation:.+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].EffectiveDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].TerminationDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|By default reference values are considered as 'active'. An absent 'InactiveIndicator' property value means the reference value is in active use. When 'InactiveIndicator' is set true the reverence value is no longer in use and should no longer be offered as a choice.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|0|(No example)
data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.CurrencySymbolText| |string|optional|Currency Symbol Text|The symbol for the currency.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.CurrencyCodeNumericNumber| |integer|optional|Currency Code Numeric Number|Standard numeric number assigned to a currency|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for Currency.1.0.0


Status: Authoring


Name|Description|Code|AttributionAuthority|AttributionPublication|AttributionRevision|CurrencyCodeNumericNumber|CurrencySymbolText
-----|-----|-----|-----|-----|-----|-----|-----
Afghani|Currency used in Afghanistan.|AFN|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|971|؋
Euro|Currency used in Åland Islands, Andorra, Austria, Belgium, Cyprus, Estonia, Finland, France, French Guiana, French Southern Territories (the), Germany, Greece, Guadeloupe, Holy See (the), Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Martinique, Mayotte, Monaco, Montenegro, Netherlands (the), Portugal, Réunion, Saint Barthélemy, Saint Martin (French part), Saint Pierre and Miquelon, San Marino, Slovakia, Slovenia, Spain.|EUR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|978|€
Lek|Currency used in Albania.|ALL|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|8|L
Algerian Dinar|Currency used in Algeria.|DZD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|12|د.ج
US Dollar|Currency used in American Samoa, Bonaire, Sint Eustatius and Saba, British Indian Ocean Territory (the), Ecuador, El Salvador, Guam, Haiti, Marshall Islands (the), Micronesia (Federated States of), Northern Mariana Islands (the), Palau, Panama, Puerto Rico, Timor-Leste, Turks and Caicos Islands (the), United States Minor Outlying Islands (the), United States of America (the), Virgin Islands (British), Virgin Islands (U.S.).|USD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|840|$
Kwanza|Currency used in Angola.|AOA|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|973|Kz
East Caribbean Dollar|Currency used in Anguilla, Antigua and Barbuda, Dominica, Grenada, Montserrat, Saint Kitts and Nevis, Saint Lucia, Saint Vincent and the Grenadines.|XCD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|951|$
Argentine Peso|Currency used in Argentina.|ARS|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|32|$
Armenian Dram|Currency used in Armenia.|AMD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|51|դր.
Aruban Florin|Currency used in Aruba.|AWG|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|533|ƒ
Australian Dollar|Currency used in Australia, Christmas Island, Cocos (Keeling) Islands (the), Heard Island and McDonald Islands, Kiribati, Nauru, Norfolk Island, Tuvalu.|AUD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|36|$
Azerbaijan Manat|Currency used in Azerbaijan.|AZN|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|944|m
Bahamian Dollar|Currency used in Bahamas (the).|BSD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|44|$
Bahraini Dinar|Currency used in Bahrain.|BHD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|48|.د.ب
Taka|Currency used in Bangladesh.|BDT|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|50|৳
Barbados Dollar|Currency used in Barbados.|BBD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|52|$
Belarusian Ruble|Currency used in Belarus.|BYN|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|933|Br
Belize Dollar|Currency used in Belize.|BZD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|84|$
CFA Franc BCEAO|Currency used in Benin, Burkina Faso, Côte d&#x27;Ivoire, Guinea-Bissau, Mali, Niger (the), Senegal, Togo.|XOF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|952|Fr
Bermudian Dollar|Currency used in Bermuda.|BMD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|60|$
Indian Rupee|Currency used in Bhutan, India.|INR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|356|₹
Ngultrum|Currency used in Bhutan.|BTN|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|64|Nu.
Boliviano|Currency used in Bolivia (Plurinational State of).|BOB|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|68|Bs.
Mvdol|Currency used in Bolivia (Plurinational State of).|BOV|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|984|-
Convertible Mark|Currency used in Bosnia and Herzegovina.|BAM|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|977|КМ
Pula|Currency used in Botswana.|BWP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|72|P
Norwegian Krone|Currency used in Bouvet Island, Norway, Svalbard and Jan Mayen.|NOK|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|578|kr
Brazilian Real|Currency used in Brazil.|BRL|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|986|R$
Brunei Dollar|Currency used in Brunei Darussalam.|BND|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|96|$
Bulgarian Lev|Currency used in Bulgaria.|BGN|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|975|лв
Burundi Franc|Currency used in Burundi.|BIF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|108|Fr
Cabo Verde Escudo|Currency used in Cabo Verde.|CVE|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|132|Esc or $
Riel|Currency used in Cambodia.|KHR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|116|៛
CFA Franc BEAC|Currency used in Cameroon, Central African Republic (the), Chad, Congo (the), Equatorial Guinea, Gabon.|XAF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|950|Fr
Canadian Dollar|Currency used in Canada.|CAD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|124|$
Cayman Islands Dollar|Currency used in Cayman Islands (the).|KYD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|136|$
Chilean Peso|Currency used in Chile.|CLP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|152|$
Unidad de Fomento|Currency used in Chile.|CLF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|990|-
Yuan Renminbi|Currency used in China.|CNY|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|156|¥
Colombian Peso|Currency used in Colombia.|COP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|170|$
Unidad de Valor Real|Currency used in Colombia.|COU|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|970|-
Comorian Franc |Currency used in Comoros (the).|KMF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|174|Fr
Congolese Franc|Currency used in Congo (the Democratic Republic of the).|CDF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|976|Fr
New Zealand Dollar|Currency used in Cook Islands (the), New Zealand, Niue, Pitcairn, Tokelau.|NZD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|554|$
Costa Rican Colon|Currency used in Costa Rica.|CRC|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|188|₡
Kuna|Currency used in Croatia.|HRK|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|191|kn
Cuban Peso|Currency used in Cuba.|CUP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|192|$
Peso Convertible|Currency used in Cuba.|CUC|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|931|$
Netherlands Antillean Guilder|Currency used in Curaçao, Sint Maarten (Dutch part).|ANG|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|532|ƒ
Czech Koruna|Currency used in Czechia.|CZK|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|203|Kč
Danish Krone|Currency used in Denmark, Faroe Islands (the), Greenland.|DKK|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|208|kr
Djibouti Franc|Currency used in Djibouti.|DJF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|262|Fr
Dominican Peso|Currency used in Dominican Republic (the).|DOP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|214|$
Egyptian Pound|Currency used in Egypt.|EGP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|818|ج.م
El Salvador Colon|Currency used in El Salvador.|SVC|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|222|₡
Nakfa|Currency used in Eritrea.|ERN|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|232|Nfk
Lilangeni|Currency used in Eswatini.|SZL|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|748|L
Ethiopian Birr|Currency used in Ethiopia.|ETB|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|230|Br
Falkland Islands Pound|Currency used in Falkland Islands (the) [Malvinas].|FKP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|238|£
Fiji Dollar|Currency used in Fiji.|FJD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|242|$
CFP Franc|Currency used in French Polynesia, New Caledonia, Wallis and Futuna.|XPF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|953|Fr
Dalasi|Currency used in Gambia (the).|GMD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|270|D
Lari|Currency used in Georgia.|GEL|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|981|ლ
Ghana Cedi|Currency used in Ghana.|GHS|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|936|₵
Gibraltar Pound|Currency used in Gibraltar.|GIP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|292|£
Quetzal|Currency used in Guatemala.|GTQ|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|320|Q
Pound Sterling|Currency used in Guernsey, Isle of Man, Jersey, United Kingdom of Great Britain and Northern Ireland (the).|GBP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|826|£
Guinean Franc|Currency used in Guinea.|GNF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|324|Fr
Guyana Dollar|Currency used in Guyana.|GYD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|328|$
Gourde|Currency used in Haiti.|HTG|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|332|G
Lempira|Currency used in Honduras.|HNL|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|340|L
Hong Kong Dollar|Currency used in Hong Kong.|HKD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|344|$
Forint|Currency used in Hungary.|HUF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|348|Ft
Iceland Krona|Currency used in Iceland.|ISK|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|352|kr
Rupiah|Currency used in Indonesia.|IDR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|360|Rp
SDR (Special Drawing Right)|Currency used in .|XDR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|960|-
Iranian Rial|Currency used in Iran (Islamic Republic of).|IRR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|364|﷼
Iraqi Dinar|Currency used in Iraq.|IQD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|368|ع.د
New Israeli Sheqel|Currency used in Israel.|ILS|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|376|₪
Jamaican Dollar|Currency used in Jamaica.|JMD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|388|$
Yen|Currency used in Japan.|JPY|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|392|¥
Jordanian Dinar|Currency used in Jordan.|JOD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|400|د.ا
Tenge|Currency used in Kazakhstan.|KZT|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|398|₸
Kenyan Shilling|Currency used in Kenya.|KES|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|404|Sh
North Korean Won|Currency used in .|KPW|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|408|₩
Won|Currency used in Korea (the Republic of).|KRW|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|410|₩
Kuwaiti Dinar|Currency used in Kuwait.|KWD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|414|د.ك
Som|Currency used in Kyrgyzstan.|KGS|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|417|лв
Lao Kip|Currency used in .|LAK|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|418|₭
Lebanese Pound|Currency used in Lebanon.|LBP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|422|ل.ل
Loti|Currency used in Lesotho.|LSL|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|426|L
Rand|Currency used in Lesotho, Namibia, South Africa.|ZAR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|710|R
Liberian Dollar|Currency used in Liberia.|LRD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|430|$
Libyan Dinar|Currency used in Libya.|LYD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|434|ل.د
Swiss Franc|Currency used in Liechtenstein, Switzerland.|CHF|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|756|Fr
Pataca|Currency used in Macao.|MOP|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|446|P
Denar|Currency used in North Macedonia.|MKD|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|807|ден
Malagasy Ariary|Currency used in Madagascar.|MGA|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|969|Ar
Malawi Kwacha|Currency used in Malawi.|MWK|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|454|MK
Malaysian Ringgit|Currency used in Malaysia.|MYR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|458|RM
Rufiyaa|Currency used in Maldives.|MVR|ISO|List one: Currency, fund and precious metal codes|Published: 2018-08-29 00:00:00|462|.ރ

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Currency.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
referred to by | [AbstractProject.1.0.0](../abstract/AbstractProject.1.0.0.md) | FundsAuthorization.CurrencyID | many (as array)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram Currency
 
![Currency.1.0.0](../_diagrams/reference-data/Currency.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# About the Report
 
The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.
 
Arrays are indicated in "Cumulative Name" by `[]`.
 
In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2021, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._