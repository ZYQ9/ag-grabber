---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Reports"
title: "Creating reports"
pages: [475, 485]
---

# Creating reports

<!-- page 475 -->

You can create reports from report templates, by cloning and editing predefined/existing reports, or start from scratch.

## Creating reports from report templates

You can create a new report from a template. The template populates the *Layout* tab of the report. The template specifies what text, charts, and macros to use in the report and the layout of the content. Report templates do not contain any data. Data is added to the report when you generate the report.

**To create a new report from a template:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** In the toolbar, click *Report > Create New*. The *Create Report* dialog displays. **4.** In the *Name* box, type a name for the new report. The following characters are NOT supported in report names: \ / " ' < > & , | # ? % $ + **5.** For *Create from*, select *From Template* and then select a template from the dropdown list. The template populates the *Layout* tab of the report. **6.** Select the folder that the new report will be saved to from the dropdown list. You can click the add button to include additional folder locations. See Organizing reports into folders on page 486 **7.** Select *OK* to create the new report. **8.** On the *Settings* tab, configure the settings as required. For a description of the fields, see Reports Settings tab on page 477. **9.** Optionally, go to the *Layout* tab to customize the report layout and content. For a description of the fields, see Reports Editor tab on page 481.

<!-- page 476 -->

**10.** Click *Apply* to save your changes.

## Creating reports by cloning and editing

You can create reports by cloning and editing predefined and/or existing reports.

**To create a report by cloning and editing:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** In the content pane, select the report from the list, then click *Report > Clone* in the toolbar. **4.** In the *Clone Report* dialog, type a name for the cloned report. The following characters are NOT supported in report names: \ / " ' < > & , | # ? % $ + **5.** Select the folder that the new report will be saved to from the dropdown list. See Organizing reports into folders on page 486 **6.** Select *OK* to create the new report. **7.** In the *Settings* tab, configure the settings as required. For a description of the fields, see Reports Settings tab on page 477. **8.** Optionally, go to the *Layout* tab to customize the report layout and content. For a description of the fields, see Reports Editor tab on page 481. **9.** Click *Apply* to save your changes.

## Creating reports without using a template

**To create a report without using a template:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** In the toolbar, click *Report > Create New*. The *Create New Report* dialog displays. **4.** In the *Name* field, type a name for the new report. The following characters are NOT supported in report names: \ / " ' < > & , | # ? % $ + **5.** For *Create from*, select the *Blank* option. **6.** Select the folder that the new report will be saved to from the dropdown list. You can click the add button to include additional folder locations. See Organizing reports into folders on page 486 **7.** Select *OK* to create the new report. **8.** In the *Settings* tab, you can specify a time period for the report, what device logs to include in the report, and so on. You can also add filters to the report, add a cover page to the report, and so on. For a description of the fields, see Reports Settings tab on page 477.

To create a custom cover page, you must select *Print Cover Page* in the *Advanced Settings* menu.

<!-- page 477 -->

**9.** On the *Layout* tab, you can specify the charts and macros to include in the report, as well as report content and layout. For a description of the fields, see Reports Editor tab on page 481. For information about creating charts and macros, see Creating charts on page 500 and Creating macros on page 505. **10.** Click *Apply* to save your changes.

## Reports Settings tab

The following options are available in the *Settings* tab:

| **Field** | **Description** |
|---|---|
| **Name** | The report name. |
| **Time Zone** | The time zone to use for data in the report. The *Default* time zone is the time zone set for the FortiAnalyzer. For more information, see Configuring the system time on page 59. |
| **Time Period** | The time period the report covers. Available report filter time periods include *Previous 7 Days*, *Previous 14 Days*, *Previous 30 Days*, *This Week*, *Previous Week*, *Previous 2 Weeks*, *Previous* *N Hours*, *Previous N Days*, *Previous N Weeks*, *This Month*, *Previous Month*, *This* *Quarter*, *Previous Quarter*, *This Year*, *Today*, *Yesterday*, and *Custom*. Select a time period or select *Custom* to manually specify the start and end date and time. The specific range of time included for your report is displayed below the selected *Time Period*. *Previous* time period filters can include up to the *previous* days data at the latest, and do not include data from the current day. This ensures that data is not missed during report generation and that scheduled reports using these filters include a consistent time period. |

