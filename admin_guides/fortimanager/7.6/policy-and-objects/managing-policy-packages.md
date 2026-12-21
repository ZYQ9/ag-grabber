---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Policy & Objects"
title: "Managing policy packages"
pages: [386, 400]
---

# Managing policy packages

<!-- page 386 -->

Policy packages can be created and edited, and then assigned to specific devices in the ADOM. Folders can be created for the policy packages to aid in the organization and management of the packages.

Not all policy and object options are enabled by default. To configure the enabled options, go to *Policy & Objects > Tools > Feature Visibility* and select your required options.

All of the options available from the *Policy Packages* menu can also be accessed by right-clicking anywhere in the policy tree menu.

<!-- page 387 -->

FortiManager shows the last opened Policy Package for easy navigation. After opening a Policy Package, log off and log on in the same browser. Navigate to *Policy and* *Objects* in the same ADOM. The last opened Policy Package is shown.

## Create new policy packages

**To create a new global policy package:**

**1.** Ensure that you are in the *Global Database* ADOM. **2.** Go to *Policy & Objects*. **3.** From the *Policy Package* dropdown menu, select *New* or right-click beneath *Policy Packages* in the tree menu and select *New*. The *Create New Policy Package* window opens. **4.** Enter a name for the new global policy package. **5.** (Optional) Click the *In Folder* button to select a folder. **6.** (Optional) Select the *Central NAT* checkbox to enable *Central SNAT* and *Central DNAT* policy types. **7.** Click *OK* to add the policy package.

**To create a new policy package:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects* . **3.** From the *Policy Package* dropdown menu select *New* or right-click beneath *Policy Packages* in the tree menu and select *New*. The *Create New Policy Package* window opens.

**4.** Configure the following details, then click *OK* to create the policy package.

| **Name** | Enter a name for the new policy package. |
|---|---|
| **Central NAT** | Select the *Central NAT* check box to enable *Central SNAT* and *Central* *DNAT* policy types. |
| **NGFW Mode** | Select the NGFW mode, *Profile-based* (default) or *Policy-based*. |
| **SSL/SSH Inspection** | Select an SSL/SSH inspection type from the dropdown list. |
|  | This option is only available for version 5.6 and later ADOMs when *NGFW* *Mode* is *Policy-based*. |
| **Consolidated Firewall Mode** | Toggle the *Consolidated Firewall Mode* button to *ON* to create a consolidated IPv4 and IPv6 policy. By default, the button is turned to *OFF*. |
| **Policy Offload Level** | Select the policy offload level. When configuring hyperscale policies, select *Full Offload*. |
| **In Folder** | Optionally, click the *In Folder* button to select a folder for the package. |

<!-- page 388 -->

The *Consolidated Firewall Mode* option is not available in the Global Database.

After turning the *Consolidated Firewall Mode* option to *ON*, and creating a consolidated IPv4 and IPv6 policy, turning the *Consolidated Firewall Mode* to OFF will make the consolidated IPv4 and IPv6 policy inaccessible. To access the consolidated IPv4 and IPv6 policy, you must keep the *Consolidated Firewall Mode* option *ON*.

## Create new policy package folders

You can create new policy package folders within existing folders to help you better organize your policy packages.

**To create a new policy package folder:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** From the *Policy Package* dropdown menu select *New Folder* or right-click in the tree menu beneath *Policy* *Packages* and select *New Folder*. The *Create New Policy Folder* window opens. **4.** Enter a name for the new policy folder. **5.** (Optional) Click the *In Folder* button to nest the new folder inside another folder. **6.** Click *OK*. The new policy folder is displayed in the tree menu.

## Edit a policy package or folder

Policy packages and policy package folders can be edited and moved as required. You can also review the revision history to troubleshoot issues.

Changes made to a policy package are displayed in the *Revision History* table at the bottom of the page. To view the history, select a revision in the table and click *View Diff*, or double-click the revision. You can also access the table by right-clicking a policy in the tree menu and selecting *Policy Revision*.

<!-- page 389 -->

**To edit a policy package or folder:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select the package or folder in the tree menu then select *Policy Package > Edit* from the toolbar, or right-click on the package or folder and select *Edit* from the menu. **4.** Edit the settings as required. **5.** In the *Change Note* field, enter a description of the edit. **6.** Click *OK* to apply all your changes.

Deselecting *Central NAT* does not delete Central SNAT or Central DNAT entries.

