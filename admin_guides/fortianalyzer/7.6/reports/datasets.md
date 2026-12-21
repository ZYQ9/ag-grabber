---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Reports"
title: "Datasets"
pages: [487, 493]
---

# Datasets

<!-- page 487 -->

Use the Datasets pane to create, edit, and manage your datasets.

## Creating datasets

FortiAnalyzer datasets are collections of data from logs for monitored devices. Charts and macros reference datasets. When you generate a report, the datasets populate the charts and macros to provide data for the report.

FortiAnalyzer has many predefined datasets that you can use right away. You can also create your own custom datasets. An easy way to build a custom query is to copy and modify a predefined dataset's query.

**To create a new dataset:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > Datasets*, and click *Create New*. **3.** In the *Create Dataset* pane, provide the required information for the new dataset.

| **Name** | Enter a name for the dataset. |
|---|---|
| **Log Type** | Select a log type from the dropdown list. Below is a list of the available log types based on device. • **FortiGate**: *Application Control*, *Intrusion Prevention*, *Content* , *Data* *Loss Prevention*, *DNS*, *Email Filter*, *Event*, *FortiClient System Event*, *FortiClient Security Event*, *FortiClient Traffic*, *File Filter*, *GTP*, *Vulnerability Scan*, *Protocol*, *Security*, *SSH*, *SSL*,*Traffic*, *Antivirus*, *VoIP*, *Web Application Firewall*, *Web Filter*, and *Local Event*. • **FortiMail**: *Email Filter*, *Event*, *History*, and *Antivirus*. • **FortiAnalyer**: *Application*, *Event*, and *Local Event*. • **FortiWeb**: *Attack* , *Event*, and *Traffic*. |
|  | • **FortiCache**: *Application Control*, *Intrusion Prevention*, *Content* , *Data Loss Prevention*, *Email Filter*, *Event*, *Vulnerability Scan*, *Traffic*, *Antivirus*, *VoIP*, and *Web Filter*. • **FortiClient**: *FortiClient System Event*, *FortiClient Security Event*, *FortiClient Traffic*, and *SIEM*. • **Syslog**: *Syslog*. • **FortiManager**: *Application* and *Event*. • **FortiSandbox**: *Event*, *Malware*, and *Network Alerts*. • **FortiDDoS**: *Intrusion Prevention* and *Event*. • **FortiAuthenticator**: *Event*. • **FortiProxy**: *Application Control*, *Intrusion Prevention*, *Data Loss* *Prevention*, *DNS*, *Email Filter*, *Event*, *File Filter*, *Protocol*, *SSH*, *SSL*, *Traffic*, *Antivirus*, *VoIP*, *Web Application Firewall*, and *Web Filter*. • **FortiNAC**: *Asset* and *Event*. • **FortiFirewall**: *DNS*, *Event*, *File Filter*, *GTP*, *SSH*, *SSL*, and *Traffic*. • **FortiSOAR**: *Event* • **FortiADC**: *Intrusion Prevention*, *Event*, and *Traffic*. • **FortiDeceptor**: *Event*. • **FortiAP**: *Application Control*, and *Web Filter*. • **FortiNDR**: *Attack*, *Event*, and *NDR*. • **FortiIsolator**: *Event* and *Traffic*. • **FortiEDR**: *Event*. • **FortiPAM**: *Data Loss Prevention*, *Event*, *Protocol*, *Secret Events &* *Videos*, *SSH*, *Traffic*, *Antivirus*, *Zero-Trust Network Access*. • **FortiCASB**: *Data Loss Prevention*. • **FortiToken**: *Event*. • **FortiSRA**: *Data Loss Prevention*, *Event*, *Protocol*, *Secret*, *SSH*, *Traffic*, *Antivirus*, *Zero-Trust Network Access*. • **Fabric**: *Normalized*. |
| **Query** | Enter the SQL query used for the dataset. While entering SQL in the query field, automatic suggestions are provided that offer a list of possible commands, table names, log fields, and more to use in your query. |
| **Validate** | Click *Validate* to validate the entered SQL query. If any errors are present in the query, the details of the error are displayed below, otherwise the message will display *OK*. |
| **Analyze Query** | Click *Analyze Query* to perform a detailed analysis on the SQL query. *Analyze Query* displays the original SQL query, the transformed SQL query (if applicable), and the SQL validation results. This function also allows users to view the hcache query that is used when a report using this dataset has enabled the auto-cache option for faster report generation. For more information on hcache, see How auto- cache works on page 448 |
| **Format** | Click *Format* to automatically format the entered SQL query, making it easier to read, update, and detect errors. |
| **Variables** | Click the *Add* button to add variable, expression, and description information. If added, the expression for the variable will be used when configuring filters for reports that use this dataset. For example, if *Variable* = *User* *(user)* and *Expression = coalesce(nullifna(`user`), ipstr(`srcip`))*, then the expression will be used when *User (user)* is selected as the *Log Field* in a report's filter. See Filtering report output on page 462. |
| **Test** | Click to test the SQL query before saving the dataset configuration. Click *Stop* to end a test in progress. |

| **Time Period** | Use the dropdown list to select a time period. When selecting *Custom*, enter the start date and time, and the end date and time. |
|---|---|
| **Devices** | Select *All Devices* or *Specify* to select specific devices to run the SQL query against. Click the *Select Device* button to add multiple devices to the query. |

<!-- page 488 -->

<!-- page 489 -->

**4.** Click *Test*. The query results are displayed. If the query is not successful, an error message appears in the *Test Result* pane. **5.** Click *OK*.

## Viewing the SQL query of an existing dataset

You can view the SQL query for a dataset, and test the query against specific devices or all devices.

