---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Managing policy packages"
pages: [427, 445]
---

# Managing policy packages

<!-- page 427 -->

Policy packages can be created and edited, and then assigned to specific devices in the ADOM. Folders can be created for the policy packages to aid in the organization and management of the packages.

FortiManager shows the last opened Policy Package for easy navigation. After opening a Policy Package, log off and log on in the same browser. Navigate to *Policy and Objects* in the same ADOM. The last opened Policy Package is shown.

Not all policy and object options are enabled by default. To configure the enabled options, go to *Policy & Objects > Tools > Feature Visibility* and select your required options. See Feature visibility on page 426

All of the options available from the *Policy Packages* menu can also be accessed by right-clicking anywhere in the policy tree menu.

This section contains the following topics:

- Creating policy packages:

- Create new policy packages on page 428

- Clone a policy package on page 430

- Create new policy package folders on page 429

- Editing policy packages:

<!-- page 428 -->

- Edit a policy package or folder on page 429

- Remove a policy package or folder on page 430

- Installing policy packages:

- Assign a global policy package on page 431

- Policy package installation targets on page 439

- Install a policy package on page 432

- Reinstall a policy package on page 435

- Schedule a policy package install (recurring or one-time) on page 437

- Additional features:

- Perform a policy consistency check on page 441

- View logs related to a policy rule on page 443

- Find and replace objects on page 444

- Export and import policy packages across ADOMs on page 445

- Export a package's policies as an Excel or CSV file on page 439

## Create new policy packages

**To create a new global policy package:**

**1.** Ensure that you are in the *Global Database* ADOM. **2.** Go to *Policy & Objects*. **3.** From the *Policy Package* dropdown menu, select *New* or right-click beneath *Policy Packages* in the tree menu and select *New*. The *Create New Policy Package* window opens. **4.** Enter a name for the new global policy package. **5.** (Optional) Click the *In Folder* button to select a folder. **6.** (Optional) Select the *Central NAT* checkbox to enable *Central SNAT* and *Central DNAT* policy types. **7.** Click *OK* to add the policy package.

**To create a new policy package:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects* . **3.** From the *Policy Package* dropdown menu select *New* or right-click beneath *Policy Packages* in the tree menu and select *New*. The *Create New Policy Package* window opens.

<!-- page 429 -->

**4.** Configure the following details, then click *OK* to create the policy package.

| **Name** | Enter a name for the new policy package. |
|---|---|
| **Central NAT** | Select the *Central NAT* check box to enable *Central SNAT* and *Central* *DNAT* policy types. |
| **NGFW Mode** | Select the NGFW mode, *Profile-based* (default) or *Policy-based*. |
| **Policy Offload Level** | Select the policy offload level. When configuring hyperscale policies, select *Full Offload*. |
| **In Folder** | Optionally, click the *In Folder* button to select a folder for the policy package. |

## Create new policy package folders

You can create new policy package folders within existing folders to help you better organize your policy packages.

**To create a new policy package folder:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** From the *Policy Package* dropdown menu select *New Folder* or right-click in the tree menu beneath *Policy* *Packages* and select *New Folder*. The *Create New Policy Folder* window opens. **4.** Enter a name for the new policy folder. **5.** (Optional) Click the *In Folder* button to nest the new folder inside another folder. **6.** Click *OK*. The new policy folder is displayed in the tree menu.

## Edit a policy package or folder

Policy packages and policy package folders can be edited and moved as required. You can also review the revision history to troubleshoot issues.

<!-- page 430 -->

Changes made to a policy package are displayed in the *Revision History* table at the bottom of the page. To view the history, select a revision in the table and click *View Diff*, or double-click the revision. You can also access the table by right-clicking a policy in the tree menu and selecting *Policy Revision*.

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

<!-- page 431 -->

## Assign a global policy package

Global policy packages can be assigned or installed to all policy packages in an ADOM or to selected policy packages within the ADOM.