**To move a policy package or folder:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select the package or folder in the tree menu then select *Policy Package > Move* from the toolbar, or right-click on the package or folder and select *Move* from the menu. **4.** Change the location of the package or folder as required, then click *OK*.

## Clone a policy package

**To clone a policy package:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select the package or folder in the tree then select *Policy Package > Clone* from the toolbar, or right-click on the package or folder and select *Clone* from the menu. **4.** Edit the name and location of the clone as required. **5.** Click *OK* to create the cloned policy package.

## Remove a policy package or folder

**To remove a policy package or folder:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select the package or folder in the tree menu then select *Policy Package > Delete* from the toolbar, or right-click on the package or folder and select *Delete* from the menu.

<!-- page 390 -->

## Assign a global policy package

Global policy packages can be assigned or installed to all policies in an ADOM or to specific policies packages within an ADOM.

Only ADOMs of the same version as the global database or the next higher major release are presented as options for assignment. Each policy package can only have one global policy package assigned to it, but multiple global policy packages can be used in an ADOM.

**To assign a global policy package:**

**1.** Ensure you are in the *Global Database* ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package, click *Assignment*. The ADOM assignment list is displayed in the content pane.

**4.** If required, select *Add ADOM* to add an ADOM to the assignment list. The *Add ADOM to Global Policy Package* dialog opens. **a.** In the assignment list, select an ADOM, or click *Select All*. **b.** Select the global policy packages that will be assigned to the specified ADOM(s) from one of the following options:

- *All Policy Packages*: Assigns the global policy package to all policy packages.

- *Specify Policy Packages to Exclude*: Assigns the global policy package to all *except* the specified policy packages.

- *Specify Policy Packages to Include*: Assigns the global policy package to *only* the specified policy packages. **c.** Click *OK* to save your changes.

**5.** Select an ADOM in the *Assignment* table, and click *Assign Selected* from the content toolbar. The *Assign* dialog box opens. **6.** Select whether you want to assign only used objects or all objects, and if policies will be automatically installed to ADOM devices. **7.** Click *OK* to assign the global policy package to the selected ADOMs. The *ADOM Policy Packages* column in the *Assignment* table displays if the global policy package is assigned to all policy packages or a partial number of policy packages in the ADOM.

<!-- page 391 -->

In the *Assignment* pane you can also edit the ADOM list, delete ADOMs from the list, and assign and unassign ADOMs.

## Install a policy package

When installing a policy package, objects that are referenced in the policy will be installed to the target device. Default or per-device mapping must exist or the installation will fail.

Some objects that are not directly referenced in the policy will also be installed to the target device, such as FSSO polling objects, address and profile groups, and CA certificates. Some objects that are not referenced will be removed from the FortiGate. This may be particularly noticeable when installing a policy package for the first time after adding a device to FortiManager. If you anticipate needing those objects in the future, make sure those objects are present in Policy & Objects before proceeding with the installation. To ensure that those objects are present in *Policy & Objects* you can use the *Add ALL Objects* option when importing a policy.

Policies within a policy package can be configured to install only on specified target devices. See Installing policies to specific devices on page 476.

**To install a policy package to a target device:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Click *Install > Install Wizard* from the toolbar or right-click a policy and select *Install Wizard*. The *Install* *Wizard* opens. **4.** Follow the steps in the install wizard to install the policy package. You can select to install policy package and device settings or install the interface policy only. For more information on the install wizard, see Installing policy packages and device settings on page 193. For more information on editing the installation targets, see Policy package installation targets on page 395.

## Reinstall a policy package

You can reinstall a policy package in *Policy & Objects* or *Device Manager*.

**To reinstall a policy package:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Perform one of the following actions:

<!-- page 392 -->

- From *Policy & Objects*: **i.** Go to *Policy & Objects > Policy Packages*, and select a policy package. **ii.** In the toolbar, select the *Install Wizard* dropdown and choose *Re-install Policy*.

- From the *Device Manager* **i.** Go to *Device Manager*, and select devices or VDOMs in the devices table. You can select more than one device at a time.

Devices with different policy packages may be selected at the same time for re-installation. This is particularly useful when multiple policy packages share a resource, such as an address object. Any update to this shared resource will cause multiple policy packages to become modified.

**ii.** In the toolbar, select the *Install* dropdown and choose *Re-install Policy*. **3.** A message is displayed asking you to confirm if you want to re-install the policy. Click *OK*.

After data is gathered, the *Re-install Policy Package* window is displayed.

