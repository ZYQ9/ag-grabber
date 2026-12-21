---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Data loss prevention"
pages: [2963, 3049]
---

# Data loss prevention

<!-- page 2963 -->

The FortiGate data loss prevention (DLP) system prevents sensitive data from leaving or entering your network by scanning for various patterns while inspecting traffic passing through the FortiGate. Data that matches defined sensitive data patterns is blocked, logged, allowed, or quarantined when it passes through the FortiGate.

The DLP system is configured based on the following components:

| **Component** | **Description** |
|---|---|
| Data type | Define the type of pattern that DLP is trying to match. For example, this can be a predefined type such as keyword, regex, hex, credit card, US social security number (SSN), or other patterns. You can also create custom data types. |
| Dictionary | A collection of data type entries. When selecting a data type such as keyword, regex or hex, define the pattern that you are looking for. |
| Label | The following types of labels are supported to help classify and protect sensitive information: • Microsoft Information Protection (MPIP) • FortiData MPIP labels can be defined locally by configuring the Globally Unique Identifier (GUID) or synchronized automatically from a Microsoft Purview account through the Azure SDN connector. FortiData labels are defined by FortiData and used by FortiGate when the two products are integrated. |
| **Component** | **Description** |
| EDM template | An exact data match (EDM) template pairs the data from an external file, such as a data external feed file, with built-in FortiGate data types. The EDM template can link to a file on an external server to support dynamic updates, or the file can be uploaded to the EDM template. |
| Sensor | Define which dictionaries and/or EDM templates to check. Sensors can consist of dictionaries and EDM templates. You can match any dictionary or EDM template, all dictionaries and/or EDM templates, or a special logical combination of the dictionaries and/or EDM templates. Sensors can also count the number of matches to trigger the sensor. |
| File pattern | Define groups of file patterns based on predefined file types, or define your own pattern to match the file name. |
| DLP profile | Define rules for matching a sensor based on a file type or a message, and the type of protocol being used. It also allows you to choose the action to allow, log, block, or quarantine the address. |

<!-- page 2964 -->

A DLP profile selects one or more sensors, and applies the sensor’s pattern matching against the file type or message that is passing through selected protocols. The profile can be applied to a firewall policy where the traffic will be inspected.

In the backend, DLP uses Hyperscan to perform a one-parse algorithm for scanning multiple patterns. This allows DLP to scale up without any performance downgrade.

The FortiGuard Data Loss Prevention service enables the identification, monitoring, and protection of an organization's data through data breaches, insider threats, and data exfiltration. It uses a customizable database of more than 500 predefined data patterns and policies to simplify and expedite DLP deployment and integration into existing environments (see FortiGuard DLP service on page 2980 for more information).

DLP supports Enhanced UTM protection with WebSocket traffic inspection. See Enhanced UTM protection with WebSocket traffic inspection on page 2500 for information.

## Protocol comparison between DLP inspection modes

The following table indicates which protocols can be inspected by DLP based on the specified inspection modes.

|  | **HTTP** | **FTP** | **IMAP** | **POP3** | **SMTP** | **NNTP** | **MAPI** | **CIFS** | **SFTP/SCP** | **WebSocket** |
|---|---|---|---|---|---|---|---|---|---|---|
| Proxy | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Flow | Yes | Yes | Yes | Yes | Yes | Yes | No | Yes | No | No |

DLP can be configured in both the CLI and the GUI irrespective or firewall policy inspection mode.

<!-- page 2965 -->

When using DLP in flow-based inspection mode, only file scanning is supported. As a result, any DLP profile applied under a flow-based firewall policy must have its *Match type* set to *File* in the rule configuration under the DLP profile. To use DLP profiles in a flow-based firewall policy, `set feature-set flow` must be set from the CLI. See Configuring DLP from the CLI on page 2970 for more information. DLP profiles can only be added to a flow-based firewall policy from the CLI.

## Archiving

DLP can archive some or all of the content that passes through the DLP system. There are two forms of DLP archiving.

- Summary only: a summary of all the activity detected by the profile is recorded. For example, when an email message is detected, the sender, recipient, message subject, and total size are recorded. When a user accesses a web browser, every URL that they visit is recorded.

- Full: detailed records of all the activity detected by the profile is recorded. For example, when an email message is detected, the message itself, including any attachments, is recorded. When a user accesses a web browser, every page that they visit is archived.

You can configure the type of archiving per protocol.

## Logging and blocking files by file name

Sometimes, file names are not accurately recorded in DLP logs, even though the files are blocked correctly based on the DLP profile. This is particularly apparent on cloud-based services, such as Google Drive or SharePoint.

For HTTP file uploads, some cloud services use proprietary encodings and APIs to transfer files and exchange metadata, instead of standard HTTP mechanisms, requiring custom handling of the proprietary API. If a cloud service changes the API without notice, the custom handling becomes outdated and file names might not be logged properly. Due to this, special consideration must be taken when using DLP to block files by file pattern. To block a specific file type, it is better to block by file type, and not by file name pattern.

The following topics provide information about DLP:

- DLP techniques on page 2966

- Basic DLP settings on page 2967

- Advanced DLP configurations on page 2973

- DLP fingerprinting on page 2976

- FortiGuard DLP service on page 2980

- Sensitivity labels on page 2984

- Exact data matching on page 2992

- FortiData labels on page 3031

- DLP examples on page 3009

<!-- page 2966 -->

## DLP techniques

The security of sensitive data is a top priority for organizations. A range of techniques and tools are used to maintain the confidentiality and accessibility of data.

The following table describes some of the industry standard techniques that are used for data loss protection, and if they can be configured in the GUI or CLI.

| **Technique** | **Description** | **GUI** | **CLI** |
|---|---|---|---|
| Indexed Document Matching (IDM) | IDM creates unique fingerprints for your organization’s crucial documents that hold sensitive information. This process involves analyzing the content of these documents and generating a checksum for each one. See DLP fingerprinting on page 2976 for more information. |  | ✓ |
| Exact Data Matching (EDM) | EDM identifies particular data values within an indexed data source that require safeguarding. See Exact data matching on page 2992 for more information. | ✓ | ✓ |
| Described Content Matching (DCM) | DCM scans through data to identify the presence of specific patterns using regular expressions (Regex). See Built-in DLP data type on page 2973 for more information. | ✓ | ✓ |
| Optical Character Recognition (OCR) | OCR scans and analyzes the content embedded within images for sensitive information, extending data protection to image-based content. |  |  |
| Predefined data patterns | Default DLP patterns that classify private and confidential data that should be regulated in accordance with regulatory compliance requirements. See Built-in DLP data type on page 2973 for more information. | ✓ | ✓ |
| Custom data classification tags (data pattern) | FortiGate allows you to create patterns for your custom data type. See Custom DLP data type on page 2974 for more information. | ✓ | ✓ |
| True file type filtering | Identify a file by the data type in its meta data. See DLP file pattern on page 2975 for more information. | ✓ | ✓ |
| File size filtering | Identify a file based on its size. See Block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB on page 3018 for an example. |  | ✓ |
| Microsoft Purview sensitivity labels | Sensitivity labels provide a mechanism to categorize and safeguard your data. They function as identifiers and highlight the significance of the data that they are attached to. See Sensitivity labels on page 2984 for more information. | ✓ | ✓ |
| **Technique** | **Description** | **GUI** | **CLI** |
| FortiData labels | A Fortinet product that discovers, classifies, and labels files with sensitive data in your file storage system. Integration of FortiData with FortiGate lets you use FortiData labels for DLP processing in FortiGate policies. See FortiData labels on page 3031 for more information. |  | ✓ |
| FortiGuard DLP service | A database of predefined DLP patterns, such as data types, dictionaries, and sensors, that are dynamically managed by FortiGuard. A valid DLP license is required. See FortiGuard DLP service on page 2980 for more information. | ✓ | ✓ |

<!-- page 2967 -->

## Basic DLP settings

DLP settings can be configured for data types, dictionaries, EDM templates, sensors, file patterns, and profiles. DLP can be configured in both the CLI and the GUI irrespective of firewall policy inspection mode.

When using DLP in flow-based inspection mode, only file scanning is supported. As a result, any DLP profile applied under a flow-based firewall policy must have its *Match type* set to *File* in the rule configuration under the DLP profile. To use DLP profiles in a flow-based firewall policy, `set feature-set flow` must be set from the CLI. See Configuring DLP from the CLI on page 2970 for more information. DLP profiles can only be added to a flow-based firewall policy from the CLI.

On the *Security Profiles > Data Loss Prevention* page, there are *Profile*, *Sensor*, *Dictionary*, and *EDM Template* tabs to configure those DLP settings. DLP profiles can be added to proxy-based firewall policies and proxy policies from the GUI.

If *Data Loss Prevention* is not visible in the tree menu, go to *System > Feature Visibility* and enable it.

This section breaks down the DLP configuration into a sequence of steps:

**1.** Configure the DLP dictionary, DLP labels, and/or EDM template:

- A DLP dictionary is a collection of data type entries. See Built-in DLP data type on page 2973 for more information.

- A DLP label is used to configure MPIP labels, which help classify and protect sensitive information.

- An EDM template pairs the data from an external file, such as a data external feed file, with built-in data types. **2.** Configure the DLP sensor:

- A DLP sensor defines which dictionary and/or EDM template to check. It counts the number of matches to trigger the sensor. **3.** Configure the DLP profile:

- A DLP profile allows for filtering by size and file type. See DLP file pattern on page 2975 for custom file type. **4.** Add the DLP profile to a firewall policy.

<!-- page 2968 -->

All the steps mentioned above should be configured in the exact order given for ease of configuration.

### Configuring DLP from the GUI

Use the following steps to configure DLP from the GUI.

**To configure a DLP dictionary:**

**1.** Go to *Security Profiles > Data Loss Prevention*. **2.** Select the *Dictionary* tab and click *Create New*. **3.** Enter a name. **4.** In the *Dictionary Entries* section, click *Create New*. **5.** Set the *Type* and click *OK*. **6.** Click *OK* to save the dictionary.

**To configure an EDM template:**

**1.** Go to *Security Profiles > Data Loss Prevention*. **2.** Select the *EDM Template* tab and click *Create New*. **3.** Enter a name. **4.** In the *Resource settings* section, select one of the following:

| **File upload** | Select to upload an external file of data to use with built-in data types. The external file can be in text (TXT) or comma-separated value (CSV) format. |
|---|---|
| **External feed** | Select to provide the URL to a file of data on an external server to use with built-in data types. The external file must be in comma-separated value (CSV) format. FortiGate will periodically fetch entries from the external file using HTTPS. |
| **External feed URL** | Specify the URL to the data file in CSV format on the external server. |
| **HTTP basic authentication** | Enable to use basic HTTP authentication when accessing the file on the external server. Specify the username and password for the external server. |
| **Refresh rate** | Specify the time interval to refresh the external resource (minutes). |

**5.** Set the *Match criteria* section: Each column in the external file represents data for a built-in data type. The patterns in the data file must be valid for the data type. If the patterns are invalid, FortiGate cannot use them, and no warning is displayed.

| **+All of these fields** | Click to pair each column in the external data file with a built-in data type. All of the specified data in this section must match for FortiGate to take an action. |
|---|---|

<!-- page 2969 -->

| **Column index** | Specify the column number in the external file that contains the data. |
|---|---|
| **Data type** | Indicate which built-in data type pairs with the column index. Choose from: • credit-card • edm-keyword • mip-label • ssn-us |
| **+Any of these fields** | Click to pair the column in the external data file with a built-in data type, and to specify how many of these pairs must match for FortiGate to take an action. |
| **Minimum number of fields** **matched** | Specify how many of the fields in the *Any of these fields* section must match for FortiGate to take an action. |
| **Column index** | Specify the column number in the external file that contains the data. |
| **Data type** | Indicate which built-in data type pairs with the column index. Choose from: • credit-card • edm-keyword • mip-label • ssn-us • fg-edm-can-natl_id-sin The data type *fg-edm-can-natl_id-sin*, which represents the Canadian Social Insurance Number (SIN), is dynamically managed by FortiGuard. It is available for use as one of the data types in EDM templates, provided the user has a valid FortiGuard DLP service license. |

> The data type *fg-edm-can-natl_id-sin*, which represents the Canadian Social Insurance Number (SIN), is dynamically managed by FortiGuard. It is available for use as one of the data types in EDM templates, provided the user has a valid FortiGuard DLP service license.

**6.** Click *OK* to save the EDM template.

**To configure a DLP sensor:**

**1.** Go to *Security Profiles > Data Loss Prevention*. **2.** Select the *Sensor* tab and click *Create New*. **3.** Enter a name. **4.** In the *Sensors Entries* section, click *Add*. The *Select Entries* pane is displayed. **5.** Select the management method from the dropdown menu. **6.** From the list, select the dictionary or EDM template. **7.** Click *Apply*. **8.** Click *OK* to save the sensor.

**To configure a DLP profile:**

**1.** Go to *Security Profiles > Data Loss Prevention*. **2.** Select the *Profile* tab and click *Create New*.

<!-- page 2970 -->

**3.** Enter a name. **4.** In the *Rules* table, click *Create New*. **5.** Configure the following settings:

| **Name** | Filter name. |
|---|---|
| **Type** | Specify what type of data source to use: • *Sensor*: Use DLP sensors, such as dictionaries or EDM templates to match content. • *Label*: Use DLP label to match content. |
| **Sensors** | Select one or more DLP sensors when *Type* is set to *Sensor*. |
| **DLP label** | Select one of the DLP label from the drop-down list when *Type* is set to *Label*. |
| **Severity** | Select the severity or threat level that matches this filter. |
| **Action** | Action to take with content that this DLP profile matches. |
| **Match type** | Select whether to check the content of messages (an email message) or files (downloaded files or email attachments). |
| **File type** | Select the number of a DLP file pattern table to match. |
| **Protocol** | Check messages or files over one or more of these protocols. |

**6.** Click *OK*. **7.** Click *OK* to save the profile.

**To add the DLP profile to a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Set the *Inspection Mode* to *Proxy-based*. **4.** In the *Security Profiles* section, enable *DLP Profile* and select the desired profile. **5.** Configure the other settings as needed. **6.** Click *OK*.

### Configuring DLP from the CLI