> *Previous* time period filters can include up to the *previous* days data at the latest, and do not include data from the current day. This ensures that data is not missed during report generation and that scheduled reports using these filters include a consistent time period.

| **Devices** | The devices to include in the report. Select either *All Devices* or *Specify* to add specific devices. Select the add icon to select devices. |
|---|---|
| **Subnets** | Select *All Subnets* to include all subnets, or select *Specify* to include/exclude subnets as a filter for this report. See Subnets on page 213. |
| **Generate separate** **report per** **device/VDOM** | Enable to generate a separate report per applicable device or VDOM. This option is only available if multiple devices are selected. |
| **Enable Schedule** | Select to enable report template schedules. |

| **Generate** **PDF Report** **Every** | Select when the report is generated. Enter a number for the frequency of the report based on the time period selected from the dropdown list. |
|---|---|

<!-- page 478 -->

| **Field** | **Description** |
|---|---|

| **Start time** | Enter a starting date and time for the file generation. |
|---|---|
| **End time** | Enter an ending date and time for the file generation, or set it to never ending. |

| **Enable Notification** | Select to enable notifications to the selected output profile. |
|---|---|

| **Output** **Profile** | Select the output profile from the dropdown list, or click *Create New* to create a new output profile. See Output profiles on page 512. |
|---|---|

| **Enable Auto-Cache** | Select to assemble datasets before generating the report and as the data is available. This process uses system resources and is recommended only for reports that require days to assemble datasets. Disable this option for unused reports and for reports that require little time to assemble datasets. |
|---|---|

| **Extended** **Log Filtering** | Enable to cache the following log fields for faster filtering. • Device • Source IP • Destination IP • Endpoint ID • Source End User ID Use the *Additional Log Fields* dropdown to select additional log fields. |
|---|---|

### Filters section of Reports Settings tab

See Filtering report output on page 483.

### Advanced Settings section of Reports Settings tab

The following options are available in the *Advanced Settings* section of the *Settings* tab.

| **Field** | **Description** |
|---|---|
| **Language** | Select the report language. |
| **Bundle rest into “Others”** | Select to bundle the uncategorized results into an *Others* category. |
| **Print Orientation** | Set the print orientation to portrait or landscape. |
| **Chart Heading Level** | Set the heading level for the chart heading. |
| **Default Font** | Set the default font. |
| **Hide # Column** | Select to hide the column numbers. |
| **Layout Header** | Enter header text and select the header image. Accept the default Fortinet image or click *Browse* to select a different image. |
| **Layout Footer** | Select either the default footer or click *Custom* to enter custom footer text in the text field. |
| **Field** | **Description** |
| **Print Cover Page** | Select to print the report cover page. Click *Customize* to customize the cover page. See Customizing report cover pages on page 479. |
| **Print Table of Contents** | Select to include a table of contents. |
| **Print Device List** | Select to print the device list. Select *Compact*, *Count*, or *Detailed* from the dropdown list. |
| **Display Device Name** | Select to display devices *By Device Name* or *By Device ID*. |
| **Print Report Filters** | Select to print the filters applied to the report. |
| **Obfuscate User** | Select to hide user information in the report. |
| **Resolve Hostname** | Select to resolve hostnames in the report. |
| **Date Format** | Select the date format to display. |
| **Allow save maximum** | Select a value between 1-10000 for the maximum number of reports to save. |
| **Color Code** | The color used to identify the report on the calendar. Select a color code from the dropdown list to apply to the report schedule. Color options include: *Bold Blue*, *Blue*, *Turquoise*, *Green*, *Bold Green*, *Yellow*, *Orange*, *Red*, *Bold Red*, *Purple*, and *Gray*. |
| **Report Owner** | Select a report owner. |
| **Enable Report Filter Caching** | Select to accelerate processing speed when generating multiple reports. In this case, all filters are applied when querying the hcache table. This is the default. De-select to improve report accuracy. In this case, the filters are put inside the hcache to increase data accuracy. However, this will also impact performance. |
| **Enable High Accuracy** **Caching** | Select to increase the maximum hcache rows, increasing data accuracy. You can show, set, or reset the maximum number of rows for high-accuracy hcache by entering the following command in the FortiAnalyzer CLI: `diagnose sql config hcache-max-high-accu-row [reset \| set` `<integer>]` De-select to use the default number of hcache rows, increasing system performance. This is the default. You can show, set, or reset the default number of hcache rows by entering the following command in the FortiAnalyzer CLI: `diagnose sql config hcache-max-rpt-row [reset \| set <integer>]` |