Each policy package can have only one global policy package assigned, but an ADOM can include multiple global policy packages.

Administrators can also assign and install multiple global policy packages in a single operation using batch assign and install. See Assign and install global policies as a single operation on page 1224.

This topic explains how to configure the assignment of a single global policy package.

**Assignment pane actions**

In the *Assignment* pane you can edit the ADOM list, delete ADOMs from the list, assign and unassign ADOMs, and edit the ADOM assignment settings.

**To assign an individual global policy package:**

**1.** Ensure you are in the *Global Database* ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package, click *Assignment*. The ADOM assignment list is displayed in the content pane.

**4.** Select *Add ADOM* to add an ADOM to the assignment list. The *Add ADOM to Global Policy Package* dialog opens. **a.** In the *Select ADOMs* dropdown, select on or more ADOM, and click *OK*. **b.** Select the global policy packages that will be assigned to the specified ADOM(s) from one of the following options:

- *All Policy Packages*: Assigns the global policy package to all local policy packages in the ADOM.

- *All Policy Packages Except Specified Ones*: Assigns the global policy package to all local policy packages in the ADOM *except* the specified ones.

- *Specify Policy Packages to Assign*: Assigns the global policy package to *only* the specified local policy packages in the ADOM.

<!-- page 432 -->

These options are not presented when you select more than one ADOM. You can configure these settings after adding the ADOMs by selecting the ADOM in the assignment table and clicking *Edit ADOM*.

**c.** Click *OK* to save your changes.

**5.** Select an ADOM in the *Assignment* table, and click *Action > Assign* from the toolbar. The *Assign* dialog box opens. **6.** Select the *Assign Global Policy Package* options:

- *Global Objects*: Select whether you want to assign only used objects or all objects to the ADOM.

- *Automatically Install Policies to ADOM Devices*: Enable this option to automatically install the global policies to devices in the ADOM.

- *Leave Meta Variable As-Is*: Enable this option to allow metadata variables to be passed from the global ADOM into the local ADOM without resolving them. When enabled, the metadata variables used in the global policy will be resolved using matching local metadata variables. **7.** Click *Start Assignment* to assign the global policy package to the selected ADOMs. The *ADOM Policy Packages* column in the *Assignment* table displays if the global policy package is assigned to all policy packages or a partial number of policy packages in the ADOM.

## Install a policy package

You can install policy packages from FortiManager to target devices using the Install Wizard. Policy packages can be installed individually or as part of a bulk installation where multiple policy packages in the ADOM are selected and installed in a single operation.

When policy packages are installed, objects referenced in the policy are installed to the target device. Default or per-device mappings must exist for the objects or the installation will fail.

Some objects that are not directly referenced in the policy are also installed to the target device, such as FSSO polling objects, address and profile groups, and CA certificates.

Some objects that exist on the FortiGate that are not referenced in the policy package will be removed from the FortiGate. This may be noticed when installing a policy package for the first time after adding a device to FortiManager. If you anticipate needing those objects in the future, make sure those objects are present in

<!-- page 433 -->

*Policy & Objects* before proceeding with the installation. To ensure that those objects are present in *Policy &* *Objects* you can use the *Add ALL Objects* option when importing a policy.

Policies within a policy package can be configured to install only on specified target devices. See Installing policies to specific devices on page 523.

**To install a policy package to a target device:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Ensure that the policy package has the required installation targets. For more information on editing the installation targets, see Policy package installation targets on page 439. **4.** Click *Install Wizard* from the toolbar or right-click a policy and select *Install Wizard*. The *Install Wizard* opens. **5.** Follow the steps in the install wizard to install the policy package. You can select to install policy package and device settings or install the interface policy only. For more information on the install wizard, see Installing policy packages and device settings on page 200.

**To install multiple policy packages in a single operation:**

**1.** In a local ADOM, go to *Policy Packages > All Policy Packages*. **2.** Select multiple policy packages, and click *Install Wizard*. The installation wizard opens. **3.** Select multiple policy packages and the target devices.