Use the following steps to configure DLP from the CLI.

**To configure a DLP dictionary:**

```
config dlp dictionary
    edit <name>
        config entries
            edit 1
                set type {credit-card | hex | keyword | regex | ssn-us}
                set pattern <string>
                set repeat {enable | disable}
                set status {enable | disable}
            next
        end
    next
end
```

<!-- page 2971 -->
**To configure a DLP label:**

```
config dlp label
    edit <name>
        set type mpip
        set mpip-type {remote | local}
        set connector <string>
        config entries
            edit <id>
                set guid <string>
                set mpip-label-name <string>
            next
        end
    next
end
```

`guid` is only configurable when `mpip-type` is set to `local`. `mpip-label-name` is only configurable when `mpip-type` is set to `remote`.

For the remote MPIP label, the Azure SDN connector needs to be configured with Microsoft 365 enabled. See Azure SDN connector using service principal on page 5206 for more information.

**To configure an EDM template:**

When configuring an EDM template from the CLI, you must link to a data file in CSV format on an external server; you cannot upload the data file to FortiGate.

**1.** Add the URL for the data external feed file to FortiGate.

```
config system external-resource
    edit <name>
        set type data
        set resource <URL to resource file on external server>
        end
    next
end
```

**2.** Configure the EDM template.

```
config dlp exact-data-match
    edit <name>
        set optional <number of optional columns that must match>
        set data <name of external resource file>
        config columns
            edit <column index number>
                set type {credit-card | edm-keyword | mip-label | ssn-us | fg-edm-can-natl_id-
sin}
            next
        end
    next
end
```

<!-- page 2972 -->
The data type `fg-edm-can-natl_id-sin`, which represents the Canadian Social Insurance Number (SIN), is dynamically managed by FortiGuard. It is available for use as one of the data types in EDM templates, provided the user has a valid FortiGuard DLP service license.

**To configure a DLP sensor:**

```
config dlp sensor
    edit <name>
        set match-type {match-all | match-any | match-eval}
        set eval <string>
        config entries
            edit <id>
                set dictionary <dlp dictionary or EDM template>
                set count <integer>
                set status {enable | disable}
            next
        end
    next
end
```

See Evaluation by logical relationship on page 2975 for more information about `match-eval`.

**To configure a DLP profile:**

```
config dlp profile
    edit <name>
        set feature-set {flow | proxy}
        config rule
            edit <id>
                set proto <protocol> <protocol> ...
                set sensor <dlp_sensor>
                set action {allow | log-only | block | quarantine-ip}
            next
        end
    next
end
```

**To add the DLP profile to a firewall policy:**

```
config firewall policy
    edit <id>
        set srcintf <interface>
        set dstintf <interface>
        set action accept
        set srcaddr <address>
        set dstaddr <address>
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set dlp-profile <string>
    next
end
```

<!-- page 2973 -->
See DLP examples on page 3009 for sample configurations.

## Advanced DLP configurations

The following topic provides information on advanced DLP configurations.

### Built-in DLP data type

Built-in DLP data type includes predefined data types to match for keyword, regex, hex, mip label, credit card, and social security number (SSN). See Predefined data patterns on page 2966 for more information. The built-in DLP data type regex employs DCM to detect patterns. See Described Content Matching (DCM) on page 2966 for more information.

```
config dlp data-type
    edit "keyword"
        set pattern "built-in"
    next
    edit "regex"
        set pattern "built-in"
    next
    edit "hex"
        set pattern "built-in"
    next
    edit "mip-label"
        set pattern "^[[:xdigit:]]{8}-[[:xdigit:]]{4}-[[:xdigit:]]{4}-[[:xdigit:]]{4}-[[:xdigit:]]
{12}$"
        set transform "built-in"
    next
    edit "credit-card"
        set pattern "\\b([2-6]{1}\\d{3})[- ]?(\\d{4})[- ]?(\\d{2})[- ]?(\\d{2})[- ]?(\\d{2,4})\\b"
        set verify "built-in"
        set look-back 20
        set transform "\\b\\1[- ]?\\2[- ]?\\3[- ]?\\4[- ]?\\5\\b"
    next
    edit "ssn-us"
        set pattern "\\b(\\d{3})-(\\d{2})-(\\d{4})\\b"
        set verify "(?<!-)\\b(?!666|000|9\\d{2})\\d{3}-(?!00)\\d{2}-(?!0{4})\\d{4}\\b(?!-)"
        set look-back 12
        set transform "\\b\\1-\\2-\\3\\b"
    next
end
```

<!-- page 2974 -->
### Custom DLP data type

Custom data types can be added. See Custom data classification tags (data pattern) on page 2966 for more information.

Custom DLP data type allows for both the proximity keyword check and data validation check within the same data type. The data type simultaneously supports two verification checks and one proximity match check to significantly lower the occurrence of false positives, enhancing the precision and dependability of the search.

**To configure a custom DLP data type used by DLP scans:**

```
config dlp data-type
    edit <name>
        set verify <string>
        set verify2 <string>
        set look-ahead <integer>
        set look-back <integer>
        set match-around <string>
        set match-ahead <integer>
        set match-back <integer>
        set pattern <string>
    next
end
```

| **Command** | **Description** |
|---|---|
| `<name>` | The name of the table containing the data type. |
| `pattern <string>` | Specify the regular expression pattern string without look around |
| `verify <string>` | Specify the regular expression pattern string used to verify the data type. |
| `verify2 <string>` | Specify the extra regular expression pattern string used to verify the data type. |
| `look-ahead <integer>` | Specify the number of character to obtain in advance for verification (1 - 255, default = 1). |
| `look-back <integer>` | Specify the number of characters required to save for verification (1 - 255, default = 1). |
| `match-around <string>` | Dictionary to check whether it has a match around (only support match-any and basic types, no repeat supported). |
| `match-back <integer>` | Specify the number of characters in front for `match-around` (1 - 4096, default = 1). |
| `match-ahead <integer>` | Specify the number of characters behind for `match-around` (1 - 4096, default = 1). |

<!-- page 2975 -->

The `set pattern` command can be used to define a regular expression for use with Hyperscan. However, Hyperscan does not fully support Perl Compatible Regular Expressions (PCRE), such as `look-ahead` and `look-behind`. To use advanced features supported by PCRE, you can use the `set` `verify` or `set verify2` commands.

To use "?" in a regex pattern, see CLI basics on page 83. This method only supports direct console connection and SSH. It does not support the CLI console in the GUI.

See Proximity search on page 3024 for a sample configuration.

### DLP file pattern

A DLP file pattern can block, allow, log, or quarantine a file based on the specified file type in the file filter list (see Supported file types on page 2877). It employs True file type filtering to identify a file. See True file type filtering on page 2966 for more information.

**To configure a DLP file pattern:**

```
config dlp filepattern
    edit <id>
        set name <name>
        config entries
            edit <file name pattern>
                set filter-type {type | pattern}
                set file-type <file_type>
            next
        end
    next
end
```

| **Command** | **Description** |
|---|---|
| `filter-type {type \| pattern}` | Filter by file name pattern or by file type. |
| `file-type <file_type>` | Select a file type. This option is only available when `filter-type` is set to `type`. |

See config dlp filepattern in the CLI Reference guide for a comprehensive list of commands.

### Evaluation by logical relationship

Evaluation by logical relationship is a powerful tool used to combine multiple dictionary entries to define an accurate DLP sensor using logical expression.

Syntax examples:

**1.**

```
set eval "dict(1) == 2"
```

Match DLP sensor only when dictionary one match count is two.

<!-- page 2976 -->

**2.**

```
set eval "(dict(1) + dict(2)) == 3"
```

Match DLP sensor only when dictionary one and dictionary two combined match count is three. **3.**

```
set eval "(dict(1) == 2) && (dict(2) == 1)"
```

Match DLP sensor only when dictionary one match count is equal to two and dictionary two match count is equal to one. **4.**

```
set eval "(dict(1) == 2) || (dict(2) == 1)"
```

Match DLP sensor only when dictionary one match count is equal to two or dictionary two match count is equal to one. **5.**

```
set eval "dict(1) > dict(2)"
```

Match DLP sensor only when dictionary one match count is greater than dictionary two match count.

See Block HTTPS upload traffic that includes Visa or Mastercard information using evaluation through logical expression on page 3019.

## DLP fingerprinting

DLP fingerprinting employs Indexed Document Matching (IDM) to detect sensitive data. See Indexed Document Matching (IDM) on page 2966 for more information. The file that the DLP profile filters is uploaded and the FortiGate generates and stores a checksum fingerprint. The FortiGate generates a fingerprint for all the files that are detected in network traffic, and compares all the checksums stored in its database. If a match is found, the configured action is taken. Any type of file can be detected by DLP fingerprinting, and fingerprints can be saved for each revision of a file as it is updated.

Using fingerprinting requires:

**1.** Creating a DLP fingerprint database by allowing the FortiGate to access a file server containing files from which to create fingerprints. **2.** Adding fingerprinting filters to DLP profiles. **3.** Adding the profiles to firewall policies that accept traffic that the fingerprinting will be applied on.

See Fingerprinting example on page 2978 for a sample configuration.

The document fingerprint feature requires a FortiGate that has internal storage.

**To configure a DLP fingerprint document:**

```
config dlp fp-doc-source
    edit <name>
        set server <string>
        set username <string>
        set password <password>
        set file-path <string>
        set sensitivity <Critical | Private | Warning>
    next
end
```

<!-- page 2977 -->
| **Command** | **Description** |
|---|---|
| `server <string>` | Enter the IPv4 or IPv6 address of the file server. |
| `username <string>` | Enter the user name required to log into the file server. |
| `password <password>` | Enter the password required to log into the file server. |
| `file-path <string>` | Enter the path on the server to the fingerprint files. |
| `sensitivity <Critical \| Private \|` `Warning>` | Set the sensitivity or threat level for matches with this fingerprint database. |

See config dlp fp-doc-source in the FortiOS CLI Reference for a comprehensive list of commands and supported FortiGate models.

A file server is required for the user to upload files. Each uploaded file will have a fingerprint generated by FortiGate, and will be stored locally as a checksum. Currently, only servers that are using the Samba (SMB) protocol are compatible.

**To configure a DLP fingerprint profile:**

```
config dlp profile
    edit <name>
        set feature-set proxy
        config rule
            edit <id>
                set proto {smtp | pop3 | imap | http-get | http-post | ftp | nntp | mapi | ssh |
cifs}
                set filter-by fingerprint
                set sensitivity {Critical | Private | Warning}
                set match-percentage <integer>
                set action {allow | log-only | block | quarantine-ip}
            next
        end
    next
end
```

| **Command** | **Description** |
|---|---|
| `proto {smtp \| pop3 \| imap \| http-get \|` `http-post \| ftp \| nntp \| mapi \|` `ssh \| cifs}` | Set the protocol to inspect. |
| `filter-by fingerprint` | Set to match against a fingerprint sensitivity. |
| `sensitivity {Critical \| Private \|` `Warning}` | Set the DLP file pattern sensitivity to match. |
| `match-percentage <integer>` | Set the percentage of the checksum required to match before the profile is triggered. |
| `action {allow \| log-only \| block \|` `quarantine-ip}` | Set the action to take with content that matches the DLP profile. |

<!-- page 2978 -->

### Fingerprinting example

This configuration will block HTTPS download traffic that matches the checksums that are stored in the FortiGate fingerprint database.

When utilizing commonly-used SSL-encrypted protocols, such as HTTPS, SMTPS, POP3S, IMAPS, and FTPS, SSL inspection must be set to Deep Inspection. See Deep inspection on page 3071 for more information. The client machine must also have the corresponding deep inspection Certificate Authority (CA) certificate installed.

In this example, a text document with sensitive data is being downloaded by the client using the HTTP GET method. The term *Protected Server* refers to the Samba file server that stores the fingerprint files. It is assumed that you already have a configured Samba file server.

The FortiGate intercepts the traffic using deep inspection and blocks the traffic as it matches the DLP profile configured on this FortiGate. See Sample log on page 2980 for a log sample.

**To block network traffic that matches the checksums stored in the FortiGate fingerprint database:**

**1.** Configure the DLP fingerprint database:

```
config dlp fp-doc-source
    edit "test"
        set server "172.16.200.55"
        set username "kiki"
        set password *****
        set file-path "/sambashare/upload/"
        set sensitivity "Critical"
    next
end
```

This step can only be configured in the CLI. **2.** Configure the DLP profile:

```
config dlp profile
    edit "fingerprint"
        set feature-set proxy
        config rule
            edit 1
                set proto http-get
                set filter-by fingerprint
                set sensitivity "Critical"
                set action block
            next
        end
    next
end
```

<!-- page 2979 -->
DLP profiles that filter by fingerprint can only be configured in the CLI. **3.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "fingerprint"
        set nat enable
    next
end
```

This can also be configured in the GUI. See To add the DLP profile to a firewall policy.

**To verify the results:**

**1.** Verify that the DLP fingerprint database is present on the FortiGate:

```
# diagnose test application dlpfingerprint 3
File DB:
---------------------------------------
id,
        filename,
                        vdom,
                                archive,
                                                deleted,
                                                               scanTime,
                                                                               docSourceSrvr,
 sensitivity,
                 chunkCnt,
                                 reviseCnt,
1,
        /sambashare/upload/testdlp,
                                        root,
                                                0,
                                                       0,
                                                               1706727347,
                                                                               test,
                                                                                       2,
 1,
         0,
2,
        /sambashare/upload/testdlp.txt, root,
                                                0,
                                                       0,
                                                               1706728230,
                                                                               test,
                                                                                       2,
 1,
         0,