**4.** (Optional) View a preview of the installation. You can preview multiple devices at the same. **a.** Click the *Install Preview* button. After data is gathered, the *Install Preview* page is displayed.

<!-- page 393 -->

**b.** Click the *Download* or *Download All* button to download a text file of the preview information for one or all devices. **c.** Click the *Close* button to close the page and return to the wizard. **5.** (Optional) View the difference between the current policy package and the policy in the device. **a.** Click the *Policy Package Diff* button. After data is gathered, the *Policy Package Diff* page is displayed.

**b.** Click the *Details* links to view details about the changes to the policy, specific policies, and policy objects. **c.** Click *Close* to close the page and return to the wizard. **6.** Click *Next* to begin the installation. The policy package is reinstalled to the target devices. When complete, you can optionally view and download the installation log and progress reports.

<!-- page 394 -->

## Schedule a policy package install

In FortiManager you can create, edit, and delete install schedules for policy packages. The *Schedule Install* menu option has been added to the *Install* wizard when selecting to install policy package and device settings. You can specify the date and time to install the latest policy package changes.

Select the clock icon which is displayed beside the policy package name to create an install schedule. Select this icon to edit or cancel the schedule. When a scheduled install has been configured and is active, hover the mouse over the icon to view the scheduled date and time.

**To schedule the install of a policy package to a target device:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** From the *Install* menu, select *Install Wizard*. The *Install Wizard* opens. **4.** Select *Schedule Install*, and set the install schedule date and time. **5.** Select *Next*. In the device selection screen, edit the installation targets as required. **6.** Select *Next*. In the interface validation screen, edit the interface mapping as required. **7.** Select *Schedule Install* to continue to the policy and object validation screen. In the ready to install screen you can copy the log and download the preview text file.

**To edit or cancel an install schedule:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Click the clock icon next to the policy package name in the *Policy Package* tree. The *Edit Install Schedule* dialog box is displayed. **4.** Select *Cancel Schedule* to cancel the install schedule, then select *OK* in the confirmation dialog box to cancel the schedule. Otherwise, edit the install schedule as required and select *OK* to save your changes.

<!-- page 395 -->

## Export a policy package

You can export a policy package as a Microsoft Excel or CSV file.

**To export a policy package:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select a policy package or folder then, from the *Policy Package* menu, select *Export to Excel* or *Export to* *CSV*. The policy package is downloaded to your management computer.

## Policy package installation targets

The *Installation Targets* pane allows you to view the installation target, config status, policy package status, and schedule install status, as well as edit installation targets for policy package installs.

To view installation targets, go to *Policy & Objects > Policy Packages*. In the tree menu for the policy package, select *Installation Targets*.

The following information is displayed:

| **Installation Target** | The installation target and connection status. |
|---|---|
| **Config Status** | See the table below for config status details. |
| **Policy Package Status** | See the table below for policy package status details. |

The following table identifies the different available config statuses.

| **Config Status** | **Icon** | **Description** |
|---|---|---|
| **Synchronized** | Green check | Configurations are synchronized between FortiManager and the managed device. |
| **Modified** | Yellow triangle | Configurations are modified on FortiManager and not synchronized between FortiManager and the managed device. |
| **Auto-update** | Green check | Configurations modified on the managed device are auto synced to FortiManager. |
| **Modified (recent auto-** **updated)** | Yellow triangle | Configurations are modified on FortiManager and configurations modified on the managed device are auto synced to FortiManager. |
| **Config Status** | **Icon** | **Description** |
| **Out of Sync** | Red X | Configurations are modified on the managed device and not synced to FortiManager. |
| **Conflict** | Red X | When one of the following happens: • Install failed • Configurations are modified on both FortiManager and the managed device, and not auto synced to FortiManager. |
| **Unknown** | Gray question mark | When one of the following happens: • Connection goes down • No revision is generated, like added model device |

<!-- page 396 -->

The following table identifies the different available policy package statuses.

| **Policy Package Status** | **Icon** | **Description** |
|---|---|---|
| **Imported** | Green check | Policies and objects are imported into FortiManager. |
| **Synchronized** | Green check | Policies and objects are synchronized between FortiManager and the managed device. |
| **Modified** | Yellow triangle | Policies or objects are modified on FortiManager. |
| **Out of Sync** | Red X | Policies or objects are modified on the managed device. |
| **Unknown with policy** **package name** | Gray question mark | Configurations of the managed device are retrieved on FortiManager after being imported/installed. |
| **Never Installed** | Yellow triangle | No policy package is imported or installed. |