<!-- page 434 -->

**4.** Click *Install*.

**5.** Complete the wizard to install all selected policy packages in a single batch operation.

<!-- page 435 -->

## Reinstall a policy package

You can reinstall a policy package in *Policy & Objects* or *Device Manager*.

**To reinstall a policy package:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Perform one of the following actions:

- From *Policy & Objects*: **i.** Go to *Policy & Objects > Policy Packages*, and select a policy package. **ii.** In the toolbar, select the *Install Wizard* dropdown and choose *Re-install Policy*.

- From the *Device Manager* **i.** Go to *Device Manager*, and select devices or VDOMs in the devices table. You can select more than one device at a time.

Devices with different policy packages may be selected at the same time for re-installation. This is particularly useful when multiple policy packages share a resource, such as an address object. Any update to this shared resource will cause multiple policy packages to become modified.

**ii.** In the toolbar, select the *Install* dropdown and choose *Re-install Policy*. **3.** A message is displayed asking you to confirm if you want to re-install the policy. Click *OK*.

<!-- page 436 -->

After data is gathered, the *Re-install Policy Package* window is displayed.

**4.** (Optional) View a preview of the installation. You can preview multiple devices at the same. **a.** Click the *Install Preview* button. After data is gathered, the *Install Preview* page is displayed.

**b.** Click the *Download* or *Download All* button to download a text file of the preview information for one or all devices. **c.** Click the *Close* button to close the page and return to the wizard.

<!-- page 437 -->

**5.** (Optional) View the difference between the current policy package and the policy in the device. **a.** Click the *Policy Package Diff* button. After data is gathered, the *Policy Package Diff* page is displayed.

**b.** Click the *Details* links to view details about the changes to the policy, specific policies, and policy objects. **c.** Click *Close* to close the page and return to the wizard. **6.** Click *Next* to begin the installation. The policy package is reinstalled to the target devices. When complete, you can optionally view and download the installation log and progress reports.

## Schedule a policy package install (recurring or one-time)

You can create, edit, and delete install schedules for policy packages.

<!-- page 438 -->

The *Schedule Install* menu option is available in the *Install Wizard* when selecting to *Install Policy* *Package & Device Settings*.

The following schedule options are available:

- **Recurring Schedule**: Set a recurring schedule. The latest policy package changes will be installed according to the specified frequency and run until the recurrence end date is reached or it will run indefinitely if there is no end date specified.

- **One Time Schedule**: Specify the date and time to install the latest policy package changes. This schedule will only run one time.

### One-time schedules

**To schedule a one-time install of a policy package to a target device:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select *Install Wizard*. The *Install Wizard* opens. **4.** Select *Schedule Install*. **5.** Select *One Time Schedule*, and set the install schedule date and time. **6.** Select *Next*. In the device selection screen, edit the installation targets as required. **7.** Select *Next*. In the interface validation screen, edit the interface mapping as required. **8.** Select *Schedule Install* to continue to the policy and object validation screen. In the ready to install screen you can copy the log and download the preview text file.

### Recurring schedules

**To schedule a recurring install of a policy package to a target device:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select *Install Wizard*. The *Install Wizard* opens. **4.** Select *Schedule Install*. **5.** Select *Recurring Schedule*, and set the install schedule recurrence frequency, date and time, and recurrence end date. **6.** Select *Next*. In the device selection screen, edit the installation targets as required. **7.** Select *Next*. In the interface validation screen, edit the interface mapping as required. **8.** Select *Schedule Install* to continue to the policy and object validation screen. In the ready to install screen you can copy the log and download the preview text file.

<!-- page 439 -->

### Editing or canceling schedules