```

**2.** Verify HTTP GET traffic that matches the checksums stored in the FortiGate fingerprint database is being blocked: A download attempt of a text file from a Windows device was made using Chrome browser. This text file is located on the protected server and its fingerprint is saved in the FortiGate fingerprint database.

<!-- page 2980 -->

The download was unsuccessful, leading to the creation of a sample log. See Sample log on page 2980.

### Sample log

**To view the sample log:**

**1.** Go to *Log & Report > Security Events* and select *AntiVirus*. **2.** View the log details in the GUI, or download the log file:

```
1: date=2024-02-01 time=08:47:25 eventtime=1706734045777192462 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
dlpextra="Critical" filtertype="fingerprint" filtercat="file" severity="medium" policyid=1
poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policytype="policy" sessionid=308873
epoch=813849496 eventid=0 srcip=13.13.13.13 srcport=51058 srccountry="United States"
srcintf="port2" srcintfrole="undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2"
dstip=172.16.200.55 dstport=443 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined"
dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" proto=6 service="HTTPS" filetype="unknown"
direction="incoming" action="block" hostname="172.16.200.55"
url="https://172.16.200.55/testdlp.txt" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Edg/121.0.0.0"
httpmethod="GET" filename="testdlp.txt" filesize=20 profile="fingerprint"
```

## FortiGuard DLP service

The FortiGuard DLP service offers a database of predefined DLP patterns such as data types, dictionaries, and sensors. Example include:

- Drivers licenses for various countries, various states in the USA, and various provinces in Canada

- Tax numbers for various countries

- Credit card numbers

- Bank statements

<!-- page 2981 -->

When enabled, the DLP database (DLDB) is downloaded to the FortiGate and its predefined patterns can be configured in DLP profiles.

**To configure DLP database updates:**

```
config system fortiguard
    set update-dldb {enable | disable}
end
```

**To verify the database signature status:**

```
# diagnose autoupdate versions
...
DLP Signature
---------
Version: 1.00010 signed
Contract Expiry Date: n/a
Last Updated using manual update on Fri Jan 27 15:25:00 2023
Last Update Attempt: Mon Jan 30 15:18:39 2023
Result: No Updates
```

### Example

In this example, the administrator wants to look for data leakage of Canadian social insurance number (SIN) information and block this traffic. A DLP profile is created that uses the predefined dictionary, *fg-can-natl_id-* *sin-dict*, to check for Canadian Social Insurance Numbers (SINs).

**To verify that the Canadian SIN data type is added to the list of predefined data types:**

```
show dlp data-type
config dlp data-type
    ...
    edit "fg-can-natl_id-
proximity"
        set pattern "fortiguard dlp signature"
    next
end
```

<!-- page 2982 -->
**To configure the DLP profile in the GUI:**

**1.** Configure the DLP sensor using the predefined dictionary from FortiGuard: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, and click *Create New*. **b.** Enter a name (*sin*). **c.** In the *Sensor Entries* section, click *Add*. The *Select Entries* pane is displayed. **d.** Select *Managed by FortiGuard* from the dropdown menu. **e.** Select *fg-can-natl_id-sin-dict* and click *Apply*.

**f.** Click *OK* to save the sensor. **2.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Profile* tab, and click *Create New*. **b.** Enter a name (*test*). **c.** In the *Rules* section, click *Create New*. **d.** Configure the following settings:

| **Name** | *test* |
|---|---|
| **Sensors** | *sin* |
| **Severity** | *Medium* |
| **Action** | *Block* |
| **Type** | *File* |
| **File type** | *all_executables* |
| **Protocol** | *SMTP*, *POP3*, *IMAP*, *HTTP-GET*, *HTTP-POST*, *FTP* |

<!-- page 2983 -->

**e.** Click *OK*. **f.** Click *OK* to save the profile.

**To configure the DLP profile in the CLI:**

**1.** Configure the DLP sensor using the predefined dictionary from FortiGuard:

```
config dlp sensor
    edit "sin"
        config entries
            edit 1
                set dictionary "fg-can-natl_id-sin-dict"
            next
        end
    next
end
```

**2.** Configure the DLP profile:

```
config dlp profile
    edit "test"
        set feature-set proxy
        config rule
            edit 1
                set name "test"
                set proto smtp pop3 imap http-get http-post ftp
                set filter-by sensor
                set file-type 2
                set sensor "sin"
                set action block
            next
        end
    next
end
```

<!-- page 2984 -->
## Sensitivity labels

In order to safeguard your organization's data, labels can be employed as markers for sensitive information. Microsoft provides sensitivity labels, which act as identifiers emphasizing the importance of the data they're associated with, thereby enhancing the security measures in place. See Protect your sensitive data with Microsoft Purview (formerly MIP) for more information.

Any data traffic that includes a sensitivity label can be effectively managed using FortiGate. This is made possible through the utilization of a predefined label type, *mpip*, specifically designed for Microsoft Purview Information Protection. See Microsoft Purview sensitivity labels on page 2966 for more information.

MPIP labels have their own settings and can be used directly with DLP profiles without needing a dictionary. Additionally, remote MPIP labels can be synchronized automatically from a Microsoft Purview account through the Azure SDN connector, complementing locally defined labels.

### Prerequisites

The following procedures should be completed before configuring the FortiGate:

**1.** Create and configure sensitivity labels and their policies. See Create sensitivity labels for more information. **2.** Apply a sensitivity label to content. See Apply sensitivity labels to your files and email for more information.

### Example 1: Verifying that a user's attempt to post a file matching the remote MPIP label through HTTPS will be blocked

The following example demonstrates configuring a remote MPIP label to block HTTPS-POST actions.

**To configure remote MPIP labels in the GUI:**

**1.** Configure the external connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*. **c.** Configure a *Microsoft Azure* connector with *Microsoft 365* enabled. See Azure SDN connector using service principle for more information.

<!-- page 2985 -->

**2.** Configure the DLP label: **a.** Go to *Security Profiles > Data Loss Prevention*. **b.** Select the *Label* tab. **c.** Click *Create New*. **d.** Set *Purview connector* to the new connector. **e.** Select the *MPIP labels* synced from the connector to match sensitive files. **f.** Click *OK*.

**3.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention*. **b.** Select the *Profile* tab. **c.** Click *Create New*. **d.** Configure the DLP profile with the new DLP label applied in a rule set to block *HTTP-POST* and *HTTP-* *GET*. See Basic DLP settings for more information.

<!-- page 2986 -->

**4.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Click *Create New*. **c.** Set the *Inspection Mode* to *Proxy-based*. **d.** In the *Security Profiles* section, enable *DLP Profile* and select the new DLP profile. **e.** Set *SSL Inspection* to *deep-inspection*. **f.** Configure the other settings as needed. **g.** Click *OK*. **5.** Attempt an HTTPS-POST action.

The action matches the remote MPIP label and is blocked by the FortiGate.

<!-- page 2987 -->

**To configure remote MPIP labels in the CLI:**

**1.** Configure the external connector with Microsoft 365 enabled:

```
config system sdn-connector
    edit remote-mpip
        set type azure
        set azure-region global
        set tenant-id eca3011d-89ec-481d-9ed0-a0f7d2bb9b45
        set client-id 44ac574f-227a-4e90-a33b-820f2d7230b2
        set client-secret XXXXXXXX
        set update-interval 30
        set microsoft-365 enable
    next
end
```

**2.** Configure the DLP label:

```
config dlp label
    edit "remote-mpip-label"
        set type mpip
        set mpip-type remote
        set connector "remote-mpip"
        config entries
            edit 1
                set mpip-label-name "Confidential/Anyone (unrestricted)"
            next
        end
    next
end
```

**3.** Configure the DLP profile to block HTTP-POST and HTTP-GET:

<!-- page 2988 -->

```
config dlp profile
    edit "remote-mpip-profile"
        config rule
            edit 1
                set proto http-get http-post
                set filter-by label
                set label "remote-mpip-label"
                set action block
            next
        end
    next
end
```

**4.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inpsection"
        set dlp-profile "remote-mpip-profile"
        set nat enable
    next
end
```

**5.** Attempt an HTTPS-POST action.

<!-- page 2989 -->

The action matches the remote MPIP label and is blocked by the FortiGate:

```
1: date=2025-06-23 time=15:36:53 eventtime=1750718213619030708 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 dlpextra="remote-
mpip-label" filtertype="label" filtercat="file" severity="medium" policyid=1
poluuid="824d4c98-4947-51f0-5ea1-60d1343c2ef9" policytype="policy" sessionid=720
epoch=1656654802 eventid=1 srcip=10.1.100.241 srcport=41346 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" srcuuid="4a1017e8-4947-51f0-55cb-8c18f3765a3f"
dstip=206.47.132.132 dstport=443 dstcountry="Canada" dstintf="port1" dstintfrole="undefined"
dstuuid="4a1017e8-4947-51f0-55cb-8c18f3765a3f" proto=6 service="HTTPS" filetype="msofficex"
direction="outgoing" action="block" hostname="dlptest.ai" url="https://dlptest.ai/api/upload-
file" agent="Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:139.0) Gecko/20100101 Firefox/139.0"
httpmethod="POST" referralurl="https://dlptest.ai/" filename="confidential-unrestricted.pptx"
filesize=30427 profile="remote-mpip-profile" infectedfilename="docProps/custom.xml"
infectedfilesize=2025 infectedfilelevel=1
```

### Example 2: Verifying that a user's attempt to post a file matching the local MPIP label's GUID will be monitored through FTPS

The following example demonstrates configuring a local MPIP label with a Globally Unique Identifier (GUID) that will monitor files posted through FTPS.

<!-- page 2990 -->

Local MPIP label configuration is not supported in the GUI. However, once the local MPIP label has been configured in the CLI, it can be applied to a DLP profile in the GUI. See Basic DLP settings on page 2967.

**To configure and apply a local MPIP label:**

**1.** Obtain a GUID for your sensitivity labels. See Search for documents by sensitivity label for more information. **2.** Configure the local MPIP label:

```
config dlp label
    edit "local-mpip-label"
        set type mpip
        set mpip-type local
        config entries
            edit 1
                set guid "c0ef495a-6714-4056-a44b-a9cb63fa9161"
            next
        end
    next
end
```

**3.** Configure the DLP profile:

```
config dlp profile
   edit "local-mpip-profile"
        config rule
            edit 1
                set proto ftp
                set filter-by label
                set label "local-mpip-label"
                set action log-only
            next
        end
    next
end
```

**4.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 2
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inpsection"
        set dlp-profile "local-mpip-profile"
        set nat enable
    next
end
```

<!-- page 2991 -->
**5.** Attempt to transfer a file matching the remote MPIP label through FTPS.

The file passes and DLP monitor logs are generated:

<!-- page 2992 -->

- A GUI log can be reviewed:

- A CLI log can be reviewed:

```
1: date=2025-05-28 time=20:32:35 eventtime=1748489555516121022 tz="-0700"
logid="0954024577" type="utm" subtype="dlp" eventtype="dlp" level="notice" vd="vdom1"
ruleid=1 dlpextra="local-mpip-label" filtertype="label" filtercat="file" severity="medium"
policyid=1 poluuid="319d6e9e-3c23-51f0-3a27-434de0e559ee" policytype="policy"
sessionid=8379 epoch=1330974272 eventid=0 srcip=10.1.100.241 srcport=57865
srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="f9cd0f6a-3c22-51f0-
b75c-6fad5f412db5" dstip=172.16.200.175 dstport=38353 dstcountry="Reserved"
dstintf="port1" dstintfrole="undefined" dstuuid="f9cd0f6a-3c22-51f0-b75c-6fad5f412db5"
proto=6 service="FTPS" filetype="zip" direction="outgoing" action="log-only"
filename="mip_doc.zip" filesize=5470 profile="local-mpip-profile"
infectedfilename="doc.doc" infectedfilesize=19456 infectedfiletype="msoffice"
infectedfilelevel=1
```

## Exact data matching

Exact Data Matching (EDM) identifies particular data values within an indexed data source that require safeguarding. It offer precise detection and handling of sensitive data based on user-defined criteria. This enhances security and improves efficiency by reducing false-positive detections.

Administrators can define a dataset in a CSV or TXT file on a server, upload file directly on FortiGate or point FortiGate to the external resource. See EDM template on page 2993 for more information.

CSV file example:

| Jason | Valentino | 120 Jefferson St. | Riverside | CA | 92504 |
|---|---|---|---|---|---|

<!-- page 2993 -->

| Marry | Baxter | 415 W Willow Grove Ave | Philadelphia | PA | 19118 |
|---|---|---|---|---|---|
| David | Solace | 555 Pierce Street APT #123 | Albany | CA | 94706 |
| Thomas | Jefferson | 1600 Pennsylvania Avenue NW | Washington | DC | 20500 |

TXT file example:

```
213321,john,doe
201111,karen,smith
322122,rick,wong
```

A CSV or TXT file can have a maximum of 32 columns. Each indexed column in the external file represents data (or patterns) for a built-in data type that you want to match using EDM template.

### EDM template

The EDM template is used to specify the URL location of the data external feed file or upload the file directly on to the FortiGate. Once the data is imported, it can be utilized with an EDM template to map individual columns of data (or patterns) from a file to built-in data types to match credit card, keyword, mip label, social insurance number (SIN), and social security number (SSN) data. When the data passing through FortiGate matches with the EDM template, FortiGate responds according to the preset rules.

A CSV or TXT file can be uploaded directly to FortiGate using the File Upload option. However, this option is exclusively available through the GUI. It is important to note that file upload is only possible if your FortiGate unit is equipped with a hard disk. In the absence of a hard disk, the *File Upload* option will be grayed out. See Feature Platform Matrix. Please note that if the CSV or TXT file is uploaded using the *File Upload* option, it will not be dynamically synchronized nor periodically updated. This means that any changes made to the file will not be imported by FortiOS. Therefore, users are required to manually update the file again on the FortiGate using the *Update file* option. This option is located under *Resource Type* and is only visible if the file was previously uploaded using the *File Upload* option.

The sequence of steps for configuring EDM is consistent with other DLP configurations. See Basic DLP settings on page 2967 for more information.

### Data external feed

A data external feed is a dynamic list that contains data. The data is patterns for DLP data types. The dynamic list is stored in a text (TXT) or comma-separated value (CSV) file format on an external server and periodically updated. After FortiGate can access the file, the patterns can be used with an EDM template.

```
  config system external-resource
     edit <name>
         set type data
         set resource <string>
         set refresh-rate <integer>
    next