**To view the SQL query for an existing dataset:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > Datasets*. **3.** Hover the mouse cursor over the dataset on the dataset list. The SQL query is displayed as a tooltip. You can also open the dataset to view the *Query* field.

The SQL dataset test function can be used to determine if any errors are present in the SQL format. It should not be used to test returned values as those may be different than the ones used in reports.

## SQL query functions

In addition to standard SQL queries, the following are some SQL functions specific to FortiAnalyzer. These are based on standard SQL functions.

| `root_domain(hostname)` | The root domain of the FQDN. An example of using this function is: |
|---|---|

<!-- page 490 -->

|  | `select devid, root_domain(hostname) as website FROM $log` `WHERE'user'='USER01' GROUP BY devid, hostname ORDER BY` `hostname LIMIT 7` |
|---|---|
| `nullifna(expression)` | This is the inverse operation of `coalesce` that you can use to filter out `n/a` values. This function takes an expression as an argument. The actual SQL syntax this is base on is `select nullif(nullif(expression, 'N/A'),` `'n/a')`. In the following example, if the user is n/a, the source IP is returned, otherwise the username is returned. `select coalesce(nullifna('user'), nullifna('srcip')) as user_src,` `coalesce(nullifna(root_domain(hostname)),'unknown') as domain` `FROM $log WHERE dstport='80' GROUP BY user_src, domain ORDER` `BY user_src LIMIT 7` |
| `email_domain` `email_user` | `email_domain` returns the text after the `@` symbol in an email address. `email_user` returns the text before the `@` symbol in an email address. An example of using this function is: `select 'from' as source, email_user('from') as e_user, email_domain` `('from') as e_domain FROM $log LIMIT 5 OFFSET 10` |
| `from_dtime` `from_itime` | `from_dtime(bigint)` returns the device timestamp without time zone. `from_itime(bigint)` returns FortiAnalyzer’s timestamp without time zone. An example of using this function is: `select itime, from_itime(itime) as faz_local_time, dtime, from_dtime` `(dtime) as dev_local_time FROM $log LIMIT 3` |
| `get_devtype()` | Returns the source device type. An example of using this function is: `select get_devtype(srcswversion, osname, devtype) as devtype_new,` `coalesce(nullifna(`srcname`),nullifna(`srcmac`), ipstr` `(`srcip`)) as dev_src, sum(crscore%65536) as scores from $log` `where $filter and (logflag&1>0) and crscore is not null group` `by devtype_new, dev_src having sum(crscore%65536)>0 order by` `scores desc` This function may return null values. To replace null values with "Unknown", you can add the following outer query: `select coalesce(nullifna(`devtype_new`), 'Unknown') as devtype_` `new1,dev_src, scores` `from ###(select get_devtype(srcswversion, osname, devtype) as` `devtype_new, coalesce(nullifna(`srcname`),nullifna(`srcmac`),` `ipstr(`srcip`)) as dev_src, sum(crscore%65536) as scores from` `$log where $filter and (logflag&1>0) and crscore is not null` `group by devtype_new, dev_src having sum(crscore%65536)>0` `order by scores desc )### t` |

## Managing datasets

You can manage datasets by going to *Reports > Report Definitions > Datasets*. Some options are available as buttons on the toolbar. Some options are available in the right-click menu. Right-click a dataset to display the menu.

<!-- page 491 -->

| **Option** | **Description** |
|---|---|
| **Create New** | Creates a new dataset. |
| **Edit** | Edit the selected dataset. You can edit datasets that you created. |
| **View** | Displays the settings for the selected dataset. You cannot edit predefined datasets. |
| **Delete** | Deletes the selected dataset. You can delete datasets that you create. You cannot delete predefined datasets. |
| **Clone** | Clones the selected dataset. You can edit cloned datasets. |
| **Validate** | Validate selected datasets. |
| **Validate All Custom** | Validates all custom datasets. |
| **View Options** | Select or deselect the checkboxes to show or hide FortiGuard, Built-in, and Custom datasets in the table view. |
| **Search** | Lets you search for a dataset name. You can toggle to match case and use regular expression according to your needs. |

## Aliases and metadata tables

### Aliases in predefined datasets

Some predefined FortiAnalyzer datasets make use of aliases which are labeled as `t1`, `t2`, etc. These temporary names can only be referenced within the dataset in which they are created.

As an example, the `t1` and `t2` aliases are used in the *threat-Top-Intrusions-By-Types* dataset to define the following tables:

- `t1`: Intrusion Prevention log data.

- `t2`: The *name*, *CVE*, and *vuln_type* from the *IPS_mdata* table.

<!-- page 492 -->

### Metadata tables

FortiAnalyzer has access to metadata tables which are used in some predefined datasets to enrich a chart's data by complementing log fields with information from FortiGuard. This is typically accomplished through the use of the SQL JOIN clause.

As an example, in the *threat-Top-Intrusions-By-Type* dataset, the *ips_mdata* metadata table is referenced. The *ips_mdata* table is a collection of intrusion prevention related metadata from FortiGuard that is used by this dataset to add information about vulnerability types, vulnerability names, and CVE data to intrusion prevention logs.

<!-- page 493 -->

You can view the information contained in the metadata tables (as well as other tables) using the following custom dataset. An asterisk can be used to select all applicable fields.

`select <field> from <table name>`

For example, the custom dataset below displays all fields retrieved from the IPS metadata table.

Metadata tables from FortiGuard are also available to be used in custom dataset queries. The following metadata tables are available:

- ips_mdata

- app_mdata

- fct_mdata

- pci_dss_mdata

- td_threat_name_mdata
