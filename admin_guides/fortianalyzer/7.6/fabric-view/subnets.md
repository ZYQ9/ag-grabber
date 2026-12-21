---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Fabric View"
title: "Subnets"
pages: [202, 206]
---

# Subnets

<!-- page 202 -->

In *Fabric View > Subnets*, you can define subnet lists which can be added to subnet groups.

Subnet lists and groups can be used to create include and exclude lists in event handlers and reports.

You can filter for subnet lists and subnet groups in *Log View*. See Filtering messages on page 164.

Creating, updating, or deleting subnets will generate local event logs.

Subnets includes the following options in the toolbar and right-click menu:

| **Create New** | Create a new subnet or subnet group. |
|---|---|
| **Edit** | Edit the selected subnet or subnet group. |
| **Clone** | Clone the selected subnet or subnet group. |
| **Delete** | Delete the selected subnet(s) or subnet group(s). |
| **Import** | Import a subnet or subnet group. |
| **Export** | Export a subnet or subnet group in either a text or zipped format. |

Subnet filtering for event handlers is supported in FortiGate, FortiWeb, FortiMail, and Fabric ADOMs.

A maximum of 10,000 subnet objects can be created.

- Creating a subnet list on page 203

- Creating a subnet group on page 203

- Assigning subnet filters to event handlers on page 204

<!-- page 203 -->

## Creating a subnet list

**To create a new subnet:**

**1.** Go to *Fabric View > Subnets*. **2.** From the *Create New* dropdown, select *Subnet*. The *New Subnet* wizard opens.

**3.** Enter a name for the subnet. **4.** Select a *Subnet type* and configure the corresponding information. Subnet types include:

- *Subnet Notation*

- *IP Range*

- *Batch Add* **5.** Enter any *Tags* to be associated with this subnet. Tags are displayed in Assets when the endpoint IP falls within the subnet. SeeAsset List on page 190. **6.** Optionally, enter a description. **7.** Click *OK*. Once a subnet has been created, it can be edited, cloned, or deleted by highlighting it and selecting the corresponding action in *Subnet List* toolbar.

## Creating a subnet group

**To create a subnet group:**

**1.** Go to *Fabric View > Connectors > Subnets*. **2.** From the *Create New* dropdown, select *Subnet Group*. The *New Subnet Group* pane opens.

<!-- page 204 -->

**3.** Enter a name for the subnet group. **4.** Select the subnet entries to be included in the group and select *OK* in the pop-up window. **5.** Optionally, select one or more existing subnet groups to be nested in the new subnet group as a member. **6.** Enter any *Tags* to be associated with this subnet group. Tags are displayed in *Assets* when the endpoint IP falls within the subnets that are a part of this group. SeeAsset List on page 190. **7.** Optionally, enter a description. **8.** Click *OK*. Once a subnet group has been created, it can be edited, cloned, or deleted by highlighting it and selecting the corresponding action in *Subnet List* toolbar.

## Assigning subnet filters to event handlers

You can streamline SOC processes by defining a subnet allowlist/blocklist for event handlers. These addresses can be linked to any event handler through a data selector, enabling or preventing the selected subnets from triggering an event. Creating a subnet allowlist/blocklist in data selectors eliminates the need to specify common networks in every event handler.

**To include or exclude subnets in an event handler:**

**1.** Go to *Incidents & Events > Event Handlers > Data Selectors*. **2.** Click *Create New*. The *Add New Data Selector* pane displays. You can also *Clone* or *Edit* an existing data selector to include or exclude subnets. **3.** In the *Subnets* field, select *Specify*. The *Include Subnets* and *Exclude Subnets* fields display. **4.** Select the subnets to include or exclude in event handlers as part of the data selector. **5.** Configure the other options for the data selector, and click *OK*. For more information, see Creating data selectors on page 327.

<!-- page 205 -->

**6.** Go to *Incidents & Events > Handlers > Event Handlers*. **7.** Select an event handler to add the data selector to, and click *Edit*. The *Edit Basic Event Handler* pane displays. You can also create a custom event handler to add the data selector to. **8.** From the *Data Selector* dropdown, select the data selector configured to include or exclude the selected subnets. **9.** Configure the other options for the event handler, and click *OK*. For more information, see Creating a custom event handler on page 309. **10.** Add the data selector to other event handlers, as needed.

If a conflict arises between the exclude and include lists, the exclude list will take priority.

Subnet filters work when either SRCIP or DSTIP hit the subnet, meaning SRCIPs and DSTIPs share the same subnet filters.

<!-- page 206 -->