end
```

<!-- page 2994 -->
| **Command** | **Description** |
|---|---|
| `type {category \| domain \|` `malware \| address \|` `mac-address \| data}` | Specify the type of user resource. • `data`: Specify a data file as the user source. |
| `resource <string>` | Specify the URL of the external resource. |
| `refresh-rate <integer>` | Time interval to refresh the external resource (minutes). |

The size of the Data External Feed file varies depending on the device model. The maximum file size limit for each model is as follows:

- 128 MB for High-End (Data Center) models

- 64 MB for Mid-Range (Campus) models

- 32 MB for Entry-Level (Branch) models.

### Example

This configuration will block HTTPS upload traffic that matches the DLP profile.

When utilizing commonly-used SSL-encrypted protocols such as HTTPS, SMTPS, POP3S, IMAPS, and FTPS, SSL inspection must be set to Deep Inspection. See Deep inspection for more information. Additionally, the client machine must have the corresponding deep inspection Certificate Authority (CA) certificate installed.

In this example, an EDM template named Customer SSN EDM is created on the FortiGate. During this process, a CSV file (customer_data.csv) located on an external server is imported using the data thread feed.

Sample CSV file:

<!-- page 2995 -->

| **SSN** | **Last** **Name** | **First** **Name** | **Address** | **City** | **State** | **ZIP** | **Phone** | **Email** | **CCN** |
|---|---|---|---|---|---|---|---|---|---|
| 172- 32- 1176 | Doe | John | 10932 Big Rd | Malibu | CA | 94025 | 408- 497- 7223 | jdoe@domain.com | 5270- 4267- 6450- 5516 |
| 514- 14- 8905 | Bard | Ashley | 4469 Sher St | Golf | KS | 66428 | 785- 939- 6046 | abard@domain.co m | 5370- 4638- 8881- 302 |

The header row is listed to reference the individual fields for this example only. Do not include the header row in your CSV. Any row in which an invalid entry is detected against the match criteria will be skipped. Therefore, a header row that does not conform to the match criteria will be skipped.

In this example, the EDM template specifies:

- Column index 1 in the external data feed file contains patterns for the `ssn-us` data type.

- Column index 3 and 9 contain patterns for the `edm-keyword` data type.

- The patterns from column index 1 must match for FortiGate to take an action.

- The pattern from either column index 3 or 9 must match for FortiGate to take an action.

Based on the aforementioned template, the DLP profile will match any traffic containing data that corresponds to the SSN in column 1, and either the First Name in column 3 or the Email in column 9. For instance, if the HTTPS upload traffic sent from personal computer contains '172-32-1176' AND 'John', or '172-32-1176' AND 'jdoe@domain.com', the traffic will be blocked and a DLP log is generated. See Sample log for a log sample.

**To configure EDM for DLP in the GUI:**

**1.** Ensure that *Data Loss Prevention* is enabled. **a.** Go to *System > Feature Visibility*. **b.** Search for and enable *Data Loss Prevention*. **c.** Click *Apply*. **2.** Create an EDM template with matching criteria:

<!-- page 2996 -->

**a.** Go to *Security Profiles > Data Loss Prevention > EDM Template*, and click *Create New*.

**b.** Specify a name for the template, such as *Customer SSN EDM*. **c.** Set *Resource type* to *External feed*, and set *External feed URL* to the location of the file on the external server, such as *https://172.16.200.175/customer_data.csv*. **d.** Click *+All of these fields* to pair the column index of patterns with a DLP data type. All of the specified data in this section must match for FortiGate to take an action. In this example, column 1 in the external resource file contains the patterns for the *ssn-us* data type. **e.** Click *+Any of these fields* to pair the column index of patterns with a DLP data type, and to specify how many of these pairs must match for FortiGate to take an action. In this example, columns 3 and 9 in the external resource file contains the patterns for the *edm-* *keyword* data type. Only one pattern from the two columns must match.

<!-- page 2997 -->

**f.** Click *OK*. **g.** Edit the DLP EDM template and click *View Entries* to view the data entries in the field.

When viewing EDM entries, the GUI currently does not validate the entries and displays all entries as Valid. However, a Valid entry must have all values matching the data-type of the specific column. If one value does not match, the entry is invalid and will not be used for pattern matching.

**3.** Configure a DLP sensor for the EDM template. **a.** In *Security Profiles > Data Loss Prevention*, click *Sensor > Create New*. **b.** Specify a name for the DLP sensor, such as *Sensor SSN EDM*. **c.** Click *Add*. The *Select Entries* pane is displayed. **d.** Select *Managed Locally* from the dropdown menu.

<!-- page 2998 -->

**e.** From the list, select *Customer SSN EDM*, and click *Apply*.

**f.** Click *OK*. **4.** Create a DLP profile and select the DLP sensor for the EDM template. **a.** In *Security Profiles > Data Loss Prevention*, click *Profile > Create New*. **b.** Specify a name for the DLP profile, such as *Profile SSN EDM*. **c.** Click *Create New*. The *New Rule* pane is displayed. **d.** Specify a name for the rule, such as *Rule SSN EDM*. **e.** Set *Data source type* to *Sensor*, and select *Sensor SSN EDM*. **f.** Set *Action* to *Block*. **g.** Set *Match type* to *Message*. **h.** Select *HTTP-POST* protocol. **i.** Click *OK*. The *New DLP Profile* pane is displayed. **j.** Click *OK* to save the profile. **5.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Click *Create New*. **c.** Set the *Inspection Mode* to *Proxy-based*. **d.** In the *Security Profiles* section, enable *DLP Profile* and select *Profile SSN EDM*. **e.** Set *SSL Inspection* to *deep-inspection*. **f.** Configure the other settings as needed. **g.** Click *OK*.

**To configure EDM for DLP in the CLI:**

**1.** Add the URL for the data external feed file to FortiGate. In this example, an external resource named `customer data EDM` is created, and it defines the location of the data external feed file in CSV format on an external server.

<!-- page 2999 -->

```
config system external-resource
    edit "customer data EDM"
        set type data
        set resource "https://172.16.200.175/customer_data.csv"
    next
end
```

**2.** Configure the EDM template. In this example, an exact data-match template named `Customer SSN EDM` is created for the external resource named `customer data EDM`. The matching record must contain the pattern for the data type from column index 1 (`ssn-us`) and at least one pattern for the data type from column index 3 (`edm-keyword`) or 9 (`edm-keyword`).

```
config dlp exact-data-match
    edit "Customer SSN EDM"
        set optional 1
        set data "customer data EDM"
        config columns
            edit 1
                set type "ssn-us"
            next
            edit 3
                set type "edm-keyword"
                set optional enable
            next
            edit 9
                set type "edm-keyword"
                set optional enable
            next
        end
    next
end
```

**3.** Add the EDM template to a DLP sensor.

```
config dlp sensor
    edit "Sensor SSN EDM"
        config entries
            edit 1
                set dictionary "Customer SSN EDM"
            next
        end
    next
end
```

**4.** Configure a DLP profile to use the DLP sensor.

```
config dlp profile
    edit "Profile SSN EDM"
        set feature-set proxy
        config rule
            edit 1
                set name "Rule SSN EDM"
                set type message
                set proto http-post
                set filter-by sensor
                set sensor "Sensor SSN EDM"
                set action block
            next
        end
    next
end
```

<!-- page 3000 -->
**5.** Add the DLP profile to a firewall policy.

```
config firewall policy
    edit 1
        set name "Internet"
        set srcintf "port3"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "Profile SSN EDM"
    next
end
```

**To verify:**

**1.** A user attempts to post a sensitive message through HTTPS to dlptest.ai, and the message content matches the EDM template. **2.** FortiGate blocks the user's attempt and displays a replacement message:

<!-- page 3001 -->

**3.** FortiGate generates a DLP log:

```
1: date=2024-07-31 time=09:24:44 eventtime=1722443083953870602 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulename="Rule SSN
EDM" dlpextra="Sensor 'Sensor SSN EDM' matching any: ('Customer SSN EDM'=1) >= 1; match."
filtertype="sensor" filtercat="message" severity="medium" policyid=1 poluuid="1696f98a-3413-
51ef-ed16-01791b5b8127" policytype="policy" sessionid=18087 transid=1 epoch=959760595
eventid=1 srcip=13.13.13.13 srcport=62595 srccountry="United States" srcintf="port3"
srcintfrole="undefined" srcuuid="93edbd62-33d5-51ef-2497-b193994b4d2e" dstip=35.209.95.242
dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined"
dstuuid="93edbd62-33d5-51ef-2497-b193994b4d2e" proto=6 service="HTTPS" filetype="N/A"
direction="outgoing" action="block" hostname="dlptest.ai" url="https://dlptest.ai/https-post/"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/126.0.0.0 Safari/537.36" httpmethod="POST" referralurl="https://dlptest.ai/https-post/"
profile="Profile SSN EDM"
```

## Hashed exact data matching with the Go tool

Hashed Exact Data Matching (EDM) is supported, enabling secure data ingestion on FortiGate without exposing sensitive plaintext. Additionally, the GO tool (`edm-csv2json`) available on Fortinet KYC Network (previously known as FNDN) converts typed CSV datasets into a hashed format. This output can be imported and utilized within your EDM templates, providing a privacy-focused alternative to traditional CSV-based detection.

A parameter is available to identify the type of EDM source file:

```
config dlp exact-data-match
    edit <name>
        set *type {csv | hash-db}
        set *data <string>
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `type {csv \| hash-db}` | Type of EDM source file (default = csv): • `csv`: CSV file. • `hash-db`: Hash file. |

### Example

This example describes how to use the GO tool to convert a CSV file to a hash file and use the hash file with an EDM template.

<!-- page 3002 -->

When a user attempts to post a message through HTTPS to dlptest.ai on a web server, FortiGate blocks the message because the message content matches the EDM template.

Following is an overview of the procedure followed by detailed procedures:

**1.** From Fortinet KYC Network, download the GO tool. **2.** On your machine, prepare the CSV file to use with the GO tool. **3.** From the GO tool, generate a hash file. **4.** In FortiOS, ensure that Data Loss Prevention is enabled. **5.** Create an EDM Template, and import the hashed file. **6.** Configure a DLP sensor, and select the EDM template. **7.** Create a DLP profile, and select the DLP sensor. **8.** Add the DLP profile to a firewall policy. **9.** Verify the configuration.

### Download the GO tool

The GO tool (`edm-csv2json`) is available for download from Fortinet KYC Network (previously known as FNDN) at https://fndn.fortinet.net/. The tool is available for Windows and Linux operating systems.

Tool location on Fortinet KYC Network: https://fndn.fortinet.net/index.php?/tools/file/152-edm-csv2json-tool/

A valid subscription is required to log in to Fortinet KYC Network and download the tool. See Accessing Fortinet Developer Network for more information.

**To download and extract the tool:**