**To edit or cancel an install schedule:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Click the clock icon next to the policy package name in the *Policy Package* tree. The *Edit Install Schedule* dialog box is displayed. **4.** Select *Cancel Schedule* to cancel the install schedule, then select *OK* in the confirmation dialog box to cancel the schedule. Otherwise, edit the install schedule as required and select *OK* to save your changes.

## Export a package's policies as an Excel or CSV file

You can export a policy package's policies into a Microsoft Excel or CSV file.

**To export a package's displayed policies as an Excel file:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select a policy package in the tree menu to view its policies. **4.** Right-click on the policy package in the tree menu and select *Export Displayed Policies to Excel*. The displayed policies are downloaded to your management computer as an Excel file.

**To export all package's policies as a CSV file:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Right-click on a policy package in the tree menu and select *Export All Package Policies to CSV*. The package's policies are downloaded to your management computer as a CSV file.

## Policy package installation targets

The *Installation Targets* pane allows you to view the installation target, config status, policy package status, and schedule install status, as well as edit installation targets for policy package installs.

To view installation targets, go to *Policy & Objects > Policy Packages*. In the tree menu for the policy package, select *Installation Targets*.

The following information is displayed:

| **Installation Target** | The installation target and connection status. |
|---|---|
| **Config Status** | See the table below for config status details. |
| **Policy Package Status** | See the table below for policy package status details. |

<!-- page 440 -->

The following table identifies the different available config statuses.

| **Config Status** | **Icon** | **Description** |
|---|---|---|
| **Synchronized** | Green check | Configurations are synchronized between FortiManager and the managed device. |
| **Modified** | Yellow triangle | Configurations are modified on FortiManager and not synchronized between FortiManager and the managed device. |
| **Auto-update** | Green check | Configurations modified on the managed device are auto synced to FortiManager. |
| **Modified (recent auto-** **updated)** | Yellow triangle | Configurations are modified on FortiManager and configurations modified on the managed device are auto synced to FortiManager. |
| **Out of Sync** | Red X | Configurations are modified on the managed device and not synced to FortiManager. |
| **Conflict** | Red X | When one of the following happens: • Install failed • Configurations are modified on both FortiManager and the managed device, and not auto synced to FortiManager. |
| **Unknown** | Gray question mark | When one of the following happens: • Connection goes down • No revision is generated, like added model device |

The following table identifies the different available policy package statuses.

| **Policy Package Status** | **Icon** | **Description** |
|---|---|---|
| **Imported** | Green check | Policies and objects are imported into FortiManager. |
| **Synchronized** | Green check | Policies and objects are synchronized between FortiManager and the managed device. |
| **Modified** | Yellow triangle | Policies or objects are modified on FortiManager. |
| **Out of Sync** | Red X | Policies or objects are modified on the managed device. |
| **Policy Package Status** | **Icon** | **Description** |
| **Unknown with policy** **package name** | Gray question mark | Configurations of the managed device are retrieved on FortiManager after being imported/installed. |
| **Never Installed** | Yellow triangle | No policy package is imported or installed. |

<!-- page 441 -->

When importing a device with agentless FSSO configured (that is, the device polls the AD servers), the status of all policy packages that reference *user fsso-polling* is *Modified*. This is because FortiManager sends all fsso-polling objects to all devices that are using agentless FSSO.

The following options are available:

| **Add** | Select to add installation targets (device/group) for the policy package selected. Select the add icon beside *Device/Group* to select devices. |
|---|---|
| **Delete** | Select to delete the selected entries from the installation target for the policy package selected. |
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

A policy consistency check can be automatically performed during every install.

<!-- page 442 -->

Enabling or disabling automatic policy checks during installation is configured per-ADOM, and can be managed in the ADOM's settings.

When enabled, you can configure what action should occur when a conflict is detected by an automatic policy check, including continuing with the installation or stopping the installation.

For more information on configuring ADOM policy check settings, see Editing an ADOM on page 1204

### Performing a policy check