When importing a device with agentless FSSO configured (that is, the device polls the AD servers), the status of all policy packages that reference *user fsso-polling* is *Modified*. This is because FortiManager sends all fsso-polling objects to all devices that are using agentless FSSO.

The following options are available:

| **Add** | Select to add installation targets (device/group) for the policy package selected. Select the add icon beside *Device/Group* to select devices. |
|---|---|

<!-- page 397 -->

| **Delete** | Select to delete the selected entries from the installation target for the policy package selected. |
|---|---|
| **Install** | Select an entry in the table and, from the *Install* menu, select *Install Wizard* or *Re-install Policy*. |
| **Search** | Use the search field to search installation targets. Entering text in the search field will highlight matches. |

## Perform a policy consistency check

The policy check tool allows you to check all policy packages within an ADOM to ensure consistency and eliminate conflicts that may prevent your devices from passing traffic. This allows you to optimize your policy sets and potentially reduce the size of your databases.

The check will verify:

- Object duplication: two objects that have identical definitions

- Object shadowing: a higher priority object completely encompasses another object of the same type

- Object overlap: one object partially overlaps another object of the same type (partially shadowed).

- Object orphaning: an object has been defined but has not been used anywhere.

The policy check uses an algorithm to evaluate policy objects, based on the following attributes:

- The source and destination interface policy objects

- The source and destination address policy objects

- The service and schedule policy objects.

### Automatic policy checks during installation

A policy consistency check can be automatically performed during every install. When doing the install, only modified or added policies are checked, decreasing the performance impact when compared to a full consistency check.

Enabling or disabling automatic policy checks during installation is configured per-ADOM, and can be managed in the ADOM's settings.

When enabled, you can configure what action should occur when a conflict is detected by an automatic policy check, including continuing with the installation or stopping the installation.

For more information on configuring ADOM policy check settings, see Editing an ADOM on page 1076

### Performing a policy check

**To perform a policy check:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*.

<!-- page 398 -->

**3.** Select a policy package or folder, and from the *Policy Package* menu, select *Policy Check*. The *Policy* *Consistency Check* dialog box opens. **4.** To perform a new consistency check, select *Perform Policy Consistency Check*, then click *OK*. A policy consistency check is performed, and the results screen is shown.

**5.** (Optional) Click the *Export to PDF* icon next to the *Policy Package Consistency Check* to download a copy of the consistency check.

**6.** (Optional) Click the *Export to CSV* or *Export to PDF* icons next to the *Policy Hit Count Report* to download a copy of the hit count report.

### Viewing policy consistency results

**To view the results of the last policy consistency check:**

**1.** Select the ADOM for which you performed a consistency check. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select a policy package or folder, and from the *Policy Package* menu, select *Policy Check*. The *Policy* *Consistency Check* dialog box opens.

<!-- page 399 -->

**4.** To view the results of the most recent consistency check, select *View Last Policy Consistency Check* *Result*, then click *OK*. The *Policy Consistency Check* window opens, showing the results of the last policy consistency check.

## View logs related to a policy rule

After you add a FortiAnalyzer device to FortiManager by using the Add FortiAnalyzer wizard, you can view the logs that it receives. In the *Policy & Objects* pane, you can view logs related to the UUID for a policy rule. You can also use the UUID to search related policy rules.

See also Add FortiAnalyzer or FortiAnalyzer BigData on page 148.

**To view logs related to a policy rule:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** From the *Column Settings* menu in the toolbar, select *UUID*. The UUID column is displayed. **4.** Select a policy package. **5.** In the content pane, right click a number in the *UUID* column, and select *View Log*. The *View Log by UUID: <UUID>* window is displayed and lists all of the logs associated with the policy ID.

## Find and replace objects

You can find and replace objects used in multiple policies and policy packages. Some objects can be replaced with multiple objects.

**To find and replace objects:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select a policy package, and then select a policy. Details for the policy are displayed in the content pane. **4.** In the content pane, right-click an object in one of the columns, for example an interface in the *From* column, and select *Find and Replace*. All policies in all policy packages are searched, and all occurrences of the found object are displayed in the *Find and Replace* dialog box.

<!-- page 400 -->

**5.** Select the checkbox for the entries that include the object you want to replace. **6.** In the *Replace with* box, select one or more objects to use instead. **7.** Click *Replace*. The objects are replaced, and the results are displayed. **8.** (Optional) Click *Export to PDF* to download a PDF summary of what objects were replaced.