**1.** Go to Fortinet KYC Network (https://fndn.fortinet.net/) and log in. **2.** Go to the *Tools* menu, and click the *edm* tag to locate the tool at: https://fndn.fortinet.net/index.php?/tools/file/152-edm-csv2json-tool/ **3.** Click *Download these files*. A dialog box displays files for Windows or Linux. **4.** Click the *Download* button for your operating system to download a compressed file of the tool to your machine. **5.** Close the dialog box. **6.** Extract the compressed file to a folder. **7.** Ensure the extracted directory contains the `edm-csv2json` executable (or .exe on Windows) and the `types.json` configuration file.

### Prepare the CSV file

Prepare the CSV file for conversion by the GO tool.

<!-- page 3003 -->

**To prepare the CSV file:**

**1.** In the CSV file, insert two rows at the top of the file before the data rows:

- Row 1: For each cell, select a data type from types.json downloaded with the GO tool, or use the built-in multi-token data type.

- Row 2: For each cell, select one of the following options:

- Required (A matching record must contain all of these fields.)

- Optional (A matching record must contain any of these fields.)

- Ignore (The Column is not selected.)

### Generate the hash file

Using the GO tool, convert the CSV file to a hash file.

**To generate the hash file:**

**1.** Open a command prompt. **2.** Run the conversion tool:

```
edm-csv2json -csv data.csv -types types.json -out hash.txt -dict-optional N,
```

Where:

- `edm-csv2json` is the tool downloaded from Fortinet KYC Network.

- `data.csv` is the source CSV filename.

- `types.json` is the type definition file downloaded from Fortinet KYC Network. Administrators should not modify or alter this file because it might cause the tool to malfunction.

- `hash.txt` is the hash file name that will be generated.

- `N` is the minimum number of fields in the optional columns that must match.

The following example is for Linux:

```
./edm-csv2json -csv data.csv -types types.json -out hash.txt -dict-optional 1
```

The following example is for Windows:

```
.\edm-csv2json.exe -csv data.csv -types types.json -out hash.txt -dict-optional 1
```

### Ensure data loss prevention is enabled

On FortiOS, ensure data loss prevention is enabled.

<!-- page 3004 -->

**To ensure data loss prevention is enabled:**

**1.** In FortiOS, go to *System > Feature Visibility*. **2.** Under *Security profiles*, enable *Data Loss Prevention*, and click *Apply*.

### Create an EDM template and import the hashed file

In FortiOS, create an EDM template for DLP, and import the hashed file. Import the hashed file using one of the following methods:

- Link to external resource (recommended)

- File upload in the GUI (alternative and requires a FortiGate with a hard disk)

The *File upload* GUI option is only available for FortiGate devices with a hard disk. Without a hard disk, the *File upload* option is grayed out. See Feature Platform Matrix.

**Link to external resource (recommended):**

**1.** Upload the generated hashed file to a web server. **2.** Go to *Security Profiles > Data Loss Prevention > EDM Template*, and click *Create New*. **3.** Specify a name for the template, such as *Hash EDM*. **4.** Set *Resource type* to *External feed*, and set *External feed URL* to the location of the file on the external server, such as `https//172.16.200.55/hash.txt` **5.** Configure the remaining *Resource settings* as required. **6.** Leave *Match criteria* unchanged, as it is already configured by the GO tool (`edm-csv2json`).

**7.** Click *OK* to save the EDM template. **8.** Edit the newly created EDM template in the CLI to enter the following command:

<!-- page 3005 -->

```
config dlp exact-data-match
    edit <name>
       set type hash-db
   next
end
```

Currently, this step can only be configured in the CLI.

**File upload in the GUI (alternative):**

**1.** Ensure your FortiGate has a hard disk. **2.** Go to *Security Profiles > Data Loss Prevention > EDM Template*, and click *Create New*. **3.** Specify a name for the template, such as *Hash EDM*. **4.** Set *Resource type* to *File upload*, and upload the file, such as *hash.txt*. **5.** Leave *Match criteria* unchanged, as it is already configured by the GO tool (`edm-csv2json`). **6.** Click *OK* to save the EDM template. **7.** Edit the newly created EDM template in the CLI to enter the following command:

```
config dlp exact-data-match
    edit <name>
       set type hash-db
   next
end
```

Currently, this step can only be configured in the CLI.

If you update the CSV or TXT file, you must upload the file again to FortiGate using the *Update file* option. This option is located under *Resource Type* and is only visible after you upload a file to FortiGate using the *File Upload* option.

**To add the URL for the data external feed file in the CLI:**

```
config system external-resource
    edit "Hash EDM"
        set type data
        set resource "https://172.16.200.55/hash.txt"
    next
end
```

**To configure the EDM template in the CLI:**

```
config dlp exact-data-match
    edit "Hash EDM"
        set data "Hash EDM"
        set type hash-db
        end
    next
end
```

<!-- page 3006 -->
### Configure a DLP sensor

Configure a DLP sensor, and select the EDM template.

**To configure a DLP sensor:**

**1.** In *Security Profiles > Data Loss Prevention*, click *Sensor > Create New*. **2.** Specify a name for the DLP sensor, such as `Sensor Hash EDM`. **3.** Click *Add*. The *Select Entries* pane is displayed. **4.** Select *Managed Locally* from the dropdown menu. **5.** From the list, select the desired template, such as *Hash EDM*, and click *Apply*.

**6.** Click *OK*.

**To add the EDM template to a DLP sensor in the CLI:**

```
config dlp sensor
    edit "Sensor Hash EDM"
        config entries
            edit 1
                set dictionary "Hash EDM"
            next
        end
    next
end
```

### Create a DLP profile

In the DLP profile , select the DLP sensor, which references the EDM template.

**To create a DLP profile and select the DLP sensor in the GUI:**

**1.** In *Security Profiles > Data Loss Prevention*, click *Profile > Create New*. **2.** Specify a name for the DLP profile, such as `Profile Hash EDM`. **3.** Click *Create New*. The *New Rule* pane is displayed. **4.** Specify a name for the rule, such as `Rule Hash EDM`.

<!-- page 3007 -->

**5.** Set *Data source type* to *Sensor*, and select the desired sensor, such as *Sensor Hash EDM*. **6.** Set *Action* to *Block*. **7.** Set *Match type* to *Message*. **8.** Select *HTTP-POST* protocol. **9.** Click *OK*. The *New DLP Profile* pane is displayed.

**10.** Click *OK* to save the profile.

**To create a DLP profile and use the DLP sensor in the CLI:**

```
config dlp profile
    edit "Profile Hash EDM"
        set feature-set proxy
        config rule
            edit 1
                set name "Rule Hash EDM"
                set type message
                set proto http-post
                set filter-by sensor
                set sensor "Sensor Hash EDM"
                set action block
            next
        end
    next
end
```

### Add the DLP profile to a firewall policy

**To add the DLP profile to a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Set the *Inspection Mode* to *Proxy-based*. **4.** In the *Security Profiles* section, enable *DLP Profile*, and select the desired profile, such as  *Profile Hash EDM*. **5.** Set *SSL Inspection* to *deep-inspection*. **6.** Configure the other settings as needed. **7.** Click *OK*.

<!-- page 3008 -->

**To add the DLP profile to a firewall policy in the CLI:**

```
config firewall policy
    edit 1
        set name "Internet"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "Profile Hash EDM"
    next
end
```

### Verification

In this verification example, the user message content matches the EDM template. The message contains all three required fields and one field from the optional list. As a result, the message is blocked.

**To verify:**

**1.** A user attempts to post a message through HTTPS to dlptest.ai, and the message content matches the EDM template since it consists of all three required fields and one field from the optional list.

**2.** FortiGate blocks the user's attempt and displays a replacement message.

<!-- page 3009 -->

**3.** FortiGate generates a DLP log.

- In the GUI:

- Raw log:

```
1: date=2026-06-16 time=14:27:05 eventtime=1781645225245838599 tz="-0700"
logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root"
ruleid=1 rulename="Rule Hash EDM" dlpextra="Sensor 'Sensor Hash EDM' matching any: ('Hash
EDM'=1) >= 1; match." filtertype="sensor" filtercat="message" severity="medium" policyid=2
poluuid="342553e4-59ea-51f1-902c-ce532d7a06a3" policytype="policy" sessionid=219843
epoch=2136439991 eventid=1 srcip=13.13.13.13 srcport=57252 srccountry="United States"
srcintf="port2" srcintfrole="undefined" srcuuid="67ceee2a-3dda-51f1-cb0d-33897a4d373f"
dstip=206.47.132.132 dstport=443 dstcountry="Canada" dstintf="port1"
dstintfrole="undefined" dstuuid="67ceee2a-3dda-51f1-cb0d-33897a4d373f" proto=6
service="HTTPS" filetype="unknown" direction="outgoing" action="block"
hostname="dlptest.ai" url="https://dlptest.ai/api/submit-text" agent="Mozilla/5.0 (X11;
Ubuntu; Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0" httpmethod="POST"
referralurl="https://dlptest.ai/" profile="Profile Hash EDM"
```

## DLP examples

The following topics provide examples of DLP:

- Block HTTPS upload traffic that includes credit card information on page 3010

- Log FTP upload traffic with a specific pattern on page 3013

- Block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB on page 3018

- Block HTTPS upload traffic that includes Visa or Mastercard information using evaluation through logical expression on page 3019

- Proximity search on page 3024

- Assign confidence levels in FortiGuard managed DLP dictionaries on page 3028

- FortiData labels on page 3031

- Prevent sensitive token leakage in HTTPS uploads using EDM on page 3039

<!-- page 3010 -->

### Block HTTPS upload traffic that includes credit card information

This configuration will block HTTPS upload traffic that includes credit card information. The predefined data type for credit card is used in the dictionary.

**To block HTTPS upload traffic that includes credit card information in the GUI:**

**1.** Configure the DLP dictionary: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Dictionary* tab, and click *Create New*. **b.** Enter a name (*dic-case1*). **c.** In the *Dictionary Entries* section, click *Create New*. **d.** Set the *Type* to *credit-card* and click *OK*.

**e.** Click *OK*. **f.** Click *OK* to save the dictionary. **2.** Configure the DLP sensor: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, and click *Create New*. **b.** Enter a name (*sensor-case1*). **c.** In the *Sensor Entries* section, click *Add*. The *Select Entries* pane is displayed. **d.** Select *Managed Locally* from the dropdown menu. **e.** Select *dic-case1* and click *Apply*.

**f.** Click *Apply*. **g.** Click *OK* to save the sensor. **3.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Profile* tab, and click *Create New*. **b.** Enter a name (*profile-case1*). **c.** In the *Rules* section, click *Create New*.

<!-- page 3011 -->

**d.** Configure the following settings:

| **Name** | *1* |
|---|---|
| **Sensors** | *sensor-case1* |
| **Severity** | *Medium* |
| **Action** | *Block* |
| **Type** | *File* |
| **File type** | *builtin-patterns* |
| **Protocol** | *HTTP-POST*, *HTTP-GET* |

**e.** Click *OK*. **f.** Click *OK* to save the profile. **4.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *DLP Profile* and select *profile-case1*. **d.** Configure the other settings as needed. **e.** Click *OK*. When a credit card is included in HTTP POST traffic, the file is blocked and a DLP log is generated.

**To block HTTPS upload traffic that includes credit card information in the CLI:**

**1.** Configure the DLP dictionary:

```
config dlp dictionary
    edit "dic-case1"
        config entries
            edit 1
                set type "credit-card"
            next
        end
    next
end
```

<!-- page 3012 -->
**2.** Configure the DLP sensor:

```
config dlp sensor
    edit "sensor-case1"
        config entries
            edit 1
                set dictionary "dic-case1"
            next
        end
    next
end
```

**3.** Configure the DLP profile:

```
config dlp profile
    edit "profile-case1"
        set feature-set proxy
        config rule
            edit 1
                set name "1"
                set proto http-get http-post
                set filter-by sensor
                set file-type 1
                set sensor "sensor-case1"
                set action block
            next
        end
    next
end
```

**4.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set dlp-profile "profile-case1"
        set nat enable
    next
end
```

<!-- page 3013 -->
When a credit card is included in HTTP POST traffic, a replacement message appears because it is blocked. A DLP log is generated.

**Sample log**

From Windows, the following command below can be used to generate a sample log, using the cURL tool to post data, which contains a sample credit card number. See sample-data for sample credit card numbers.

```
# curl –k -d 4024007149133315 https://172.16.200.55/card.doc -o?
1: date=2022-10-26 time=11:25:01 eventtime=1666808700281057923 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulename="1"
dlpextra="builtin-patterns;sensor-case1" filtertype="sensor" filtercat="file" severity="medium"
policyid=1 poluuid="891a526a-51cd-51ed-577a-6505bec88af9" policytype="policy" sessionid=3905
epoch=2143297701 eventid=0 srcip=10.1.100.11 srcport=40370 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="502d2c8e-51cd-51ed-a24e-a091f4ff6fed" dstip=172.16.200.55
dstport=443 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="502d2c8e-51cd-
51ed-a24e-a091f4ff6fed" proto=6 service="HTTPS" filetype="msoffice" direction="outgoing"
action="block" hostname="172.16.200.55" url="https://172.16.200.55/card.doc" agent="curl/7.83.1"
httpmethod="POST" filename="card.doc" filesize=108 profile="profile-case1"
```

### Log FTP upload traffic with a specific pattern

This configuration will log FTP upload traffic with the following patterns:

- keyword = demo

- regex = demo(regex){1,5}

- hex = e6b58be8af95

The dictionary entries have repeat match enabled. The DLP sensor is set so this is repeated five times.

**To log FTP upload traffic that has specific keyword, regex, and hex patterns repeated for five times in the GUI:**

**1.** Configure the DLP dictionary with three entries: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Dictionary* tab, and click *Create New*. **b.** Enter a name (*dic-case2*). **c.** In the *Dictionary Entries* section, click *Create New*. **d.** Set the *Type* to *keyword* and the *Pattern* to *demo*. **e.** Set *Detect duplicate matches* to *As multiple matches*.

<!-- page 3014 -->

**f.** Click *OK*. **g.** Repeat these steps to add dictionary entries for the following (with *Repeats* enabled): **i.** Set the *Type* to *regex* and the *Pattern* to *demo(regex){1,5}*. **ii.** Set the *Type* to *hex* and the *Pattern* to *e6b58be8af95*.

**h.** Click *OK* to save the dictionary. **2.** Configure the DLP sensor: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, and click *Create New*. **b.** Enter a name (*sensor-case2*). **c.** In the *Sensor Entries* section, click *Add*. The *Select Entries* pane is displayed. **d.** Select *Managed Locally* from the dropdown menu. **e.** Select *dic-case2* and click *Apply*.

<!-- page 3015 -->

**f.** Edit the new entry and set the *Number of matches required* to *5*. **g.** Click *OK*. **h.** Click *OK* to save the sensor. **3.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Profile* tab, and click *Create New*. **b.** Enter a name (*profile-case2*). **c.** In the *Rules* section, click *Create New*. **d.** Configure the following settings:

| **Name** | *1* |
|---|---|
| **Sensors** | *sensor-case2* |
| **Severity** | *Medium* |
| **Action** | *Block* |
| **Type** | *File* |
| **File type** | *builtin-patterns* |
| **Protocol** | *FTP* |

<!-- page 3016 -->

**e.** Click *OK*. **f.** Click *OK* to save the profile. **4.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *DLP Profile* and select *profile-case2*. **d.** Configure the other settings as needed. **e.** Click *OK*. **5.** Upload a Word document that contains "demo, demo, demo, demoregexregex," using FTP. A DLP log is generated after the FTP traffic passes.

**To log FTP upload traffic that has specific keyword, regex, and hex patterns repeated for five times in the CLI:**

**1.** Configure the DLP dictionary:

```
config dlp dictionary
    edit "dic-case2"
        config entries
            edit 1
                set type "keyword"
                set pattern "demo"
                set repeat enable
            next
            edit 2
                set type "regex"
                set pattern "demo(regex){1,5}"
                set repeat enable
            next
            edit 3
                set type "hex"
                set pattern "e6b58be8af95"
                set repeat enable
            next
        end
    next
end
```

**2.** Configure the DLP sensor:

```
config dlp sensor
    edit "sensor-case2"
        config entries
            edit 1
                set dictionary "dic-case2"
                set count 5
            next
        end
    next
end
```

<!-- page 3017 -->
**3.** Configure the DLP profile:

```
config dlp profile
    edit "profile-case2"
        set feature-set proxy
        config rule
            edit
1
                set proto ftp
                set filter-by sensor
                set file-type 1
                set sensor "sensor-case2"
                set action block
            next
        end
    next
end
```

**4.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set dlp-profile "profile-case2"
        set nat enable
    next
end
```

**5.** Upload a Word document that contains "demo, demo, demo, demoregexregex," using FTP. A DLP log is generated after the FTP traffic passes.

**Sample log**

```
1: date=2022-10-26 time=12:37:57 eventtime=1666813077679725858 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulename="1"
dlpextra="builtin-patterns;sensor-case2" filtertype="sensor" filtercat="file" severity="medium"
policyid=1 poluuid="891a526a-51cd-51ed-577a-6505bec88af9" policytype="policy" sessionid=6267
epoch=909159520 eventid=0 srcip=10.1.100.11 srcport=52858 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="502d2c8e-51cd-51ed-a24e-a091f4ff6fed" dstip=172.16.200.55
dstport=43411 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="502d2c8e-
51cd-51ed-a24e-a091f4ff6fed" proto=6 service="FTP" filetype="msoffice" direction="outgoing"
action="block" filename="realizedDoc.doc" filesize=26624 profile="profile-case2"
```

<!-- page 3018 -->
### Block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB

FortiGate can detect any file larger than the configured limit. See File size filtering on page 2966 for more information.

This configuration will block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB.

**To block HTTPS download of EXE files and log downloads larger than 500 KB:**

**1.** Configure the DLP file pattern:

```
config dlp filepattern
    edit 3
        set name "case3-exe"
        config entries
            edit "exe"
                set filter-type type
                set file-type exe
            next
        end
    next
end
```

**2.** Configure the DLP profile:

```
config dlp profile
    edit "profile-case3-type-size"
        config rule
            edit 1
                set proto http-get
                set filter-by none
                set file-type 3
                set action block
            next
            edit 2
                set proto http-get
                set filter-by none
                set file-size 500
                set action log-only
            next
        end
    next
end
```

**3.** Add the DLP profile to a firewall policy:

<!-- page 3019 -->

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "custom-deep-inspection"
        set dlp-profile "profile-case3-type-size"
        set logtraffic all
        set nat enable
    next
end
```

**4.** Download an EXE file using HTTPS. The download is blocked, a replacement message appears, and a DLP log is generated.

**Sample log**

```
1: date=2022-02-15 time=11:54:29 eventtime=1644954869682887856 tz="-0800" logid="0954024577"
type="utm" subtype="dlp" eventtype="dlp" level="notice" vd="root" ruleid=2 dlpextra="500 kB"
filtertype="none" filtercat="file" severity="medium" policyid=1 poluuid="905fb604-7ed4-51ec-0853-
79e498591bf8" policytype="policy" sessionid=12082 epoch=901683674 eventid=0 srcip=10.1.100.18
srcport=59520 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="358d0f56-
7ed4-51ec-50f7-a5e4525a641d" dstip=51.81.186.201 dstport=443 dstcountry="United States"
dstintf="port1" dstintfrole="undefined" dstuuid="358d0f56-7ed4-51ec-50f7-a5e4525a641d" proto=6
service="HTTPS" direction="incoming" action="log-only" hostname="2.na.dl.wireshark.org"
url="https://2.na.dl.wireshark.org/win64/Wireshark-win64-3.6.2.exe" agent="curl/7.61.1"
filename="Wireshark-win64-3.6.2.exe" filesize=10502090 profile="profile-case3-type-size"
```

### Block HTTPS upload traffic that includes Visa or Mastercard information using evaluation through logical expression

This example will allow users to create a subset of the existing DLP data type, *credit-card*. It can be very beneficial for an organization that wants to prevent only certain types of credit cards and not all.

This configuration will block HTTPS traffic that includes Visa or Mastercard information. Two dictionary entries with DLP data-type regex are created with custom patterns to match Visa and Mastercard numbers respectively, and a third dictionary entry is created with predefined data type *credit-card*. All three entries are used in the sensor using evaluation via logical expression to further supplement the detection.

In the CLI, evaluation via logical expression can be defined using the command `match-eval`. It is a tool used to combine multiple entries to define an accurate DLP sensor.

<!-- page 3020 -->

**Sample topology**

In this example, a Microsoft Office document with Visa credit card information is sent securely to the receiver using the HTTP POST method. The FortiGate intercepts the traffic using deep inspection and blocks the traffic as it matches the DLP profile configured on this FortiGate.

**To block HTTPS upload traffic that includes Visa or Mastercard credit card information in the GUI:**

**1.** Configure the DLP dictionary: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Dictionary* tab, and click *Create New*. **b.** Create an entry for Visa: **i.** Enter a name (*Finance_Credit_Card_Visa*). **ii.** In the *Dictionary Entries* section, click *Create New*. **iii.** Set the *Type* to *regex*. **iv.** Set *Pattern* to *4[0-9]{12}(?:[0-9]{3})* and click *OK*. **v.** Click *OK* to save the dictionary. **c.** Create an entry for Mastercard: **i.** Enter a name (*Finance_Credit_Card_Mastercard*). **ii.** In the *Dictionary Entries* section, click *Create New*. **iii.** Set the *Type* to *regex*. **iv.** Set *Pattern* to *(?:5[1-5][0-9]{2}|222[1-9]|22[3-9][0-9]|2[3-6][0-9]{2}|27[01][0-9]|2720)[0-9]{12}* and click *OK*. **v.** Click *OK* to save the dictionary. **d.** Create an entry for Credit Card: **i.** Enter a name (*CC_Number*). **ii.** In the *Dictionary Entries* section, click *Create New*. **iii.** Set the *Type* to *credit-card* and click *OK*. **iv.** Click *OK* to save the dictionary. **2.** Configure the DLP sensor: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, and click *Create New*. **b.** Enter a name (*Finance_Credit_Card_High*). **c.** In the *Sensor Entries* section, click *Add*. The *Select Entries* pane is displayed. **d.** Select *Managed Locally* from the dropdown menu. **e.** Select *Finance_Credit_Card_Visa* and click *Apply*. **f.** Repeat the previous step twice to add *Finance_Credit_Card_Mastercard* and *CC_Number* in this order. **g.** Click *OK* to save the sensor. **h.** Edit the newly created sensor. **i.** Set the *Match criteria* to *Custom expression*. **j.** In the *Evaluated by* field, enter *(dict(1) > 0 && dict(3) > 0) || (dict(2) > 0 && dict(3) > 0)*. **k.** Click *OK* to save the sensor.

<!-- page 3021 -->

For the DLP sensor with the *Logical relationship* set to *Evaluate*, *Count* and *Status* of any sensor entry will be ignored.

**3.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Profile* tab, and click *Create New*. **b.** Enter a name (*cc-block*). **c.** In the *Rules* section, click *Create New*. **d.** Configure the following settings:

| **Name** | *1* |
|---|---|
| **Sensors** | *Finance Credit Card High* |
| **Severity** | *Critical* |
| **Action** | *Block* |
| **Type** | *File* |
| **File type** | *builtin-patterns* |
| **Protocol** | *HTTP-POST*, *HTTP-GET* |

**e.** Click *OK*. **f.** Click *OK* to save the profile. **4.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *DLP Profile* and select *cc-block*. **d.** Set *SSL Inspection* to *deep-inspection* to inspect HTTPS traffic. **e.** Configure the other settings as needed. **f.** Click *OK*.

When a Visa or Mastercard credit card is included in HTTP GET or POST traffic, the file is blocked and a DLP log is generated. See the Sample log on page 3023 for details on how to test this configuration.

**To block HTTPS upload traffic that includes Visa or Mastercard credit card information in the CLI:**

**1.** Configure the DLP dictionary:

```
config dlp dictionary
    edit "Finance_Credit_Card_Visa"
        config entries
            edit 1
                set type "regex"
                set pattern "4[0-9]{12}(?:[0-9]{3})"
                set repeat enable
                set comment "Visa"
            next
        end
    next
    edit "Finance_Credit_Card_Mastercard"
        config entries
            edit 1
                set type "regex"
                set pattern "(?:5[1-5][0-9]{2}|222[1-9]|22[3-9][0-9]|2[3-6][0-9]{2}|27[01][0-
9]|2720)[0-9]{12}"
                set repeat enable
                set comment "Mastercard"
            next
        end
    next
    edit "CC_Number"
        config entries
            edit 1
                set type "credit-card"
            next
        end
    next
