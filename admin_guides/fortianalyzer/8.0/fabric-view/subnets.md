---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Fabric View"
title: "Subnets"
pages: [213, 216]
---

# Subnets

<!-- page 213 -->

In *Fabric View > Subnets*, you can define subnet lists which can be added to subnet groups.

Subnet lists and groups can be used to create include and exclude lists in alert handlers and reports.

You can filter for subnet lists and subnet groups in *Log View*. See Filtering messages on page 169.

Creating, updating, or deleting subnets will generate local event logs.

Subnets includes the following options in the toolbar and right-click menu:

| **Create New** | Create a new subnet or subnet group. |
|---|---|
| **Edit** | Edit the selected subnet or subnet group. |
| **Clone** | Clone the selected subnet or subnet group. |
| **Delete** | Delete the selected subnet(s) or subnet group(s). |
| **Import** | Import a subnet or subnet group. |
| **Export** | Export a subnet or subnet group in either a text or zipped format. |

Subnet filtering for alert handlers is supported in FortiGate, FortiWeb, FortiMail, and Fabric ADOMs.

A maximum of 10,000 subnet objects can be created.

- Creating a subnet list on page 213

- Creating a subnet group on page 214

- Assigning subnet filters to alert handlers on page 214

## Creating a subnet list

**To create a new subnet:**

**1.** Go to *Fabric View > Subnets*. **2.** From the *Create New* dropdown, select *Subnet*. The *New Subnet* dialog displays **3.** Enter a name for the subnet. **4.** Select a *Subnet type* and configure the corresponding information. Subnet types include:

- *Subnet Notation*

- *IP Range*

- *Batch Add* **5.** Enter any *Tags* to be associated with this subnet. Tags are displayed in Assets when the endpoint IP falls within the subnet. SeeAsset List on page 196.

<!-- page 214 -->

**6.** Optionally, enter a description. **7.** Click *OK*. Once a subnet has been created, it can be edited, cloned, or deleted by highlighting it and selecting the corresponding action in *Subnet List* toolbar.

## Creating a subnet group

**To create a subnet group:**

**1.** Go to *Fabric View > Connectors > Subnets*. **2.** From the *Create New* dropdown, select *Subnet Group*. The *New Subnet Group* pane opens. **3.** Enter a name for the subnet group. **4.** Select the subnet entries to be included in the group and select *OK* in the pop-up window. **5.** Optionally, select one or more existing subnet groups to be nested in the new subnet group as a member. **6.** Enter any *Tags* to be associated with this subnet group. Tags are displayed in *Assets* when the endpoint IP falls within the subnets that are a part of this group. SeeAsset List on page 196. **7.** Optionally, enter a description. **8.** Click *OK*. Once a subnet group has been created, it can be edited, cloned, or deleted by highlighting it and selecting the corresponding action in *Subnet List* toolbar.

## Assigning subnet filters to alert handlers

You can streamline SOC processes by defining a subnet allowlist/blocklist for alert handlers. These addresses can be linked to any alert handler through a data selector, enabling or preventing the selected subnets from triggering an alert. Creating a subnet allowlist/blocklist in data selectors eliminates the need to specify common networks in every alert handler.

**To include or exclude subnets in an alert handler:**

**1.** Go to *Incidents & Alerts > Alert Handlers > Data Selectors*. **2.** Click *Create New*. The *Add New Data Selector* pane displays. You can also *Clone* or *Edit* an existing data selector to include or exclude subnets. **3.** In the *Subnets* field, select *Specify*. The *Subnet Scope*, *Include Subnets*, and *Exclude Subnets* fields display. **4.** For the *Subnet Scope*, select the type to apply the subnet filter to. **5.** Select the subnets to include or exclude in alert handlers as part of the data selector. **6.** Configure the other options for the data selector, and click *OK*. For more information, see Creating data selectors on page 343.

<!-- page 215 -->

**7.** Go to *Incidents & Alerts > Handlers > Alert Handlers*. **8.** Select an alert handler to add the data selector to, and click *Edit*. The *Edit Basic Alert Handler* pane displays. You can also create a custom alert handler to add the data selector to. **9.** From the *Data Selector* dropdown, select the data selector configured to include or exclude the selected subnets. **10.** Configure the other options for the alert handler, and click *OK*. For more information, see Creating a custom alert handler on page 325. **11.** Add the data selector to other alert handlers, as needed.

If a conflict arises between the exclude and include lists, the exclude list will take priority.

Subnet filters work when either SRCIP or DSTIP hit the subnet, meaning SRCIPs and DSTIPs share the same subnet filters.

<!-- page 216 -->