**To perform a policy check:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select a policy package or folder, and from the *Policy Package* menu, select *Policy Check*. The *Policy* *Consistency Check* dialog box opens. **4.** To perform a new consistency check, select *Perform Policy Check*, then click *OK*.

- A policy consistency check is performed, and the results screen is shown.

- Duplicate object occurrences are displayed. The duplicate object check is performed for each category when it is expanded. You can set the number of objects to check for duplicates using the dropdown. The default is 100. When exporting the policy consistency check to PDF, the duplicate object check is performed across all categories.

<!-- page 443 -->

**5.** (Optional) Click the *Export to PDF* icon next to the *Policy Package Consistency Check* to download a copy of the consistency check.

**6.** (Optional) Click the *Export to CSV* or *Export to PDF* icons next to the *Policy Hit Count Report* to download a copy of the hit count report.

### Viewing policy consistency results

**To view the results of the last policy consistency check:**

**1.** Select the ADOM for which you performed a consistency check. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select a policy package or folder, and from the *Policy Package* menu, select *Policy Check*. The *Policy* *Consistency Check* dialog box opens. **4.** To view the results of the most recent consistency check, select *View Last Policy Consistency Check* *Result*, then click *OK*. The *Policy Consistency Check* window opens, showing the results of the last policy consistency check.

## View logs related to a policy rule

After you add a FortiAnalyzer device to FortiManager by using the Add FortiAnalyzer wizard, you can view the logs that it receives. In the *Policy & Objects* pane, you can view logs related to the UUID for a policy rule. You can also use the UUID to search related policy rules.

See also Add FortiAnalyzer or FortiAnalyzer BigData on page 155.

**To view logs related to a policy rule:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*.

<!-- page 444 -->

**3.** From the *Column Settings* menu in the toolbar, select *UUID*. The UUID column is displayed. **4.** Select a policy package. **5.** In the content pane, right click a number in the *UUID* column, and select *View Log*. The *View Log by UUID: <UUID>* window is displayed and lists all of the logs associated with the policy ID.

## Find and replace objects

You can find and replace objects used in multiple policies and policy packages. Some objects can be replaced with multiple objects.

**To find and replace objects:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select a policy package, and then select a policy. Details for the policy are displayed in the content pane. **4.** In the content pane, right-click an object in one of the columns, for example an interface in the *From* column, and select *Find and Replace*. All policies in all policy packages are searched, and all occurrences of the found object are displayed in the *Find and Replace* dialog box.

**5.** Select the checkbox for the entries that include the object you want to replace. **6.** In the *Replace with* box, select one or more objects to use instead. **7.** Click *Replace*. The objects are replaced, and the results are displayed. **8.** (Optional) Click *Export to PDF* to download a PDF summary of what objects were replaced.

<!-- page 445 -->

## Export and import policy packages across ADOMs

Policy packages can be moved or copied to another ADOM by exporting them from the originating ADOM and then importing them on the target ADOM.

Policy packages are exported as encrypted files with password protection. A password must be configured when creating the export file. This password must be entered when importing the policy package on the target ADOM.

When the exporting policy package contains a policy block, both the policy and policy block will be exported together.

Policy packages can only be imported into ADOMs that are on the same version as the originating ADOM. For example, if a policy package is exported from a ADOM on version 7.6, it can only be imported into another ADOM on version 7.6.

**To export a policy package from an ADOM:**

**1.** Enter the target ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select *All Policy Packages* in the tree menu. **4.** Choose one or more policy packages in the table. **5.** In the toolbar, select *More > Export Package*. **6.** In the *Password* field, enter a password for the file, and then enter it again in the *Confirm Password* field. **7.** Click *OK* to export the file.

**To import a policy package in an ADOM:**

**1.** Enter the target ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select *All Policy Packages* in the tree menu. **4.** In the toolbar, select *More > Import Packages*. **5.** In the *File* field, browse to the file location or drag-and-drop it into the selection window. **6.** In the *Password* field, enter the password set when the policy package was exported. **7.** Click *OK*.