end
```

<!-- page 3022 -->
To use "?" in a regex pattern, see CLI basics on page 83. This method only supports direct console connection and SSH. It does not support the CLI console in the GUI.

**2.** Configure the DLP sensor:

```
config dlp sensor
    edit "Finance_Credit_Card_High"
        config entries
            edit 1
                   set dictionary "Finance_Credit_Card_Visa"
            next
            edit 2
                set dictionary "Finance_Credit_Card_Mastercard"
            next
            edit 3
                set dictionary "CC_Number"
            next
        end
        set match-type match-eval
        set eval "(dict(1) > 0 && dict(3) > 0) || (dict(2) > 0 && dict(3) > 0)"
    next
end
```

**3.** Configure the DLP profile:

```
config dlp profile
    edit "cc_block"
        set feature-set proxy
        config rule
            edit 1
                set name "1"
                set severity critical
                set proto http-get http-post
                set filter-by sensor
                set file-type 1
                set sensor "Finance_Credit_Card_High"
                set action block
            next
        end
    next
end
```

<!-- page 3023 -->
**4.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "cc_block"
        set nat enable
    next
end
```

When a Visa or Mastercard credit card is included in HTTP GET or POST traffic, a replacement message appears because it is blocked. A DLP log is generated. See the Sample log on page 3023 for details on how to test this configuration.

**Sample log**

From Windows, the following command below can be used to generate a sample log via HTTP POST traffic, using the cURL tool to post data, which contains a sample Visa credit card number. See sample-data for sample credit card numbers.

```
# curl –k -d 4024007149133315 https://192.168.10.13/cc.doc -o?
1: date=2023-03-17 time=15:37:41 eventtime=1679092660998869199 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulename="1"
dlpextra="builtin-patterns;Finance_Credit_Card_High" filtertype="sensor" filtercat="file"
severity="critical" policyid=1 poluuid="26540ed0-ae54-51ed-80eb-89af8af4d53f" policytype="policy"
sessionid=14854 epoch=570215534 eventid=0 srcip=172.20.120.13 srcport=58012 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" srcuuid="3342cb44-9140-51ed-5dbe-8e0787bedeec"
dstip=192.168.10.13 dstport=443 dstcountry="Reserved" dstintf="port3" dstintfrole="wan"
dstuuid="3342cb44-9140-51ed-5dbe-8e0787bedeec" proto=6 service="HTTPS" filetype="msoffice"
direction="incoming" action="block" hostname="192.168.10.13" url="https://192.168.10.13/cc.doc"
agent="curl/7.83.1" httpmethod="POST" filename="cc.doc" filesize=12288 profile="cc-block"
```

<!-- page 3024 -->
### Proximity search

In this example, any HTTPS upload traffic containing both a keyword and a username within a specified proximity can be identified. The FortiGate intercepts this traffic through deep inspection. When HTTPS upload traffic includes both a keyword and a username, which match the criteria defined on the data loss prevention (DLP) profile configured on the FortiGate, the traffic is blocked. This action subsequently generates a DLP log. See Verification on page 3027 for a log sample.

**To block HTTPS upload traffic that match the DLP profile in the GUI:**

**1.** Configure the DLP dictionary: **a.** Go to *Security Profiles > Data Loss Prevention* and select the *Dictionary* tab. **b.** Select *Create New*. **c.** Set *Name* to: *matcharound*. **d.** In the *Dictionary Entries* table, click *Create New*: **i.** Set *Type* to *keyword* **ii.** Set *Pattern* to *user* **iii.** Enable *Case sensitive* **iv.** Click *OK*. **e.** Click *OK*. **f.** Select the newly created dictionary and click *Edit*. **g.** Select *Edit in CLI* and enter the following command: `#set match-around enable` `end` **h.** Close the CLI Console and click *Cancel*.

DLP data types can only be configured in the CLI. See step 2 of To block HTTPS upload traffic that match the DLP profile in the CLI: on page 3025.

**2.** Configure the DLP dictionary: **a.** Go to *Security Profiles > Data Loss Prevention* and select the *Dictionary* tab. **b.** Click *Create New*. **c.** Set *Name* to *username*. **d.** In the *Dictionary Entries* table, click *Create New*: **i.** Set *Type* to *user* **ii.** Click *OK*. **e.** Click *OK*. **3.** Configure the DLP sensor: **a.** Go to *Security Profiles > Data Loss Prevention* and select the *Sensor* tab. **b.** Click *Create New*. **c.** Enter a name *(user)*. **d.** In the *Sensor Entries* section, click *Add*. The *Select Entries* pane is displayed. **e.** Select *Managed Locally* from the dropdown menu. **f.** Select *username* and click *Apply*.

<!-- page 3025 -->

**g.** Click *OK* to save the sensor. **4.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention* and select the *Profile* tab. **b.** Click *Create New*. **c.** Enter a name *(keyword)*. **d.** In the *Rules* section, click *Create New*. **e.** Configure the following settings:

| **Name** | keyword |
|---|---|
| **Data source type** | Sensor |
| **Sensors** | user |
| **Severity** | Critical |
| **Action** | Block |
| **Match Type** | Message |
| **Protocol** | HTTP-POST |

**f.** Click *OK*. **g.** Click *OK* to save the profile. **5.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *DLP Profile* and select *keyword*. **d.** Set *SSL Inspection* to *deep-inspection* to inspect HTTPS traffic. **e.** Configure the other settings, as needed. **f.** Click *OK*.

**To block HTTPS upload traffic that match the DLP profile in the CLI:**

**1.** Configure the DLP dictionary:

```
config dlp dictionary
    edit "matcharound"
        set match-around enable
        config entries
            edit 1
                set type "keyword"
                set pattern "user"
                set ignore-case enable
            next
        end
    next
end
```

<!-- page 3026 -->
**2.** Configure the DLP data type:

```
config dlp data-type
    edit "user"
        set pattern "\\b[a-zA-Z]{6,12}\\b"
        set verify "(?<=@)\\w+"
        set match-around "matcharound"
        set look-back 13
        set match-back 15
    next
end
```

The pattern specified using the `set pattern` command, is designed to match any word, irrespective of case sensitivity, that contains between 6 and 12 characters. On the other hand, the pattern specified using the `set verify` command employs a positive lookbehind assertion. This assertion checks for the presence of the *@* symbol preceding the word, without including it in the match. This is a feature supported in PCRE but not in Hyperscan. For a match to occur, the content must satisfy all parameters defined in the DLP Data type.

**3.** Configure the DLP dictionary:

```
config dlp dictionary
    edit "username"
        config entries
            edit 1
                set type "user"
            next
        end
    next
end
```

**4.** Configure the DLP sensor:

```
config dlp sensor
    edit "user"
        config entries
            edit 1
                set dictionary "username"
            next
        end
    next
end
```

**5.** Configure the DLP profile:

```
config dlp profile
    edit "keyword"
        set feature-set proxy
        config rule
            edit 1
                set name "keyword"
                set severity critical
                set type message
                set proto http-post
                set filter-by sensor
                set sensor "user"
                set action block
            next
        end
    next
end
```

<!-- page 3027 -->
**6.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set name "keyword"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "keyword"
        set logtraffic all
        set nat enable
    next