<!-- page 479 -->

## Customizing report cover pages

A report cover page is only included in the report when enabled on the *Settings* tab in the *Advanced Settings* section.

When enabled, the cover page can be customized to contain the desired information and imagery.

<!-- page 480 -->

**To customize a report cover page:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** In the content pane, select the report from the list, and click *Report > Edit* in the toolbar. **4.** Click the *Settings* tab and go to *Advanced Settings*. **5.** Enable *Print Cover Page*, and then click *Edit Cover Page* next to the checkbox. The *Edit Cover Page* dialog displays. **6.** Configure the following options:

| **Option** | **Description** |
|---|---|
| **Background Image** | Click *Select Image* to open the *Select Image?* dialog. Select an image or click *Browse* to find an image on the management computer, then click *OK* to add the image as the background image of the cover page. Alternatively, you can select *No Image*. |
| **Top Image** | Click *Select Image* to open the *Select Image?* dialog. Select an image or click *Browse* to find an image on the management computer, then click *OK* to add the image at the top of the cover page. Alternatively, you can select *No Image*. |
| **Top Image Position** | Select the top image position from the dropdown menu. Select one of the following: *Left*, *Center*, *Right*. |
| **Text Color** | Select a text color from the dropdown list. |
| **Show Creation Time** | Select to print the report date on the cover page. |
| **Show Data Range** | Select to print the data range on the cover page. |
| **Report Title** | Accept the default title or type another title in the *Report Title* field. |
| **Custom Text 1** | If you want, enter custom text for the *Custom Text 1* field. |
| **Custom Text 2** | If you want, enter custom text for the *Custom Text 2* field. |
| **Bottom Image** | Click *Select Image* to open the *Select Image?* dialog. Select an image or click *Browse* to find an image on the management computer, then click *OK* to add the image to the bottom of the cover page. |
| **Footer Left Text** | If you want, enter custom text to be printed in the left footer of the cover page. |
| **Footer Right Text** | If you want, enter custom text to be printed in the right footer of the cover page. |
| **Footer Background Color** | Select the cover page footer background color from the dropdown list. |
| **Reset to Default** | Select to reset the cover page settings to their default settings. |

**7.** Click *OK* to save the configurations and return to the *Settings* tab.

<!-- page 481 -->

## Reports Editor tab

Because the cut, copy, and paste functions need access to the clipboard of your operating system, some Internet browsers either block it when called from the layout editor toolbar, or ask you to explicitly agree to it. If you’re blocked from accessing the clipboard by clicking the respective cut, copy, and paste buttons from the toolbar or context menu, you can always use keyboard shortcuts.

The following options are available in the *Editor* tab (layout editor):

