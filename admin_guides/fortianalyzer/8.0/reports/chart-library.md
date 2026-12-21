---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Reports"
title: "Chart library"
pages: [500, 505]
---

# Chart library

<!-- page 500 -->

Use the Chart library to create, edit, and manage your charts.

In a Security Fabric ADOM, you can insert charts from all device types into a single report.

## Creating charts

You can also create charts using the *Log View* Chart Builder. See Creating charts with Chart Builder on page 178.

**To create charts:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > Chart Library*, and click *Create New*.

<!-- page 501 -->

The *Create New* dialog displays.

**3.** Configure the following options, and then click *OK*.

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the chart. |
| **Description** | Enter a description of the chart. |
| **Dataset** | Select a dataset from the dropdown list. For more information, see Datasets on page 507. Options vary based on device type. |
| **Resolve Hostname** | Select to resolve the hostname. Select one of the following: *Inherit*, *Enabled*, or *Disabled*. |
| **Type** | Select a graph type from the dropdown list; one of: *Table*, *Bar*, *Pie*, *Line*, *Area*, *Donut*, or *Radar*. This selection affects the rest of the available selections. |
| **Data Bindings** | The data bindings vary depending on the chart type selected. |

> **Table**

| **Table Type** | Select *Regular*, *Ranked*, or *Drilldown*. |
|---|---|
| **Add Column** | Select to add a column. Up to 15 columns can be added for a *Regular* table. *Ranked* tables have two columns, and *Drilldown* tables have three columns. |
| **Columns** | The following column settings must be set: • *Column Title*: Enter a title for the column. • *Width*: Enter the column width as a percentage. • *Data Binding*: Select a value from the dropdown list. The options vary depending on the selected dataset. |
| **Option** | **Description** |

> • *Format*: Select a value from the dropdown list.All formats are available regardless of the data binding selected for the column. Select a format to display the data according to your needs. Some formats will only work with select data bindings. For example, the *Icon-IP Country/Region* format only displays the correct flag icon when the *Data Binding* is *dstcountry*. • *Add Data Binding*: Add data bindings to the column. Every column must have at least one data binding. The maximum number varies depending on the table type.

> Some formats will only work with select data bindings. For example, the *Icon-IP Country/Region* format only displays the correct flag icon when the *Data Binding* is *dstcountry*.

| **Order By** | Select what to order the table by. The available options vary depending on the selected dataset. |
|---|---|
| **Show Top** | Enter a numerical value. Only the first ‘X’ items are displayed. Other items can be bundled into the *Others* category for *Ranked* and *Drilldown* tables. |
| **Drilldown** **Top** | Enter a numerical value. Only the first ‘X’ items are displayed. This options is only available for *Drilldown* tables. |

> **Bar**

| **X-Axis** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Label*: Enter a label for the axis. • *Show Top*: Enter a numerical value. Only the first ‘X’ items are displayed. Other items are bundled into the *Others* category. |
|---|---|
| **Y-axis** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Percentage*, or *Severity*. • *Label*: Enter a label for the axis. |
| **Bundle rest** **into "Others"** | Select to bundle the rest of the results into an *Others* category. |
| **Group By** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Show Top*: Enter a numerical value. Only the first ‘X’ items are displayed. Other items can be bundled into the *Others* category. |
| **Order By** | Select to order by the X-Axis or Y-Axis. |

> **Pie, Donut, or Radar**

| **Category** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. |
|---|---|

<!-- page 502 -->

<!-- page 503 -->

| **Option** | **Description** |
|---|---|

|  | • *Label*: Enter a label for the axis. • *Show Top*: Enter a numerical value. Only the first ‘X’ items are displayed. Other items can be bundled into the *Others* category. |
|---|---|
| **Series** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Percentage*, or *Severity*. • *Label*: Enter a label for the axis. |
| **Bundle rest** **into "Others"** | Select to bundle the rest of the results into an *Others* category. |

> **Line or Area**

| **X-Axis** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Default*, or *Time*. • *Label*: Enter a label for the axis. |
|---|---|
| **Lines** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Duration*, *Percentage*, or *Severity*. • *Type*: Select the type from the dropdown list: *Line Up* or *Line Down*. • *Legend*: Enter the legend text for the line. |
| **Add line** | Select to add more lines. |

> **Sankey**

| **Flow Node** | Configure the flow nodes that will appear for the sankey chart. You can add and remove flow nodes, as needed. • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Duration*, *Percentage*, or *Severity*. |
|---|---|
| **Flow Weight** | Configure the flow weight, which wil flow through the nodes. • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Duration*, *Percentage*, or *Severity*. |

> **Bubble Ring**

| **Inner Bubble** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Duration*, *Percentage*, or *Severity*. |
|---|---|

<!-- page 504 -->

| **Option** | **Description** |
|---|---|

| **Outer Bubble** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Duration*, *Percentage*, or *Severity*. |
|---|---|
| **Value** | Configure the value represented in the bubbles. • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Duration*, *Percentage*, or *Severity*. |

> **Bubble**

| **Category** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Show Top (0 for all)*: Enter a numerical value. Only the first ‘X’ items are displayed. • *Label*: Enter a label for the category. |
|---|---|
| **Series** | • *Data Bindings*: Select a value from the dropdown list. The available options vary depending on the selected dataset. • *Format*: Select a format from the dropdown list: *Bandwidth*, *Counter*, *Default*, *Duration*, *Percentage*, or *Severity*. • *Label*: Enter a label for the series. |

## Managing charts

Manage your charts in *Reports > Report Definitions > Chart Library*. Some options are available as buttons on the toolbar. Some options are available in the right-click menu. Right-click a chart to display the menu.

| **Option** | **Description** |
|---|---|
| **Create New** | Creates a new chart. |
| **Edit** | Edits a chart. You can edit charts that you created. You cannot edit predefined charts. |
| **View** | Displays the settings for the selected predefined chart. You cannot edit a predefined chart. |
| **Delete** | Deletes the selected chart. You can delete charts that you create. You cannot delete predefined charts. |
| **Clone** | Clones the selected chart. |
| **Import** | Imports a previously exported FortiAnalyzer chart. |
| **Export** | Exports one or more FortiAnalyzer charts. |
| **Option** | **Description** |
| **View Options** | Select or deselect the checkboxes to show or hide FortiGuard, Built-in, and Custom charts in the table view. |
| **Search** | Lets you search for a chart name. You can toggle to match case and use regular expression according to your needs. |

<!-- page 505 -->

### Viewing datasets associated with charts

**To view datasets associated with charts:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > Chart Library*. **3.** Select a chart, and click *View* in the toolbar. **4.** In the *View Chart* pane, find the name of the dataset associated with the chart in the *Dataset* field. **5.** Go to *Reports > Report Definitions > Datasets*. **6.** In the *Search* box, type the name of the dataset. **7.** Select the dataset that is found, and click *View* in the toolbar to view it.