end
```

### Verification

**1.** Visit https://dlptest.ai/http-post/com. **2.** Enter any phrase that will match the DLP profile configured on the FortiGate and click *Submit*. Example: user: @kikinaynay **3.** Verify that the replacement message indicates the transfer attempt has been blocked. **4.** Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords: `1: date=2024-05-17 time=13:12:33 eventtime=1715908352455559762 tz="+1200"` `logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root"` `ruleid=1 rulename="keyword" dlpextra="Sensor 'user' matching any: ('username'=1) >= 1;` `match." filtertype="sensor" filtercat="message" severity="critical" policyid=1` `poluuid="8abe7a4e-08ae-51ef-edb0-45c05b514641" policytype="policy" sessionid=18462` `epoch=1293108816 eventid=1 srcip=13.13.13.13 srcport=64341 srccountry="United States"` `srcintf="port2" srcintfrole="undefined" srcuuid="6e01eac6-a97d-51ed-5220-dac5db63d2ca"`

<!-- page 3028 -->

`dstip=35.209.95.242 dstport=443 dstcountry="United States" dstintf="port1"` `dstintfrole="wan" dstuuid="6e01eac6-a97d-51ed-5220-dac5db63d2ca" proto=6 service="HTTPS"` `filetype="N/A" direction="outgoing" action="block" hostname="dlptest.ai"` `url="https://dlptest.ai/http-post/" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)` `AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36" httpmethod="POST"` `referralurl="https://dlptest.ai/http-post/" profile="keyword"`

### Assign confidence levels in FortiGuard managed DLP dictionaries

Users can select a FortiGuard dictionary with varying confidence levels based on their specific requirements.

- The high level provides maximum precision to minimize false positives.

- The medium level balances match quantity and precision.

- The low level captures the most matches, but may result in more false positives.

A valid DLP license is required to obtain the latest package. When applying a FortiGuard built-in dictionary to a custom sensor, the dictionary with the highest confidence level is selected by default.

**Use case examples**

In these use case examples, various Canadian Social Insurance Number (SIN) formats are tested at different confidence levels using different protocols.

|  | **Low Confidence** | **Medium Confidence** | **High Confidence** |
|---|---|---|---|
| **SIN format** | **Matching criteria:** **regular expression, data** **validation** | **Matching criteria:** **regular expression, data** **validation SIN format** **validation** | **Matching criteria:** **regular expression, data** **validation, SIN format** **validation, Match-** **around data** |
| 815489034 | match | does not match | does not match |
| 193849270 | match | match | does not match |
| sin# 193849270 | match | match | match |

**To verify that a FortiGuard dictionary with the low confidence level will block matching message through an HTTPS post:**

**1.** Configure a DLP profile with a DLP sensor that uses the Canadian SIN card dictionary (`fg-can-natl_id-sin-dict`) DLP dictionary with the *Confidence level* set to *Low* and then use the profile in a policy.

<!-- page 3029 -->

**2.** Test that an HTTPS message containing a SIN is blocked. DLP Test > HTTPS Post can be used to send a test message. The message is blocked:

**3.** Go to *Log & Report > Security Events* and view the *Data Loss Prevention* logs matching the *can-natl_id-sin-* *dict-low* dictionary. **4.** Check the raw logs:

```
1: date=2024-05-29 time=16:55:27 eventtime=1717026926501493215 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 rulename="sensor_
can_sin_low" dlpextra="Sensor 'sensor_can_sin_low' matching any: ('g-fg-can-natl_id-sin-dict-
low'=1) >= 1; match." filtertype="sensor" filtercat="message" severity="medium" policyid=1
poluuid="a084e3dc-1d48-51ef-5286-940d89557186" policytype="policy" sessionid=64304
epoch=2100732550 eventid=1 srcip=10.1.100.241 srcport=34184 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" srcuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988"
dstip=35.209.95.242 dstport=443 dstcountry="United States" dstintf="port1"
dstintfrole="undefined" dstuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" proto=6 service="HTTPS"
filetype="N/A" direction="outgoing" action="block" hostname="dlptest.ai"
url="https://dlptest.ai/https-post/" agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36
(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36" httpmethod="POST"
referralurl="https://dlptest.ai/https-post/" profile="customer_can_sin"
```

<!-- page 3030 -->
**To verify that a FortiGuard dictionary with medium confidence level will block matching message through a FTPS post:**

**1.** Configure a DLP profile with a DLP sensor that uses the Canadian SIN card dictionary (`fg-can-natl_id-sin-dict`) DLP dictionary with the *Confidence level* set to *Medium* and then use the profile in a policy. **2.** Test that posting a file that contains `193849270` is blocked.

**3.** Go to *Log & Report > Security Events* and view the *Data Loss Prevention* logs matching the *can-natl_id-sin-* *dict-med* dictionary.

<!-- page 3031 -->

**4.** Check the raw logs:

```
1: date=2024-05-29 time=17:43:38 eventtime=1717029818309788622 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=2 rulename="sensor_
can_sin_med" dlpextra="Sensor 'sensor_can_sin_mid' matching any: ('g-fg-can-natl_id-sin-dict-
med'=1) >= 1; match." filtertype="sensor" filtercat="file" severity="medium" policyid=1
poluuid="a084e3dc-1d48-51ef-5286-940d89557186" policytype="policy" sessionid=65893
epoch=2100732638 eventid=0 srcip=10.1.100.241 srcport=37561 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" srcuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988"
dstip=172.16.200.175 dstport=33065 dstcountry="Reserved" dstintf="port1"
dstintfrole="undefined" dstuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" proto=6 service="FTPS"
filetype="unknown" direction="outgoing" action="block" filename="can_sin_med.txt" filesize=10
profile="customer_can_sin"
```

**To verify that the FortiGuard dictionary with a high confidence level will block matching message through an SMTP post:**

**1.** Configure a DLP profile with a DLP sensor that uses the Canadian SIN card dictionary (`fg-can-natl_id-sin-dict`) DLP dictionary with the *Confidence level* set to *High* and then use the profile in a policy. **2.** Test that sending email with an attached file that contains `sin# 193849270` is blocked. **3.** Go to *Log & Report > Security Events* and view the *Data Loss Prevention* logs matching the *can-natl_id-sin-* *dict-high* dictionary. **4.** Check the raw logs:

```
1: date=2024-05-30 time=11:37:18 eventtime=1717094238851929893 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=3 rulename="sensor_
can_sin_high" dlpextra="Sensor 'sensor_can_sin_high' matching any: ('g-fg-can-natl_id-sin-
dict-high'=1) >= 1; match." filtertype="sensor" filtercat="file" severity="medium" policyid=1
poluuid="a084e3dc-1d48-51ef-5286-940d89557186" policytype="policy" sessionid=96838
epoch=1455065196 eventid=2 srcip=10.1.100.171 srcport=51141 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" srcuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988"
dstip=172.16.200.175 dstport=25 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined"
dstuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" proto=6 service="SMTP" filetype="unknown"
direction="outgoing" action="block" from="johndoe@example.com" to="smithwhite@example.com"
sender="emailuser1@qa.fortinet.com" recipient="emailuser2@qa.fortinet.com" subject="Canadian
SIN" attachment="yes" filename="sin.txt" filesize=70 profile="customer_can_sin"
```

### FortiData labels

When FortiData and FortiGate are integrated, you can use FortiData labels for DLP processing in FortiGate proxy-based firewall policies. For information about integrating FortiData with FortiGate, see Connecting to FortiData on page 4939.

FortiData is used to create labels by discovering, classifying, and labeling files with sensitive in your file storage system. See the *FortiData Administration Guide* for information.

Once FortiData labels are created, you can configure DLP labels in FortiOS, reference the FortiData labels in a DLP profile, and then apply the DLP profile to a proxy-based firewall policy.

<!-- page 3032 -->

**To use FortiData labels in FortiOS:**

**1.** Configure a DLP label of the FortiData type:

```
config dlp label
    edit "fortidata"
        set type fortidata
        config entries
            edit 1
                set fortidata-label-name "Critical"
            next
        end
    next
end
```

**2.** Reference the FortiData DLP label in your DLP profile:

```
config dlp profile
    edit "fortidata"
        set feature-set proxy
        config rule
            edit 1
                set proto
                set filter-by label
                set name fortidata
                set action block
            next
        end
    next
end
```

**3.** Apply your DLP profile into a proxy-based firewall policy on your FortiGate to scan your traffic and detect any data loss based on the label of your document.

```
config firewall policy
    edit 1
        set inspection-mode proxy
        set dlp-profile fortidata
    next
end
```

### Example

This example describes how to use following FortiData labels in FortiOS DLP processing: health-care, credit-card, and python-source-code.

A file server is configured, and labels are selected in FortiData. FortiData scans the file server and applies labels to matching files.

<!-- page 3033 -->

Following is an example FortiData file source with the labels health-care, credit-card, and python-source-code. Only the *health-care* label is visible in the screen shot:

The next step is to configure FortiGate to use the FortiData labels. See Configuring FortiGate to use FortiData labels on page 3033.

With FortiData and FortiGate configured, the labels can be used for DLP processing in FortiGate policies. The results of DLP processing are described in the following example scenarios:

- Scenario 1: FortiData error action on page 3035

- Scenario 2: DLP action quarantine on page 3036

- Scenario 3: DLP action monitor on page 3038

**Configuring FortiGate to use FortiData labels**

Configure the following FortiData labels in FortiOS: health-care, credit-card, and python-source-code.

<!-- page 3034 -->

**To configure FortiGate to use FortiData labels:**

**1.** In FortiOS, configure DLP FortiData labels:

```
config dlp label
    edit "fortidata-label"
        set type fortidata
        config entries
            edit 1
                set fortidata-label-name "python-source-code"
            next
            edit 2
                set fortidata-label-name "credit-card"
            next
            edit 3
                set fortidata-label-name "health-care"
            next
        end
    next
end
```

**2.** Configure a DLP profile: In this example, `action` is set to `block`, and `fortidata-error-action` is set to `block`:

```
config dlp profile
    edit "fortidata-sensitive"
        set feature-set proxy
        config rule
            edit 1
                set type file
                set proto http-get http-post ftp
                set filter-by label
                set label "fortidata-label"
                set action block
            next
        end
        set fortidata-error-action block
    next
end
```

**3.** Create a firewall policy:

```
config firewall policy
    edit 1
        set uuid 19e776e0-5c63-51f0-9d68-3053988cbc21
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set dlp-profile "fortidata-sensitive"
        set nat enable
    next
end
```

<!-- page 3035 -->
**Scenario 1: FortiData error action**

This scenario demonstrates what happens when the FortiGate DLP profile has `fortidata-error-action` set to `block`, and the FortiData query fails.

When the user attempts to post a `PythonScript.py` file through FTPS and the FortiData query fails, FortiGate blocks the attempt with an error message.

The following screen shot shows the `PythonScript.py` file has been blocked:

A DLP log with block action is generated on FortiGate, and you can view the log in the GUI on the *Log & Report* *> Security Events > Data Loss Prevention* pane:

<!-- page 3036 -->

You can also view the log in the CLI:

```
30: date=2025-07-06 time=17:55:24 eventtime=1751849724254438363 tz="-0700" logid="0956024581"
type="utm" subtype="dlp" eventtype="dlp-error" level="warning" vd="vdom1" error="fortidata"
dlpextra="internal_error" policyid=1 poluuid="8a20ddd4-5abf-51f0-3fcd-80a21a2eac18"
policytype="policy" sessionid=3142 epoch=0 eventid=0 srcip=10.1.100.241 srcport=58837
srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="5146e274-5abf-51f0-48e4-
5a4728500b83" dstip=172.16.200.175 dstport=40325 dstcountry="Reserved" dstintf="port1"
dstintfrole="undefined" dstuuid="5146e274-5abf-51f0-48e4-5a4728500b83" proto=6 service="FTPS"
filetype="python" direction="outgoing" action="block" filename="PythonScript.py" filesize=4493
profile="fortidata-sensitive"
```

**Scenario 2: DLP action quarantine**

This scenario demonstrates what happens when the FortiGate DLP profile has `action` set to `quarantine-ip`:

```
config dlp profile
    edit "fortidata-sensitive"
        set feature-set proxy
        config rule
            edit 1
                set proto http-get http-post ftp ssh
                set filter-by label
                set label "fortidata-label"
                set action quarantine-ip
            next
        end
    next
end
```

<!-- page 3037 -->
When the user attempts to post a `PythonScript.py` file through dlptest.ai that matches `python-source-code` FortiData label, FortiGate blocks the file and quarantines the IP:

In FortiGate, the client is banned:

The client cannot ping the server through FortiGate:

A DLP log with quarantine-ip action is generated on FortiGate, and you can view the log in the GUI on the *Log &* *Report > Security Events > Data Loss Prevention* pane:

<!-- page 3038 -->

You can view the log in the CLI:

```
1: date=2025-07-08 time=19:15:09 eventtime=1752027309617342049 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 dlpextra="fortidata-
label" filtertype="label" filtercat="file" severity="medium" policyid=1 poluuid="19e776e0-5c63-
51f0-9d68-3053988cbc21" policytype="policy" sessionid=3465 epoch=2033454601 eventid=1
srcip=10.1.100.241 srcport=37258 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="dea915de-5c62-51f0-b993-090ad249da82" dstip=206.47.132.132 dstport=443
dstcountry="Canada" dstintf="port1" dstintfrole="undefined" dstuuid="dea915de-5c62-51f0-b993-
090ad249da82" proto=6 service="HTTPS" filetype="python" direction="outgoing" action="quarantine-
ip" hostname="dlptest.ai" url="https://dlptest.ai/api/upload-file" agent="Mozilla/5.0 (X11;
Ubuntu; Linux x86_64; rv:139.0) Gecko/20100101 Firefox/139.0" httpmethod="POST"
referralurl="https://dlptest.ai/" filename="PythonScript.py" filesize=4597 profile="fortidata-
sensitive"
```

**Scenario 3: DLP action monitor**

This scenario demonstrates what happens when the FortiGate DLP profile has `action` set to `monitor`:

```
config dlp profile
    edit "fortidata-sensitive"
        set feature-set proxy
        config rule
            edit 1
                set proto http-get http-post ftp ssh
                set filter-by label
                set label "fortidata-label"
                set action monitor
            next
        end
    next
end
```

<!-- page 3039 -->
When the user attempts to post a file (`mastercard.docx`) that matches a FortiData label, FortiGate passes the file through.