| **Field** | **Description** |
|---|---|
| **Insert Chart or Edit Chart** | Click to insert a FortiAnalyzer chart. Charts are associated with datasets that extract data from logs for the report. In the *Insert Chart* or *Chart Properties* dialog, you can specify a custom title, width, and filters for the chart. For information on setting filters, see Filtering report output on page 483. You can edit a chart by right clicking the chart in the layout editor and selecting *Chart Properties* or by clicking the chart to select it and then clicking *Edit Chart*. |
| **Insert Macro** | Click to insert a FortiAnalyzer macro. Macros are associated with datasets that extract data from logs for the report. |
| **Image** | Click the *Image* button in the toolbar to insert an image into the report layout. Right-click an existing image to edit image properties. |
| **Table** | Click the *Table* button in the toolbar to insert a table into the report layout. Right-click an existing table to edit a cell, row, column, table properties, or delete the table. |
| **Insert Horizontal Line** | Click to insert a horizontal line. |
| **Insert Page Break for Printing** | Click to insert a page break for printing. |
| **Link** | Click the *Link* button in the toolbar to open the *Link* dialog box. You can select to insert a URL, a link to an anchor in the text, or an email address. |
| **Anchor** | Click the *Anchor* button in the toolbar to insert an anchor in the report layout. |
| **Cut** | To cut a text fragment, start with selecting it. When the text is selected, you can cut it using one of the following methods: • Click the cut button in the toolbar • Use the *CTRL+X* shortcut on your keyboard. |
| **Copy** | To copy a text fragment, start with selecting it. When the text is selected, you can copy it using one of the following methods: • Click the copy button in the toolbar • Use the *CTRL+C* shortcut on your keyboard. |
| **Field** | **Description** |
| **Paste** | To paste text, start with cutting or copying from within the editor or from another source. Once the text is cut or copied, you can paste it in the editor using one of the following methods: • Click the paste button in the toolbar • Use the *CTRL+V* shortcut on your keyboard. |
| **Undo** | Click to undo the last action. Alternatively, use the *CTRL+Z* keyboard shortcut to perform the undo operation. |
| **Redo** | Click to redo the last action. Alternatively, use the *CTRL+Y* keyboard shortcut to perform the redo operation. |
| **Find** | Type text in the search field, and then click *Find* to highlight instances of that text in the editor. The instances of that text will be highlighted one at a time, starting at the top of the editor. The search field is not case-sensitive. |
| **Replace** | This is only actionable when text has been highlighted using the *Find* button. Type the replacement text in the replace field, and then click *Replace* to put it in place of the highlighted text. |
| **Replace All** | This is only actionable when text has been highlighted using the *Find* button. Type the replacement text in the replace field, and then click *Replace All* to put it in place of all instances of the text in the *Find* field. |
| **Save as Template** | Click to save the layout as a template. |
| **Paragraph Format** | Select the paragraph format from the dropdown list. Select one of the following: *Normal*, *Heading 1*, *Heading 2*, *Heading 3*, *Heading 4*, *Heading 5*, *Heading 6*. |
| **Font Name** | Select the font from the dropdown list. |
| **Font Size** | Select the font size from the dropdown list. Select a size ranging from 8 to 72. |
| **Bold** | Select the text fragment and then click the *Bold* button in the toolbar. Alternatively, use the *CTRL+B* keyboard shortcut to apply bold formatting to a text fragment. |
| **Italic** | Select the text fragment and then click the *Italic* button in the toolbar. Alternatively, use the *CTRL+I* keyboard shortcut to apply italics formatting to a text fragment. |
| **Underline** | Select the text fragment and then click the *Underline* button in the toolbar. Alternatively, use the *CTRL+U* keyboard shortcut to apply underline formatting to a text fragment. |
| **Strike Through** | Select the text fragment and then click the *Strike Through* button in the toolbar. |
| **Subscript** | Select the text fragment and then click the *Subscript* button in the toolbar. |
| **Superscript** | Select the text fragment and then click the *Superscript* button in the toolbar. |
| **Field** | **Description** |
| **Text Color** | You can change the color of text in the report by using a color palette. To choose a color, select a text fragment, click the *Text Color* button in the toolbar, and select a color. |
| **Background Color** | You can also change the color of the text background. |
| **Insert/Remove Numbered** **List** | Click to insert or remove a numbered list. |
| **Insert/Remove Bulleted List** | Click to insert or remove a bulleted list. |
| **Decrease Indent** | To decrease the indentation of the element, click the *Decrease Indent* toolbar button. The indentation of a block-level element containing the cursor will decrease by one tabulator length. |
| **Increase Indent** | To increase the indentation of the element, click the *Increase Indent* toolbar button. The block-level element containing the cursor will be indented with one tabulator length. |
| **Block Quote** | Block quote is used for longer quotations that are distinguished from the main text by left and right indentation. It is recommended to use this type of formatting when the quoted text consists of several lines or at least 100 words. |
| **Align Left** | When you align your text left, the paragraph is aligned with the left margin and the text is ragged on the right side. This is usually the default text alignment setting for the languages with left to right direction. |
| **Center** | When you center your text, the paragraph is aligned symmetrically along the vertical axis and the text is ragged on the both sides. This setting is often used in titles or table cells. |
| **Align Right** | When you align your text right, the paragraph is aligned with the right margin and the text is ragged on the left side. This is usually the default text alignment setting for the languages with right to left direction. |
| **Justify** | When you justify your text, the paragraph is aligned to both the left and right margins and the text is not ragged on either side.. |
| **Remove Format** | Click to remove formatting. |