User secure copy to upload the `mastercard.docx` file to the server:

A DLP log with log-only action is generated on FortiGate, and you can view the log in the GUI on the *Log &* *Report > Security Events > Data Loss Prevention* pane

You can view the log in the CLI:

```
1: date=2025-07-08 time=18:59:45 eventtime=1752026384529707336 tz="-0700" logid="0954024577"
type="utm" subtype="dlp" eventtype="dlp" level="notice" vd="vdom1" ruleid=1 dlpextra="fortidata-
label" filtertype="label" filtercat="file" severity="medium" policyid=1 poluuid="19e776e0-5c63-
51f0-9d68-3053988cbc21" policytype="policy" sessionid=3045 epoch=2033454538 eventid=0
srcip=10.1.100.241 srcport=45930 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="dea915de-5c62-51f0-b993-090ad249da82" dstip=172.16.200.175 dstport=22
dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="dea915de-5c62-51f0-b993-
090ad249da82" proto=6 service="SSH" subservice="SCP" filetype="msofficex" direction="outgoing"
action="log-only" filename="mastercard.docx" filesize=12604 profile="fortidata-sensitive"
```

### Prevent sensitive token leakage in HTTPS uploads using EDM

Exact Data Matching (EDM) enables precise matching of patterns or keywords from a predefined dataset, ensuring high accuracy. FortiGate can be configured to reference external resources containing lists of sensitive tokens, such as AWS Access Keys, JWTs (JSON Web Tokens), OAuth tokens, or other application secrets, that

<!-- page 3040 -->

are used in your organization. These resources are dynamically synchronized and periodically updated, so any changes are automatically imported by FortiOS.

This configuration helps prevent accidental or intentional leakage of API keys, authentication tokens, or other secrets by blocking any code snippet containing these values when users attempt to upload files to external platforms such as GitHub, GitLab, or cloud storage services.

In this example, a file containing an AWS access token is being uploaded to an external GitHub repository using the HTTP POST method. FortiGate intercepts the traffic through deep inspection and blocks the upload because it matches the DLP profile configured on the device. This ensures that sensitive credentials, such as AWS Access Tokens, are not accidentally or intentionally leaked outside the organization.

**To block HTTPS upload traffic that includes AWS access tokens in the GUI:**

**1.** 1. Ensure that *Data Loss Prevention* is enabled: **a.** Go to *System > Feature Visibility*. **b.** Search for and enable *Data Loss Prevention*. **c.** Click *Apply*. **2.** Create an EDM template with matching criteria: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *EDM Template* tab, and click *Create New*. **b.** Enter a name for the template, such as *AWS API Tokens*. **c.** Set *Resource type* to *External feed*, and set *External feed URL* to the location of the file on the external server, such as *https://13.13.13.13/aws_api_tokens.csv*. **d.** Click *+All of these fields* to pair the column index of patterns with a DLP data type. In this example, column 1 in the external resource file contains the patterns for the edm-keyword data type. **e.** Click *OK*. **f.** Edit the DLP EDM template and click *View Entries* to view the data entries in the field.

<!-- page 3041 -->

**3.** Configure a DLP sensor for the EDM template: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, and click *Create New*. **b.** Enter a name for the DLP sensor, such as *AWS API Sensor*. **c.** In the *Sensor Entries* table, click *Add*. **d.** In the drop-down list, select *Managed Locally*. **e.** Select *AWS API Tokens* then click *Apply*. **f.** Click *OK*. **4.** Create a DLP profile and select the DLP sensor for the EDM template: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Profile* tab, and click *Create New*. **b.** Enter a name for the DLP profile, such as *AWS API Profile*. **c.** In the *Rules* tables, click *Create New*. **d.** Enter a name for the rule, such as *AWS API Rule*. **e.** Configure the following, then click *OK*.

| **Field** | **Value** |
|---|---|
| Type | Sensor |
| Sensors | AWS API Sensor |
| Severity | Critical |
| Action | Block |
| Match type | File |
| File type | (leave blank) |
| Protocol | HTTP-POST |

**f.** Click *OK*. **5.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. and click *Create New*. **b.** Set *Inspection mode* to *Proxy-based*. **c.** Under *Security Profiles*, enable *DLP Profile* and select *AWS API Profile*. **d.** Set *SSL inspection* to *deep-inspection*. **e.** Configure the other settings as needed. **f.** Click *OK*.

<!-- page 3042 -->

**To block HTTPS upload traffic that includes AWS access tokens in the CLI:**

**1.** Create an EDM template with matching criteria:

```
config dlp exact-data-match
    edit "AWS API Tokens"
        set data "AWS API Tokens"
        config columns
            edit 1
                set type "edm-keyword"
            next
        end
    next
end
```

**2.** Configure a DLP sensor for the EDM template:

```
config dlp sensor
    edit "AWS API Sensor"
        config entries
            edit 1
                set dictionary "AWS API Tokens"
            next
        end
    next
end
```

**3.** Create a DLP profile and select the DLP sensor for the EDM template:

```
config dlp profile
    edit "AWS API Profile"
        set feature-set proxy
        config rule
            edit 1
                set name "AWS API Profile"
                set severity critical
                set proto http-post
                set filter-by sensor
                set sensor "AWS API Sensor"
                set action block
            next
        end
    next
end
```

**4.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set name "AWS_Token_Block"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "AWS API Profile"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 3043 -->
**To verify the configuration:**

**1.** A developer attempts to upload a file containing AWS access tokens through HTTPS to github.com, and the file content matches the EDM template.

**2.** FortiGate blocks the user's attempt and displays an error message:

**3.** FortiGate generates a DLP log:

<!-- page 3044 -->

1: date=2025-11-14 time=11:51:00 eventtime=1763077860331286861 tz="+1200" logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 **rulename="AWS API** **Profile" dlpextra="Sensor 'AWS API Sensor' matching any: ('AWS API Tokens'=1) >= 1; match."** filtertype="sensor" filtercat="file" severity="critical" policyid=1 poluuid="3c57da8c-c0de-51f0-6f4a-95b898d269b3" policytype="policy" sessionid=28834 epoch=834063557 eventid=1 srcip=10.10.10.10 srcport=53912 srccountry="United States" srcintf="port2" srcintfrole="undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=140.82.113.21 dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" proto=6 **service="HTTPS" filetype="python"** direction="outgoing" **action="block"** hostname="objects-origin.githubusercontent.com" url="https://objects-origin.githubusercontent.com/github-production-upload-manifest-file-7fdce7" agent="Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0" **httpmethod="POST" referralurl="https://github.com/" filename="pochiya.py"** filesize=2338 **profile="AWS API Profile"**

### DLP with OCR-based content analysis

OCR converts text in images, such as scans and screenshots, into machine-readable content for inspection.

Data Loss Prevention (DLP) can use OCR to analyze this extracted data and apply DLP matching rules to enforce data protection policies. This enables real-time identification and blocking of sensitive information in visual content that bypasses traditional text-based inspection, reducing data exfiltration risk and associated impacts.

OCR scanning requires a valid FortiGuard DLP license. Without a license, OCR scanning cannot be enabled.

### CLI syntax

The following commands can be used to configure OCR:

```
config dlp settings
    config ocr
        set scan {enable | disable}
        set confidence <integer>
        set max-file-size <integer>
        set filetype-ignore-list <name>
    end
end
```

| **Command** | **Description** |
|---|---|
| `scan {enable \| disable}` | Enable/disable OCR conversion of images for DLP content scanning. |
| **Command** | **Description** |
| `confidence <integer>` | Minimum confidence threshold for the OCR converted content to be scanned (0 - 100, default = 80). |
| `max-file-size <integer>` | Maximum file size for an image to be a candidate for OCR conversion in kilobytes (0 - 4193280, 0 = unlimited). |
| `filetype-ignore-list` `<name>` | List of file types to be exempt from OCR scanning. |

<!-- page 3045 -->

### OCR example

When utilizing commonly-used SSL-encrypted protocols, such as HTTPS, SMTPS, POP3S, IMAPS, and FTPS, SSL inspection must be set to Deep Inspection. See Deep inspection for more information.

The client machine must also have the corresponding deep inspection Certificate Authority (CA) certificate installed.

This configuration inspects image content within HTTPS and WebSocket traffic using OCR. Extracted text is analyzed by the DLP policy to detect sensitive data and enforce the configured action.

In this example, a user uploads a scanned expense receipt to an LLM application (such as ChatGPT) to extract and summarize reimbursement details. The receipt contains sensitive information, including full credit card numbers and transaction data, embedded only within the image. Without OCR inspection, this content could pass undetected and be exposed externally. With OCR enabled, FortiGate extracts the text from the image, allowing the DLP sensor to identify credit card patterns, block the upload, and log the event.

**To block HTTPS upload traffic that includes credit card information:**

**1.** Configure the OCR settings: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, and click *Settings*. **b.** OCR is enabled by default when licensed. It is grayed out if unlicensed. **c.** Configure other parameters as required. In this example, all parameters are left at their default values. **d.** Click *Apply* to save the settings. **2.** Configure the DLP dictionary: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Dictionary* tab, and click *Create New*. **b.** Enter a name (*ocr_cc_dict*). **c.** In the *Dictionary Entries* section, click *Create New*. **d.** Set the *Type* to *credit-card* and click *OK*. **e.** Click *OK* to save the dictionary.

<!-- page 3046 -->

**3.** Configure the DLP sensor: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, and click *Create New*. **b.** Enter a name (*ocr_cc_sensor*). **c.** In the *Sensor Entries* section, click *Add*. The *Select Entries* pane is displayed. **d.** Select *Managed Locally* from the dropdown menu. **e.** Select *ocr_cc_dict* and click *Apply*. **f.** Click *OK* to save the sensor. **4.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Profile* tab, and click *Create New*. **b.** Enter a name (*ocr_cc_profile*). **c.** In the *Rules* section, click *Create New*. **d.** Configure the following settings:

| **Name** | ocr_cc_rule |
|---|---|
| **Sensors** | ocr_cc_sensor |
| **Severity** | Critical |
| **Action** | Block |
| **Type** | File |
| **File type** | Not specified (no file type filtering is applied; all file types, including unknown, are matched) |
| **Protocol** | HTTP-POST, WebSocket |

**e.** Click *OK*. **f.** Click *OK* to save the profile. **5.** Add the DLP profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enter a name (*ocr_cc_policy*). **c.** Set the *Inspection Mode* to *Proxy-based*. **d.** In the *Security Profiles* section, enable *DLP Profile* and select *ocr_cc_profile*. **e.** Set *SSL inspection* to *deep-inspection*. **f.** Configure the other settings as needed. **g.** Click *OK* to save the policy. **h.** Drag the *ocr_cc_policy* to the desired position in the policy list.

Alternatively, use these commands to configure OCR settings and create a dictionary, sensor, profile, and policy from the CLI:

**1.** Configure the OCR settings:

```
  config dlp settings
     config ocr
         set scan enable
         set confidence 80
       set max-file-size 0
end
```

<!-- page 3047 -->
**2.** Configure the DLP dictionary:

```
config dlp dictionary
    edit "ocr_cc_dict"
        config entries
            edit 1
                set type "credit-card"
                set repeat enable
            next
        end
    next
end
```

**3.** Configure the DLP sensor:

```
config dlp sensor
    edit "ocr_cc_sensor"
        config entries
            edit 1
                set dictionary "ocr_cc_dict"
            next
        end
    next
end
```

**4.** Configure the DLP profile:

```
config dlp profile
    edit "ocr_cc_profile"
        set feature-set proxy
        config rule
            edit 1
                set name "ocr_cc_rule"
                set severity critical
                set proto http-post websocket
                set filter-by sensor
                set sensor "ocr_cc_sensor"
                set action block
            next
        end
    next
end
```

**5.** Add the DLP profile to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "ocr_cc_profile"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 3048 -->
Firewall policies are evaluated from top to bottom. In the CLI, use the `move <policy-id>` `before|after <policy-id>` command to adjust policy order. For example, `move 3 before 2` or `move` `3 after 2`.

**Verification**

**1.** Visit https://chat.openai.com. **2.** Upload the receipt that contains sensitive information, including full credit card numbers.

**3.** Verify that the request failed and an error was generated. **4.** Review the log that was generated when the attempt was made to send an HTTP POST request containing credit card numbers:

```
1: date=2026-05-27 time=10:54:29 eventtime=1779904468355319755 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulename="ocr_cc_
rule" dlpextra="Sensor 'ocr_cc_sensor' matching any: ('ocr_cc_dict'=5) >= 1; match."
ocrconfidence=81 filtertype="sensor" filtercat="file" severity="critical" policyid=2
poluuid="342553e4-59ea-51f1-902c-ce532d7a06a3" policytype="policy" sessionid=20132
epoch=878621256 eventid=1 srcip=13.13.13.13 srcport=35368 srccountry="United States"
srcintf="port2" srcintfrole="undefined" srcuuid="67ceee2a-3dda-51f1-cb0d-33897a4d373f"
dstip=104.18.43.204 dstport=443 dstcountry="United States" dstintf="port1"
dstintfrole="undefined" dstuuid="67ceee2a-3dda-51f1-cb0d-33897a4d373f" proto=6 service="HTTPS"
filetype="png" direction="outgoing" action="block"
hostname="sdmntprsoutheastus3.oaiusercontent.com"
url="https://sdmntprsoutheastus3.oaiusercontent.com/files/00000000-79f8-720c-81da-
9f3f74b4a87a/raw?se=2026-05-27T17:59:27Z&sp=w&sv=2026-02-06&sr=b&scid=13ed48e4-157e-4791-bdb8-
cab4374fe7f2&skoid=78501c7f-f65d-4e8d-9110-bed29e1beb41&sktid=a48cca56-e6da-484e-a814-
9c849652bcb3&skt=2026-05-26T23:40:28Z&ske=2026-05-28T23:40:28Z&sks=b&skv=2026-02-
06&sig=KvPJg%2BwMbP6d90Ja0C3Aw6U81IOkaJN629Rx8r29CUs%3D" agent="Mozilla/5.0 (X11; Ubuntu;
Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0" httpmethod="PUT"
referralurl="https://chatgpt.com/" filename="raw" filesize=91256 profile="ocr_cc_profile"
```

<!-- page 3049 -->