<!-- page 482 -->

<!-- page 483 -->

## Filtering report output

You can apply log message filters to reports and charts.

**To filter output in a report:**

Click the *Settings* tab and scroll to the *Filters* section.

<!-- page 484 -->

**To filter output in a chart:**

**1.** Click the *Layout* tab. **2.** Filter a new or existing chart:

- Click *Insert Chart* and scroll to the *Filters* section.

- Right-click a chart in the layout and select *Chart Properties*. Scroll to the *Filters* section.

In the *Filters* section, the following options are available.

| **Option** | **Description** |
|---|---|
| **Log messages that match** | Available in the *Settings* tab only. Select *All* to filter log messages based on all of the added conditions, or select *Any of the Following Conditions* to filter log messages based on any one of the conditions. |
| **Add Filter** | Click to add filters. For each filter, select a log field and operator from the dropdowns, and then enter or select the value(s). • **Log Field**: Select a log field from the dropdown. The available log fields depend on the device type. • **Match Criteria**: Select an operator from the dropdown. The available options depend on the selected log field. • **Value**: Select a value from the dropdown list or enter a value in the text box. The available options depend on the selected log field. If there is no dropdown list provided by FortiAnalyzer, you must manually enter a value to find in the raw log. The *Value* field is case sensitive. In the **Action** column, click plus (**+**) to insert a new filter below. You can insert multiple filters. To delete a filter, click the **x** next to the filter. You cannot create multiple filters using the same *Log Field*. If multiple entries for the same field are required, use a comma without a space as a separator in the *Value* field. For example, • **Log Field**: `Interface (intf)` • **Match Criteria**: `Equal To` • **Value**: `port1,port2` If there is a comma used within the values, enclose each value in double quotations. For example, • **Log Field**: `Sequence Number (seq)` • **Match Criteria**: `Equal To` • **Value**: `"1,2","2,1"` The *Settings* and *Layout* tabs use the same *Log Field* list to filter output; however, some log fields are not used in charts. The *Log* *Field* you use to filter a report may not apply to the log fields in a chart. |

> You cannot create multiple filters using the same *Log Field*. If multiple entries for the same field are required, use a comma without a space as a separator in the *Value* field. For example, • **Log Field**: `Interface (intf)` • **Match Criteria**: `Equal To` • **Value**: `port1,port2` If there is a comma used within the values, enclose each value in double quotations. For example, • **Log Field**: `Sequence Number (seq)` • **Match Criteria**: `Equal To` • **Value**: `"1,2","2,1"`

> The *Settings* and *Layout* tabs use the same *Log Field* list to filter output; however, some log fields are not used in charts. The *Log* *Field* you use to filter a report may not apply to the log fields in a chart.

<!-- page 485 -->

| **Option** | **Description** |
|---|---|
| **LDAP Query** | Available in the *Settings* tab only. Click to add an LDAP query, then select the *LDAP Server* and the *Case* *Change* value from the dropdown lists. Use this option to query an LDAP server for group membership. The results of this query is used to filter the report to only match logs for users belonging to that group. You must specify the group name in the filter definition. If you enable *LDAP Query*, the group name is not used to match the group field in logs. The group name is only used for the LDAP query to determine group membership. The query will not retrieve the `userPrincicpalName` if the *Distinguished Name* in the *System Settings* does not contain an organization unit (`ou`). To retrieve the UPN, add the *Distinguished Name* as it appears in the *System Settings* to your query. |

> The query will not retrieve the `userPrincicpalName` if the *Distinguished Name* in the *System Settings* does not contain an organization unit (`ou`). To retrieve the UPN, add the *Distinguished Name* as it appears in the *System Settings* to your query.

If both chart and report filters are selected for the same report, the chart filter will be used instead of the report filter.
