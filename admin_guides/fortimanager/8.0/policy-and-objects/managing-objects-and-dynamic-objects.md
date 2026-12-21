---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Managing objects and dynamic objects"
pages: [574, 650]
---

# Managing objects and dynamic objects

<!-- page 574 -->

All objects within an ADOM are managed by a single database unique to that ADOM. Objects inside that database can include items such as addresses, services, intrusion protection definitions, antivirus signatures, web filtering profiles, etc. For more information on the ADOM database, see the ADOM and policy layer on page 56.

Some objects include the option to enable dynamic mapping to map a single logical object to a unique definition based on the device or platform. When this feature is enabled, a table is displayed within the object configuration pane which lists the dynamic mapping information. See Dynamic mapping on page 606.

When making changes to an object within the object database, changes are reflected immediately within the policy table in the GUI; no copying to the database is required. If partial install is enabled, the edited object can be pushed to all the devices that currently use it. See Installing objects on page 581

**Feature visibility**

Not all objects are enabled by default. Some features must be enabled before they are visible in the GUI. See Feature visibility on page 426. Some objects can only be configured using the *CLI Configurations* menu. See CLI configurations on page 616

Objects and dynamic objects are managed from the tree menu under *Policy & Objects* (or on the bottom half of the screen when dual pane is enabled). The available objects vary depending on the ADOM's version because the ADOM version aligns with a particular FortiOS syntax version. For more information on ADOM versions, see ADOM versions on page 1209.

<!-- page 575 -->

Objects are used to define policies, and policies are assembled into policy packages that you can install on devices. Policy packages are managed under *Policy Packages* in *Policy & Objects* (on the top half of the screen when dual pane is enabled).

When you view a policy in a policy package, you can edit the policy by dragging objects from other columns, policies, or the object selector frame and dropping the objects in cells in the policy. For more information see Drag and dropping objects on page 522.

On the object configuration panes, you can see whether an object is used in the *Used* column, and you can right-click on an object to find out where the object is used (*Where Used*) or to add the object to a group (*Grouping*). See Viewing objects on page 583.

FortiManager objects are defined either per ADOM or at a Global Database level.

When managing objects, you can click the *Full Screen/Exit Full Screen* option in the toolbar to toggle full screen mode for the currently displayed table.

## Creating objects

Objects can be created as global objects or for specific ADOMs.

**To create a new object:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and select the object type the tree menu. For example, view firewall addresses by going to *Firewall Objects > Addresses*. The firewall address list is displayed in the content pane. The available address or address group lists are selectable on the content pane toolbar. **3.** From the *Create New* menu, select the type of address. In this example, *Address* was selected. The *Create* *New Address* pane opens.

<!-- page 576 -->

Some object configurations allow you to add the object to a group. This options are not available for all objects.

**4.** Enter the required information, then click *OK* to create the new object. A change note is required when creating or editing objects.

**Application signature and custom IPS signature IDs**

If you create Security Profiles that include Application Signature or Custom IPS Signature with the same ID for multiple VDOMs, FortiManager will automatically change the ID. For example, multiple VDOMs in a FortiGate device having the same Custom IPS Signature will have different IDs assigned by FortiManager while installing the policy. The Custom IPS Signature name will remain the same, but the ID will be different for each VDOM. The automatic change of ID affects the `attack_id` in Custom IPS Signature and `attack_id` or `vuln_` `id` in Application Signature. The change in ID may occur even when importing a policy from FortiGate device and re-installing the policy. You can view the modified ID in the Install Wizard by clicking *Install Preview*. Alternatively, you can also go to *Device Manager > [FortiGate_Name] > CLI Configurations> ips* or *Device Manager >* *[FortiGate_Name] > CLI Configurations> application* to view the modified ID for the particular VDOM.

**Global Database objects**

If you create an object in the Global Database, and assign the object to a regular ADOM, you cannot delete the object from the Global Database. You must unassign the object from the regular ADOM before deleting it from the Global Database.

### Color code an object

Objects can be color coded for easy identification.

**To color code an object from the object configuration menu:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and select the object type the tree menu. For example, view normalized interfaces by going to *Normalized Interface*. **3.** In the content pane, click *Create New*. The object configuration window opens.

<!-- page 577 -->

**4.** In the *Color* field, click *Change* to select a new color code for the object. **5.** Click *OK*.

**To color code an object from the toolbar:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and select the object type the tree menu. **3.** Select an existing object from the table, and click *More > Change Color* in the toolbar. **4.** Select a color code, and click *OK*.

If a color code is not selected while creating an object, black is assigned as the default color.

### Creating an IPv6 address template

Create an IPv6 address template with predefined parameters. The template can then be applied when creating a new IPv6 address.

**To create an IPv6 address template:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Firewall Objects > Addresses*. The address list is displayed in the content pane. The available interfaces are selectable on the content pane toolbar.

<!-- page 578 -->

**3.** From the *Create New* menu, select *IPv6 Address Template*. The *IPv6 Address Template* pane opens.

**4.** Select or specify the values for the following and click *OK*:

| **Name** | Specify the name for the IPv6 address template. |
|---|---|
| **IPv6 Address Prefix** | Specify a prefix for the IPv6 address. |
| **Subnet Segments** | There can only be six subnet segments. These can either be predefined or user created subnet segments. Select one of the following predefined subnet segments: • country • state • city • site • lan • vlan |
| **Create New** | To create a new segment, you must delete one of the existing predefined segments if you already have six subnet segments. Click *Create New*. Specify the *Segment Name*, *Bits*, and toggle *Exclusive* to *Enable* or *Disable*. Click *OK*. |
| **Edit Segment** | Click *Edit Segment*. Edit the *Segment Name*, *Bits*, and toggle *Exclusive* to *Enable* or *Disable*. Click *OK*. |
| **Edit Values for Segment** | Click *Edit values for Segment*. Click *+* to add a row. Specify the *Name*, select the *Format*, and specify the *Value*. Click *OK*. |
| **Delete** | Select one or more subnet segments and click *Delete*. |

The administrator can only define 6 segments and each segment can have a maximum of 16 bits. The administrator can toggle *Exclusive* to *Enable* to only choose from the predefined segments.

<!-- page 579 -->

## Managing objects

Once an object has been created, you can manage it in various ways:

- Edit an object on page 579

- Remove an object on page 580

- Clone an object on page 580

- Promote an object to Global Database on page 580

- Installing objects on page 581

- Export IPS and Application Control signatures to CSV file format on page 582

### Edit an object

After editing an object, the changes are immediately reflected within the policy table in the GUI; no copying to the database is required. If partial install is enabled, the edited object can be manually pushed to all devices currently using that object, see Installing objects on page 581.

Changes made to an object are displayed in the *Revision History* table at the bottom of the page. To view the history, select a revision in the table and click *View Diff*, or double-click the revision.

**To edit an object:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** In the tree menu, select an object type. The content pane displays the objects for the object type. **4.** Select an object, then click *Edit*. **5.** Edit the information as required. **6.** In the *Change Note* field, describe the edit. **7.** Click *OK*.

Objects can also be edited directly from the policy list and *Object Selector* frame by right-clicking on the object and selecting *Edit*.

When an object is added to a policy package , the object is available in all devices that are part of the ADOM. If the object is renamed on a device locally, FortiManager automatically syncs the object to the ADOM and applies the change to all devices in the ADOM.

**To revert a change:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** In the tree menu, select an object type. The content pane displays the objects for the object type. **4.** Select an object, then click *Edit*. **5.** In the *Revision History* table, select a revision and click *Revert*.

<!-- page 580 -->

**6.** Click *OK*.

### Remove an object

**To delete an object:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** In the tree menu, select an object type. The content pane displays the objects for the object type. **4.** Select the object, and click *Delete*.

### Deleting used objects

You can delete objects referenced by a policy or other objects. When deleting a used object, a dialog appears allowing you to view where the object is being used.

- Click *Where Used* to see where the object is being used.

- Click *Delete Anyway* to delete the object.

You can configure whether forced deletion of used objects is allowed using the following CLI command:

```
config system admin setting
    set objects-force-deletion {enable | disable}
```

This setting is enabled by default, allowing administrators to force the deletion of used objects. Disabling this setting prevents the deletion of used objects.

### Clone an object

If a new object that you are creating is similar to a previously created object, the new object can be created by cloning the previous object.

**To clone an object:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and locate the object to clone. **3.** Right-click an object, and select *Clone*. The *Clone* pane is displayed. **4.** Adjust the information as required, and click *OK* to create the new object.

### Promote an object to Global Database

Existing or newly created ADOM-level objects can be promoted to the Global Database.

<!-- page 581 -->

**To promote an object:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and select the object type that you want to promote. For example, view the interface by going to *Normalized Interface*. The interface list is displayed in the content pane. The available interfaces are selectable on the content pane toolbar. **3.** Right-click the object and select *Promote to Global*.

**4.** If you want to rename the object, specify a new name in the *New Name* field. Leave the *New Name* field blank to keep the original name for the object. **5.** Click *Promote*.

The object is now promoted to the Global Database.

### Installing objects

Objects can be manually installed to all devices that are currently using that object. Partial install must be enabled in the CLI for this option to be available.

**To enable partial install:**

In the FortiManager CLI, enable partial install::

```
config system global
    set partial-install enable
end
```

**To install objects to devices:**

**1.** Locate the objects to install. **2.** Select the objects then click *More >* *Install Object(s)* in the toolbar, or right-click on the objects and select *Install Object(s)*. The *Install Object(s)* dialog opens. **3.** Select the target devices. **4.** (Optional) Click the *Install Preview* button to preview the installation.

- If you attempt to install an object that is not used in a policy, the device list displays *No* *record found*.

- If you attempt to install an object with invalid configuration, *Install Preview* displays the configuration errors.

- In *Install Preview*, metadata variables used in objects display the real value.

- Administrators with a restricted profile can use *Install Preview* for partial installs.

**5.** Click *Install*. The objects are installed to the selected devices.

<!-- page 582 -->

After an object is installed to a device, policy packages will be flagged as modified until the next time the packages are installed.

Global database objects cannot be installed to devices.

### Export IPS and Application Control signatures to CSV file format

You can export Intrusion Prevention signatures (IPS) and Application Control signatures to a file CSV format.

**To export signatures to CSV format:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Security Profiles > Application Control/Intrusion Prevention* **3.** Click *Create New* to create a new object, or double-click an exiting object to open it for editing. **4.** Under *Application and Filters Overrides/IPS Signatures and Filters*, click *Create New*. **5.** Select the *Type* as *Application* or *Signature*, and click *Add*. The *Add Signatures* dialog box is displayed.

**6.** Click *Export to CSV*. The *Export to CSV* dialog box is displayed.

<!-- page 583 -->

**7.** (Optional) Change the file name. **8.** Select whether to export all columns or only customized columns. **9.** Click *OK*.

## Viewing objects

Once an object has been created, you can use the FortiManager GUI to find objects in the following ways:

- Search objects on page 583

- Search for objects while viewing a policy on page 583

- Find unused objects on page 585

- Find and merge duplicate objects on page 585

- Preview the JSON request or CLI script for an object on page 586

- Expanding or collapsing objects in the policy table on page 586

- Cross-ADOM search on page 587

### Search objects

The search objects tool allows you to search objects based on keywords.

**To dynamically search objects:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and select an object type from the tree menu, for example *Firewall Objects*. **3.** In the search box on the right side of the toolbar, type a search keyword. The results of the search are updated as you type and displayed in the object list.

Select *View > Icon View* to view the objects as icons. Select *View > Table View* to view the objects in a table format.

### Search for objects while viewing a policy

Object search can be done using a persistent search menu which is available when viewing policies, and the search extends to all object types.

The persistent object search menu is disabled by default and can be enabled through the CLI.

<!-- page 584 -->

**To enable the persistent object search menu:**

**1.** Enter the following commands in the FortiManager CLI:

```
config system global
       set gui-object-search enable
end
```

**To use the persistent search menu:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the toolbar, select *More > Object Search*.

The *Object Search* slide in menu appears with the following features:

- See which objects are configurable to which policy fields.

- Perform searches, create new objects, edit existing objects, and see where an object is used.

- Assign objects from the search panel to a policy by dragging and dropping the object into the corresponding column. FortiManager only supports the drag-and-drop object feature when the object is placed in the column of the same category.

<!-- page 585 -->

### Find unused objects

**To find unused objects:**

**1.** Go to *Policy & Objects*. **2.** From the *Tools* menu, select *Find Unused Objects*. The *Unused Objects* dialog box is displayed. **3.** Optionally, you can select an unused object from the table and then click *Delete* to delete the unused object. **4.** When you are done, click *Close*.

The *Used* column on the *Object Configurations* pane will also show you if an object is used or not.

### Find and merge duplicate objects

Duplicate objects have the same definition, but different names. You can find duplicate objects and review them. You then have the option to merge duplicate objects into one object.

**To find duplicate objects:**

**1.** Go to *Policy & Objects*. **2.** From the *Tools* menu, select *Find Duplicate Objects*. The *Duplicate Objects* dialog box is displayed. **3.** Review the groups of duplicate objects. **4.** Click *Merge* to merge a group of duplicate objects into one object.

<!-- page 586 -->

**5.** When you are done, click *Close*.

### Preview the JSON request or CLI script for an object

You can preview and copy the JSON API requests or CLI script changes for an object.

**To preview the JSON request or CLI script when editing an object:**

**1.** At the bottom of the editor window, click *Preview*. **2.** In the *Preview* page, you can view the JSON API request or requests.

- Click *Show modified changes only* to toggle between viewing the full JSON API request or modified changes only.

- Click *Copy to clipboard* to copy the JSON API request to your clipboard. **3.** Click the *CLI Script*tab to view the CLI script.

- Click *Copy to clipboard* to copy the CLI script to your clipboard.

### Expanding or collapsing objects in the policy table

By default, FortiManager displays up to a maximum number of 5 objects within each cell of the policy table. When there are more than 5 objects, only the first 4 are displayed and a label is added to indicate the number of hidden objects. You can hover your mouse over the label to view the hidden objects in a pop-up window.

<!-- page 587 -->

You can toggle between showing all policy objects in the table or collapsing them by clicking *Tools* in the toolbar and selecting the *Show All Policy Objects* or *Collapse Policy Objects* options.

### Configuring the number of default objects to display

The maximum number of objects that are shown in a cell before they are collapsed can be configured using the following FortiManager CLI:

```
 config system global
    set gui-max-objects-per-row <value>
end
```

The value can be set between 3 and 100. The default is 5.

### Cross-ADOM search

You can search for address, IP pool, and Virtual IP objects across multiple ADOMs using the *Cross-* *ADOM Search* option located in the *Tools* menu.

**To perform an object search across ADOMs:**

**1.** Go to *Policy & Objects*. **2.** In the toolbar, select *Tools > Cross-ADOM Search*. The *Cross-ADOM Search* window appears.

<!-- page 588 -->

**3.** Configure your search parameters:

| **Category** | Search the object category to search from one of the following: • Address • IP Pool • Virtual IP |
|---|---|
| **Value** | Enter the search string. Search can include the object name or IP. You can toggle strict searching on or off by clicking the *Strict* icon. Strict search only works for IPs. You cannot use strict search to search for object names. |

> Strict search only works for IPs. You cannot use strict search to search for object names.

| **ADOMs** | Choose the ADOMs to include in the search. Multiple ADOMs can be selected. |
|---|---|

**4.** Click *Search*. Results are displayed in a table below. **5.** From the results table, you can optionally promote an object to the Global ADOM or export the results to a CSV.

<!-- page 589 -->

**To promote an object to the Global:**

**1.** From the results table, select one or more entries. **2.** Click *Promote* at the top of the table.

**3.** Optionally, you can rename the object being promoted to the Global ADOM if required.

**4.** Click *Promote*.

The ADOM where the object is currently located must match the Global Database ADOM version.

**To export results into CSV file:**

**1.** From the results table, select one or more entries. **2.** Click *Export to CSV*.

<!-- page 590 -->

**3.** Enter a file name, and click *OK*.

All of the displayed entries in the table will be exported into a CSV file.

## Normalized interfaces

A normalized interface defines specific mapping rules that maps local interface names to logical interface names across different FortiGate models. These rules are applied on a per-device and/or per-platform basis, allowing for flexibility in policy management.

When using a normalized interface in a policy, the system prioritizes per-device mappings over per-platform mappings, with the first match being used.

Default normalized interfaces are created when ADOMs are established, containing pre-defined per-platform mapping rules for various FortiGate models. For example, port1 is mapped to port1, and WAN is mapped to WAN in default per-platform mapping rules. These default rules simplify policy deployment by allowing you to apply policies to FortiGates without requiring custom mapping rules.

You can create custom normalized interfaces that map logical interface names to different local interface names on different FortiGate models. For example, a normalized interface named "LAN" could be mapped to "port1" on one FortiGate and "port2" on another.

Normalized interfaces can also be used with zones, which are created using Device Manager. See Device zones on page 249.

When creating virtual wire pairs, you can select normalized interfaces to define logical interface connections.

Additionally, normalized interfaces support wildcard mapping rules that utilize regular expressions, enabling even greater flexibility in your policy management.

This section contains the following topics:

- Viewing normalized interfaces on page 591

- Viewing normalized interfaces mapped to devices and platforms on page 591

- Viewing where normalized interfaces are used on page 592

- Configuring normalized interface per-platform mapping rules on page 593

- Configuring normalized interface per-device mapping rules on page 594

- Deleting default normalized interfaces and mapping rules on page 595

<!-- page 591 -->

- Creating normalized interfaces on page 595

- Creating virtual wire pairs on page 598

- Modify existing interface-zone mapping on page 599

- Using virtual wire pairs in consolidated policy packages on page 600

### Viewing normalized interfaces

You can access the list of all normalized interfaces along with their associated mapping rules.

You can collapse or expand each normalized interface displayed in the table.

**To view normalized interfaces:**

**1.** Go to *Policy & Objects > Normalized Interface*. The list of normalized interfaces are displayed in the content pane. In the following example, the normalized interface named *dmz* is displayed, and it contains per-platform mappings for a number of FortiGate devices. The *dmz* normalized interface was added when an ADOM was created.

**2.** From the toolbar, select *Collapse All*. The list of normalized interfaces is displayed, but the mapping rules and mapped interface/zone information is hidden. **3.** From the toolbar, select *Expand All* . The list of normalized interfaces and the mapping rules as well as mapped interface/zone information are displayed.

### Viewing normalized interfaces mapped to devices and platforms

For each managed FortiGate device or platform, you can view the specific normalized interfaces that have been mapped to it using the *Normalized Interface Preview* feature. This allows you to quickly see not only the mapped interfaces but also the unmapped ones.

<!-- page 592 -->

**To view normalized interfaces mapped to devices/platforms:**

**1.** Go to *Policy & Objects > Normalized Interface*. **2.** From the *More* menu, select *Normalized Interface Preview*. The *Normalized Interface Mapping Preview* window is displayed.

**3.** Select the option to preview on either *Device* or *Platform*. **4.** From the dropdown list, select a device/device model. The mapping preview for the selected device/device model is displayed.

Scroll to the bottom to view unmapped interfaces. **5.** (Optional) Select a mapping, and click *Edit Per-device Mapping* or *Delete Per-device Mapping*. **6.** Click *Close*.

### Viewing where normalized interfaces are used

You can view what policy packages, policy blocks, and objects use a normalized interface.

**To view where normalized interfaces are used:**

**1.** Go to *Policy & Objects > Normalized Interface*. **2.** In the content pane, right-click a normalized interface, and select *Where Used*.

<!-- page 593 -->

The *Where <normalized interface name> is used* window displays the names of the policy packages, policy blocks, and objects using the selected normalized interfaces are identified.

**3.** Click *Close*.

### Configuring normalized interface per-platform mapping rules

You can edit per-platform mapping rules in normalized interfaces.

When you change mapping rules, the object is modified, and the status for any policy package that uses the modified object changes to *Modified* on the *Device Manager* pane. You must reinstall the affected policy packages again to provide the changes to the device.

Fields that support metadata variables are identified with the following magnifying glass icon . See ADOM-level metadata variables on page 617.

<!-- page 594 -->

**To configure per-platform mapping rules:**

**1.** Go to *Policy & Objects > Normalized Interface*. **2.** In the content pane, right-click a normalized interface, and select *Edit*. The *Edit Normalized Interface* pane appears. **3.** In the *Per-Platform Mapping* table, right-click a mapped device, and select *Edit* or click *Create New* to create a new rule.

**4.** Configure the options, and click *OK*. The mapping rule is saved. **5.** Click *OK*. The normalized interface is saved.

### Configuring normalized interface per-device mapping rules

When configuring normalized interfaces on your FortiManager, you can create an interface mapping for each managed FortiGate device.

**To create a new dynamic interface with per-device mapping:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Normalized Interface*, and click *Create New* . **3.** Enter a name and description for the interface. **4.** Expand *Per-Device Mapping*, and click *Create New*. The *Per-Device Mapping* dialog box opens. **5.** Select the device or VDOM in the *Mapped Device* field. **6.** Select the interface in the *Device Interface* field. **7.** Optionally, enable *Shaping Profile* to select a shaping profile for ingress and egress traffic with this normalized interface. **8.** Click *OK* to save the per-device mapping, and repeat this process to add additional mappings as required. **9.** Click *OK* to create the new dynamic interface object.

**To edit a dynamic interface's per-device mapping rules:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Normalized Interface*, and edit an existing interface.

<!-- page 595 -->

**3.** Expand *Per-Device Mapping*. Select a mapped device and click *Edit*. The *Edit Per-Device Mapping* dialog box opens. **4.** Configure the *Mapped Device* and/or *Mapped Interface Name* field, then click *OK*. **5.** Click *OK* to save the dynamic interface object.

### Deleting default normalized interfaces and mapping rules

When you create an ADOM, a set of default normalized interfaces is automatically generated.

These default normalized interfaces contain pre-defined per-platform mapping rules for various FortiGate models.

You can edit these default normalized interfaces as needed, allowing you to delete the normalized interface, and remove or modify the existing per-platform mapping rules.

**To delete per-platform mapping rules:**

**1.** Go to *Policy & Objects > Normalized Interface*. **2.** In the content pane, right-click a default normalized interface, and select *Edit*. The *Edit Normalized Interface* pane appears. **3.** In the *Per-Platform Mapping* table, select a mapped device, and click *Delete*. **4.** Click *OK*. The normalized interface is saved.

**To delete default normalized interfaces:**

**1.** Go to *Policy & Objects > Normalized Interface*. **2.** In the content pane, right-click a normalized interface, and select *Delete*. **3.** Click *OK*. The normalized interface is deleted.

### Creating normalized interfaces

To create a normalized interface, you need to define a logical name for an interface and map it to a physical interface or zone on one or more FortiGate devices or platforms. This allows you to apply policies and configurations consistently across multiple devices with varying interface naming conventions.

In order to use a physical interface name in a per-platform mapping rule in a normalized interface, you must first delete the default per-platform mapping rule from the default per-platform interface. Otherwise the *dynamic-interface default mapping has been used* error is displayed, and you cannot create the normalized interface. See Deleting default normalized interfaces and mapping rules on page 595.

<!-- page 596 -->

**To create normalized interfaces for zones:**

**1.** Go to *Policy & Objects > Normalized Interface*. **2.** Click *Create New*. The *Create New Normalized Interface* pane is displayed. **3.** Complete the *Name*, *Description*, and *Color* options.

**4.** Add a per-platform mapping. **a.** Click *Create New* under *Per-Platform Mapping*. The Create new Per-Platform Mapping dialog box is displayed.

**b.** In the *Model* list, select the model for which you created the zone. **c.** In the *Device Interface Name* box, type the name of the interface. **d.** Click *OK*. **5.** Add a per-device mapping. **a.** Click *Create New* under *Per-Device Mapping*. The *Create new Per-Device Mapping* dialog box is displayed.

<!-- page 597 -->

**b.** In the *Mapped Device* list, select the model for which you created the zone. **c.** In the *Device Interface* list, select the zone. **d.** Optionally, enable *Shaping Profile* to select a shaping profile for *Ingress* and *Egress* traffic. **e.** Click *OK*. **6.** Click *OK*.

### Wildcard normalized interfaces

A wildcard normalized interface uses regular expressions (regex) to match multiple physical interfaces or zones on FortiGate devices, simplifying the process of applying policies and configurations. With wildcard normalized interfaces, you can define a single logical name for an interface that applies to multiple devices with similar interface naming conventions.

For example, the regex wildcard pattern "`(?i).*off(ice)?[a-z0-9_]*`" can be used to match the following interface names with similar but different naming conventions:

- vl_office_001

- vl_Office_001

- vl_Off_001

- vl_offce_2001

- Office_vl_1001

- office_vl_1001

- vl_1001_office

- office_001

**Regular expression characters**

When using configuring normalized wildcard interfaces:

- `(?i)` - represents a case-insensitive match.

- `.`*(period)* - represents a single alpha-numeric character.

- `*` *(asterisk)* - represents zero or more characters.

- `(text)?` - represents optional text.

- `[a-z0-9_]` - matches any single "word" character, which includes any lowercase letter, digital number, or underscore.

**To create a wildcard normalized interface:**

**1.** Go to *Policy & Objects > Normalized Interface*. **2.** Click *Create New*. The *Create New Normalized Interface* pane is displayed. **3.** Complete the *Name*, *Description*, and *Color* options. **4.** Set the *Wildcard* toggle to the *ON* position, and enter the *Wildcard Interface* text using regex.

<!-- page 598 -->

**5.** Add a *Change Note*, and click *OK*. The wildcard interface can be used in firewall policies similar to a regular interface but will be interpreted as one or more interfaces that matched the defined wildcard pattern. During install, all matched objects are installed.

### Creating virtual wire pairs

A virtual wire pair consists of two interfaces that do not have IP addressing. All traffic received by one interface in the virtual wire pair can only be forwarded to the other interface, provided a virtual wire pair firewall policy allows this traffic. For more information, see the FortiGate/FortiOS Administration Guide.

**To create virtual wire pairs:**

**1.** Enable *Virtual Wire Pair Policy* in *Feature Visibility*. **2.** Go to *Policy & Objects > Normalized Interface* and select the *Virtual Wire Pair* tab. **3.** Click *Create New*. The *Create New Virtual Wire Pair* pane is displayed. **4.** In the *Name* box, type a name for the virtual wire pair. The name field supports metadata variables. See ADOM-level metadata variables on page 617. **5.** Click the *Interface Members* box. The list of normalized interfaces is displayed.

<!-- page 599 -->

**6.** Select one or more normalized interfaces, and click *OK*. **7.** Complete the remaining options, and click *OK*.

### Modify existing interface-zone mapping

Interfaces mapped to a zone locally on FortiGate devices are not visible in *Device Manager* on FortiManager. It is recommended to create objects in FortiManager instead of creating it on FortiGate devices locally. If an interface is already mapped to a zone in FortiGate, it must be unmapped first. A zone must be created in FortiManager, added to a policy and installed to FortiGate. For convenience and ease of use, it is better to manage Object Configuration and Interface Mapping from FortiManager.

**If an Interface is mapped to a Zone in FortiGate:**

**1.** Log on to the FortiGate device. **2.** Delete the Interface/Zone mapping from *Interfaces* > *[Interface_Name]* > *Delete*. **3.** Log on to FortiManager. **4.** Create a device zone named *Zone_One*, and map it to a physical interface: **a.** Go to *Device Manager > Device & Groups*. **b.** In the tree menu, select a device group. The devices are displayed in the lower tree menu. **c.** In the lower tree menu, double-click a device. The device database is displayed. **d.** Go to *Network > Interfaces*. **e.** Click *Create New > Device Zone*. **f.** In the *Zone Name* box type, *Zone_One*. **g.** Click the *Interface Member* box, select one or more physical interfaces, and click *OK*. The device zone is created. **5.** Map the device zone to a normalized interface:

<!-- page 600 -->

**a.** Go to *Policy & Objects > Normalized Interface*. **b.** Click *Create New*. The *Create New Normalized Interface* pane is displayed. **c.** In the *Name* box, type a name for the normalized interface. **d.** Under *Per-Device Mapping*, click *Create New*. The *Per-Mapping* dialog box is displayed. **e.** In the *Mapped Device* list, select the device. **f.** In the *Mapped Interface Name* select the device zone that you created, and click *OK*. The per-device mapping is created. **g.** Click *OK*. The normalized interface is created and mapped to the device zone. **6.** Create a new policy package named *New_Policy_Package*. **a.** Go to *Policy & Objects > Policy Packages*. **b.** From the *Policy Package* menu, select *New*. **c.** In the *Name* box, type a name for the policy package, such as *New_Policy_Package*. **d.** Set the remaining options, and click *OK*. The policy package named *New_Policy_Package* is created. **7.** Create a new policy for the policy package, and select the device zone. **a.** In the tree menu, select the new policy package, for example, the policy package named *New_Policy_* *Package*, and click *Create New*. The *Create New Firewall Policy* pane is displayed. **b.** In the *Name* box, type a name, such as *New_IPv4_Policy*. **c.** Include *Zone_One* in the policy, and click *OK*. The policy is saved. **8.** Assign the policy package to the device: **a.** In the tree menu, expand *New_Policy_Package*, and click *Installation Targets*. **b.** Click *Edit*, select the FortiGate, and click *OK*. **9.** Install the policy package to the FortiGate: **a.** Right-click *New_Policy_Package*, and select *Install Wizard*. **b.** Select *Install Policy Package & Device Settings*, and select the *New_Policy_Package* from the drop-down. **c.** Complete the installation as per the Install Wizard. *Zone_One* is now available on the FortiGate device and mapped.

A zone is installed to a FortiGate device only if it is created, mapped to an interface, included in the Policy Package, assigned to a device, and installed using the Install Wizard.

An interface cannot be reused if it is already mapped to a zone. To reuse an interface, first unmap it from the zone in *Object Configurations*, and then reinstall to the FortiGate device.

After a Virtual IP is created, it must be mapped to interfaces. If per-device mapping is used, the mapping will be visible immediately in *Device Manager > [ Device_Name] > Interface*.

### Using virtual wire pairs in consolidated policy packages

You can use a metadata variable as the name of the virtual wire pair (VWP) so that it can be dynamically mapped with the correct interfaces for the appropriate VDOM/FortiGate, allowing you to consolidate the rules under a single policy package.

<!-- page 601 -->

**To use a VWP in a consolidated policy package in a multi-VDOM setup:**

**1.** Create two normalized interfaces that are mapped to the two interfaces of the VDOMs. In this example, two normalized interfaces are created.

- *test1* is mapped to *port33* for the *root* VDOM and *port35* for the *profile1* VDOM.

- *test2* is mapped to *port34* for the *root* VDOM and *port36* for the *profile1* VDOM.

**2.** Create a metadata variable with dynamic mapping configured for each VDOMs. The *Value* field is the unique name of the VWP that will be installed on each VDOM.

- In this example, the metadata variable `vwpName` is created with value `bbb` for the *root* VDOM and `ccc` for the *profile1* VDOM.

<!-- page 602 -->

**3.** Create a new virtual wire pair object and use the configured metadata variable in the *Name* field. **4.** Add the normalized interfaces created in step one as *Interface Members*.

<!-- page 603 -->

**5.** Create a *Firewall Virtual Wire Pair Policy* using the VWP created in step three.

**6.** Install the policy to the FortiGate.

**Example copy log**

```
config system virtual-wire-pair
       edit "bbb"
               set member "port34" "port33"
       next
end
config firewall policy
       edit 1
               set uuid 975e51cc-777e-51ef-bfb5-***********
               set srcintf "port33" "port34"
               set dstintf "port34" "port33"
               set srcaddr "all"
               set dstaddr "all"
               set schedule "always"
               set service "ALL"
               set logtraffic all
               next
       end
next
config system virtual-wire-pair
       edit "ccc"
               set member "port36" "port35"
               next
       end
config firewall policy
       edit 1
```

<!-- page 604 -->
**Example copy log**

```
               set uuid 975e51cc-777e-51ef-bfb5-***********
               set srcintf "port35" "port36"
               set dstintf "port36" "port35"
               set srcaddr "all"
               set dstaddr "all"
               set schedule "always"
               set service "ALL"
               set logtraffic all
               next
       end
end
```

After the install, the FortiGate's VDOMs have the correct VWPs and policies.

- The *root* VDOM has the virtual wire pair *bbb* for *port33* and *port34*.

<!-- page 605 -->

The *root* VDOM has the *Firewall Virtual Wire Pair* policy between *port33* and *port34*.

- The FortiGate *profile1* VDOM has the virtual wire pair *ccc* for *port35* and *port36*.

<!-- page 606 -->

The *profile1* VDOM has the *Firewall Virtual Wire Pair* policy between *port35* and *port36*.

## Dynamic mapping

FortiManager offers advanced object management capabilities through its dynamic mapping feature. With this feature, you can define mappings for various objects on a per-device or per-platform basis. By leveraging per-device and per-platform mappings, you can streamline object management and simplify the process of deploying consistent configurations across your network.

This section includes the following topics:

- Per-device and per-platform dynamic mapping on page 606

- Dynamic device objects on page 608

- Dynamic local certificates on page 608

- Dynamic VPN tunnels on page 609

- Configuring per-device mapping for local users - EXAMPLE on page 615

- Configuring default mapping for dynamic local certificates - Example on page 610

### Per-device and per-platform dynamic mapping

Some objects support per-device and/or per-platform dynamic mapping allowing you to set object configurations for specific devices or platforms.

In the GUI, when the *Per-Device Mapping* or *Per-Platform Mapping* options are available, you can expand the option and click *Create New* to configure the dynamic mapping.

When using dynamic mapping, the devices or platforms specified will receive the configurations specified in the dynamic mapping rule. Devices or platforms which do not match the dynamic mapping will receive the default configuration set for the object.

<!-- page 607 -->

For more information about configuring normalized interfaces with dynamic mapping, see Normalized interfaces on page 590.

To configure a dynamic mapping using the CLI, the configuration for the mapping must be defined for the object using the *dynamic_mapping* (per-device mapping) and/or *platform_mapping*(per-platform mapping) command when available. CLI scripts must be run on a policy package instead of the device database. For information on running CLI scripts, see Scripts on page 276

Default mapping is only used when there is no per-device mapping for a particular device. You must have either a per-device mapping or a default mapping in a policy package. Otherwise, the policy package installation will fail. When you import a policy package, a per-device mapping is usually added when the object is already used by a FortiGate.

### Dynamic mapping examples

The following are a few example objects configured with dynamic mapping in the CLI:

**Example 1: Dynamic VIP**

```
config firewall vip
   edit "vip1"
   …
   config dynamic_mapping
      edit "FW60CA3911000089"-"root"
         set extintf "any"
         set extip 172.18.26.100
         set mappedip 192.168.3.100
         set arp-reply disable
      next
   end
end
```

**Example 2: Dynamic Address**

```
config firewall address
   edit "address1"
   …
   config dynamic_mapping
```

<!-- page 608 -->
**Example 2: Dynamic Address**

```
      edit "FW60CA3911000089"-"root"
         set subnet 192.168.4.0 255.255.255.0
      next
   end
end
```

**Example 3: Dynamic Interface**

```
config dynamic interface
   edit "1a1"
      set default-mapping enable
      set defmap-intf "1a1"
      config dynamic_mapping
         edit "1"-"root"
         set local-intf "a"
      next
   end
      config platform_mapping
         edit "FortiGate-40F"
         set intf-zone "ddd"
      next
   end
   next
end
```

### Dynamic device objects

Dynamic device objects can be mapped to FortiGate devices using per-device mapping.

**To view the dynamic device objects:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Go to *Tools > Feature Visibility*. **4.** Enable the chosen dynamic objects, and click *OK*. The following dynamic device objects are available:

- Dynamic local certificates on page 608

- Dynamic VPN tunnels on page 609

When an object is added to a policy package and assigned to an ADOM, the object is available in all devices that are part of the ADOM. If the object is renamed on a device locally, FortiManager automatically syncs the object to the ADOM.

### Dynamic local certificates

Create a dynamic local certificate to sync with devices using per-device mapping.

<!-- page 609 -->

**To create a dynamic local certificate:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Advanced > Dynamic Local Certificate*. **3.** Click *Create New*. The *Create New Dynamic Local Certificate* pane opens.

**4.** Select or specify the values for the following and click *OK*:

| **Name** | Specify the name for the Dynamic Local Certificate. |
|---|---|
| **Description** | Specify a description. |
| **Per-Device Mapping** | Toggle Per-Device Mapping to *ON*. Click *Create New*. Select the *Mapped* *Device* and *VPN Local Certificate*. Click *OK*. |

### Examples using dynamic local certificates

You can find example deployment scenarios using dynamic local certificates in the FortiManager Examples Guide including the following scenarios:

- Configuring FortiManager to deploy certificates for admin GUI access

- Configuring FortiManager to deploy certificates for deep inspection

- Configuring FortiManager and FortiAuthenticator for SCEP certificate deployment

### Dynamic VPN tunnels

Create a VPN tunnel to sync with devices using per-device mapping.

**To create a VPN tunnel:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Advanced > Dynamic VPN Tunnel*.

<!-- page 610 -->

**3.** Click *Create New*. The *Create New Dynamic VPN Tunnel* pane opens.

**4.** Select or specify the values for the following and click *OK*:

| **Name** | Specify the name for the Dynamic VPN Tunnel. |
|---|---|
| **Description** | Specify a description. |
| **Per-Device Mapping** | Toggle Per-Device Mapping to *ON*. Click *Create New*. Select the *Mapped* *Device* and *VPN Tunnel*. Click *OK*. |

### Configuring default mapping for dynamic local certificates -

### EXAMPLE

FortiManager includes a default mapping option for dynamic local certificates.

When configuring a dynamic local certificate, you can optionally enable *default-mapping* under *Advanced* *Options* and provide the name of the default certificate. When both settings are enabled and no per-device mapping is provided for the device, the default name will be used.

**To add a default mapping option to a dynamic local certificate:**

**1.** Go to *Policy & Objects > Advanced > Dynamic Local Certificates*. **2.** Create or edit a dynamic local certificate. **3.** Expand the *Advanced Options* menu. The *default-mapping* toggle and *defmap-cert* fields have been added.

<!-- page 611 -->

**4.** Set the *default-mapping* and *defmap-cert* fields as required.

The *defmap-cert* field supports metadata variables.

- If no per-device mapping is set, the *default-mapping* is not enabled, and the *defmap-cert* is not set, FortiManager will use the name of dynamic local certificate object when the object is installed.

<!-- page 612 -->

- If no per-device mapping is set and the *default-mapping* is not enabled, but the *defmap-cert* is set, FortiManager will still use the name of dynamic local certificate object when the object is installed. Default mapping must be enabled for the default certificate name to be used.

<!-- page 613 -->

- If no per-device mapping is set, but *default-mapping* is enabled and *defmap-cert* is set, FortiManager will use the value of the *defmap-cert* as the name when the object is installed.

<!-- page 614 -->

- If per-device mapping is set for the device, *default-mapping* is enabled, and the *defmap-cert* is set, FortiManager will use the value specified in the per-device mapping as the name and not the default certificate value.

<!-- page 615 -->

### Configuring per-device mapping for local users - EXAMPLE

Local user configuration on FortiManager supports per-device mapping which allows a local users with a unique name to be used across multiple different managed FortiGate devices which may have different passwords or two-factor authentication settings for the user.

**To create a local user with per-device mapping:**

**1.** Go to *Policy & Objects > User & Authentication > User Definition*. **2.** Create or edit a new user. **3.** Select *LOCAL* as the *User Type*. **4.** Configure the remaining user settings as needed. **5.** Expand the *Per-Device Mapping* section, and click *Create New*. The *Create New Per-Device Mapping* window opens. **6.** Configure the per-device mapping settings:

| **Mapped Device** | Select a managed device for this mapping profile. |
|---|---|
| **User Account Status** | Set the user account status on the selected device. |
| **Password** | Set the user's password on the selected device. |
| **Two-factor Authentication** | Expand to configure two-factor authentication settings for the user on the selected device. |
| **Advanced Options** | Expand to view advanced options. |

**7.** Click *OK* to save the per-device mapping profile. **8.** Click *OK* to save the local user.

<!-- page 616 -->

### Importing common local user objects

When importing local user objects that share the same name from multiple FortiGate devices, FortiManager will detect the existing object and identify it during the import process under the *Dynamic Mapping* category.

Once the object has been successfully imported into the FortiManager, the device's specific settings for the local administrator object are automatically added as a new dynamic mapping assigned to that device.

## CLI configurations

FortiManager includes the ability to configure objects that are available only via the FortiOS command line interface, as well as settings that are not available in the FortiManager GUI using the *CLI Configurations* menu.

<!-- page 617 -->

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

When this feature is enabled, you can find the *CLI Configurations* menu by going to *Policy & Objects > Advanced* and clicking on the *CLI Configurations* tab.

In the CLI Configurations pane, you can use the search bar to quickly search for objects, and then configure or edit object details using the FortiManager GUI.

**For example:**

**1.** Enable *CLI Configurations* in *Feature Visibility*. **2.** Go to *Policy & Objects > Advanced > CLI Configurations*. **3.** Enter *proxy* in the search bar to discover results matching that keyword. **4.** Expand the *web-proxy* result in the tree menu, and select the *profile* menu item. **5.** Create or edit a web-proxy profile.

## ADOM-level metadata variables

Metadata variables are dynamic properties that can be used in various templates, scripts, and objects in FortiManager. In a metadata variable, you can specify a property value for individual devices, device groups, or all devices in an ADOMs. This allows you to create common resources on FortiManager, like templates, that can be applied to a wide range of devices with unique configuration requirements. Metadata variables are per-ADOM, which means each ADOM has its own list of unique accessible metadata variables.

Metadata variables can be used as variables for certain fields in the following places:

| • Scripts (excluding Tcl scripts) • Templates • Firewall address objects • IP pools • VIPs • FortiAP SSIDs | • FortiSwitch VLAN configurations • FortiClient EMS and FortiClient EMS Cloud connectors • Normalized interfaces • Firewall address groups • Virtual wire pairs |
|---|---|

Fields that support metadata variables are identified with a metadata variable icon .

Typing `$` into an object's field where metadata variables are supported will display the metadata variables available for selection in the ADOM.

### Global ADOM metadata variables

Metadata variables can also be created in the Global Database ADOM. When creating ADOM-level metadata variables in the Global Database, you can configure per-ADOM mapping to assign specific values to all devices within an ADOM.

<!-- page 618 -->

You can also enable the *Leave Meta Variable As-Is* option during assignment to allow metadata variables to be passed from the Global ADOM into the local ADOM without resolving them. For more information, see Assign a global policy package on page 431.

### Configuring metadata variables

You can configure ADOM-level metadata variables in *Policy & Objects > Advanced > Metadata Variables*. Metadata variables created this way are only available in the ADOMs in which they were created.

Using the *More* option in the toolbar, you can clone, group, import, and export metadata variables, as well as see where they are being used.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create an ADOM-level metadata variable:**

**1.** Go to *Policy & Objects > Advanced > Metadata Variables*. **2.** Click *Create New*. The *Create New Metadata Variables* window opens.

**3.** Enter the following information:

<!-- page 619 -->

| **Name** | Enter a name for the metadata variable. |
|---|---|
| **Description** | Optionally, enter a description. |
| **Type** | Select one of the following options: • *Text*: Create a text variable. This type of variable is not encrypted and can be used in any fields where metadata variables are supported. • *Password*: Create an encrypted password variable. When entering a value, you can select the *Show Password* icon to display the text. Once the metadata variable is saved, the value is encrypted. When editing an existing password variable, the value text is obscured and cannot be revealed. Password variables can be used in provisioning templates to set a password variable while ensuring the password is secured. • *JSON*: Create a metadata variable using JSON. This type of variable allows you to store data within a structured JSON payload so that multiple values can be specified in a single metadata variable. The JSON type includes text, tree, or table views, a syntax-aware editor, and syntax validation. When referencing this metadata variable in a CLI template, you can use Jinja dot notation. |
| **Default Value** | Set the default value for the variable. The default value is used whenever a per-device mapping is unavailable. |
| **Per-ADOM Mapping** | This setting is only available in the Global Database ADOM. Toggle ON to enable per-ADOM mapping. When enabled, click *Create* *New* to map an *ADOM* to a *Value*. This value will be applied to all devices in the selected ADOM. |
| **Per-Device Mapping** | This setting is not available in the Global Database ADOM. Toggle ON to enable per-device mapping. When enabled, you can configure specific value for each device or device group by clicking *Create New* beneath *Per-Device Mapping* and specifying the *Mapped* *Device/Group* and *Value*. |
| **Revision** | Enter a change note. |

**4.** Click *OK* to save the metadata variable. You can now use the variable in eligible scripts, templates, and objects.

Metadata variable values support multiple lines and up to 32768 characters.

### Importing/exporting metadata variables

**To export metadata variables:**

**1.** Go to *Policy & Objects > Advanced > Metadata Variables*. **2.** Select *More* in the toolbar, and click *Export as JSON* or *Export as CSV*. The metadata variables will be exported based on the format selected.

<!-- page 620 -->

**To import metadata variables :**

**1.** Go to *Policy & Objects > Advanced > Metadata Variables*. **2.** Select *More* from the toolbar and click *Import from JSON* or *Import from CSV*. **3.** Browse to your exported file, or drag-and-drop it into the file selector, and click *Import*. **4.** Select the metadata variables and per-device mapping values to be included in the import, and click *Next* to complete the import process.

### Configuring variable mapping from Device Manager

**To edit variable mapping for an individual device from the Device Manager:**

**1.** Go to *Device Manager > Devices & Groups*. **2.** Highlight a device in the devices table. **3.** Right-click and select *Edit Variable Mapping*. The *Mapping Value* field displays the variable mapped for the selected device. The *Default Value* column shows the default value of that metadata variable. **4.** Click the edit icon in the *Mapping Value* field to change the value. **5.** Click *OK* to save the changes.

**To edit variable mapping for a device group from the Device Manager:**

**1.** Go to *Device Manager > Devices & Groups*. **2.** Create or edit a new device group. See Adding custom device groups on page 166. **3.** In the Metadata Variables field, click *Edit Variable Mapping* to specify the mapping value for each metadata variable in the ADOM. The mapping value will be applied to all devices in this device group. Devices that have been configured with a per-device value will use that value instead.

### Examples

- Using metadata variables in dynamic objects - Example on page 620

- Using a JSON metadata variable - Example on page 621

### Using metadata variables in dynamic objects - EXAMPLE

Metadata variables can be used within dynamic objects on FortiManager.

**To use a metadata variable in dynamic objects:**

**1.** Go to *Policy & Objects*. **2.** Create or edit a Firewall Address, IP Pool, or Virtual IP object. **3.** Add the metadata into a text field using the following format: `$<metadata_variable_name>` .

<!-- page 621 -->

When `$` is typed into a supported text field, available metadata variables are displayed for selection. You can click the add button to create a new metadata variable.

For example, when creating a firewall address, you can use a metadata variable in the *IP/Netmask* field.

### Using a JSON metadata variable - EXAMPLE

You can use a single metadata variable of type JSON to store multiple configuration settings.

For example, when configuring site settings with a CLI template, you can include all site-specific settings, such as IP addresses, subnets, BGP ASNs, DNS settings, and services, within a single metadata variable. This approach reduces the number of metadata variables required in your environment, simplifying configuration management and reducing maintenance effort.

JSON type metadata variables are only supported in Jinja scripts and Jinja CLI templates.

<!-- page 622 -->

**To use a JSON metadata variable:**

**1.** Create a JSON metadata variable. **a.** Go to *Policy & Objects > Advanced > Metadata Variables*. **b.** Click *Create New*. **c.** Set the *Type* to *JSON*, and enter your JSON value. For example, a metadata variable named *site* is created with the following JSON value:

```
{
   "id":"branch-01",
   "network":{
      "wan":"1.1.1.1",
      "lan":"192.168.1.1",
      "asn":65001
   },
   "services":[
      "dns",
      "dhcp",
      "http"
   ]
}
```

**2.** Create a Jinja CLI template. **a.** Go to *Device Manager > Provisioning Templates > CLI*. **b.** Click *Create New > CLI Template*. **c.** Select *Jinja* as the *Type*. **d.** Configure the script details and reference the JSON metadata variable using Jinja dot notation. For example, this CLI template named *site_basic_setting* is created which references the *site* metadata variable using Jinja dot notation:

<!-- page 623 -->

```
config system global
    set hostname {{site.id}}
end
config system interface
    edit port10
        set ip {{site.network.lan}}/24
    next
end
```

**3.** Assign the CLI template to a managed FortiGate. **4.** Preview the generated configuration on the target device and verify that the JSON values are correctly resolved. **5.** Install the CLI template and verify the installation log. For example:

```
Starting log (Run on device)
Start installing
lan171_0031
             config system global
vlan171_0031 (global)
                       set hostname "branch-01"
vlan171_0031 (global)
                       end
vlan171_0031
              config system interface
vlan171_0031 (interface)
                          edit "port10"
vlan171_0031 (port10)
                       set ip 192.168.1.1 255.255.255.0
vlan171_0031 (port10)
                       next
vlan171_0031 (interface)
                          end
---> generating verification report
<--- done generating verification report
install finished
```

## FortiToken configuration

Below is an example of how FortiToken configuration can be managed on FortiManager.

<!-- page 624 -->

**To configure FortiToken objects for FortiToken management:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > User & Authentication > FortiTokens* **3.** Click *Create New*. **4.** Enter the FortiToken serial numbers and click *OK*.

Alternatively, you may import FortiTokens from a FortiGate using the following methods:

- Import FortiTokens like any other objects. See Importing policies and objects from managed devices on page 195. Use *Import all objects* to import FortiTokens that are not yet assigned to a user. Import FortiTokens from a FortiGate using a text file as follows:

- 

**a.** Create a text file containing the FortiToken serial numbers, one per line. **Note**: these FortiTokens must already be registered on an attached FortiGate. **b.** In FortiManager, go to *Policy & Objects > User & Authentication > FortiTokens > Import* and upload the text file.

- Upload a FortiToken seed file (*.ftk*) through *Policy & Objects > User & Authentication >* *FortiTokens > Import*. Hardware FortiTokens may be added directly to FortiManager and then distributed to FortiGates. For more information about adding hardware tokens, see Setting up FortiToken Hardware in the FortiToken Comprehensive Guide.

**5.** Go to *User & Authentication > User Definition* to create a new user. **6.** When creating the new user, select *FortiToken*, and then select the FortiToken from the dropdown menu. **7.** Go to *User & Authentication > User Groups*, create a new user group, and add the previously created user to this group. **8.** Install a policy package to the FortiGate, as described in Install a policy package on page 432. **9.** On the FortiGate, select *User > FortiToken*. Select one of the newly created FortiTokens, then select *OK* to activate the FortiToken.

When your setup requires that FortiToken is added to multiple managed FortiGate devices, FortiAuthenticator can be used in your configuration to manage two-factor authentication across devices. See FortiAuthenticator in the Fortinet Document Library.

FortiToken Mobile tokens must be registered on FortiGate or FortiAuthenticator before importing into FortiManager. See Registering and provisioning FortiToken Mobile tokens in the FortiToken Comprehensive Guide.

## FSSO user groups

FSSO user groups can be retrieved directly from FSSO, from an LDAP server, via a remote FortiGate device, or by polling the active directory server. Groups can also be entered manually.

<!-- page 625 -->

When user groups are retrieved from an LDAP server, the information is cached on FortiManager for 24 hours by default. After the time expires, the information is deleted from the cache. You can change the default setting by using the `config system global` command with the `ldap-cache-timeout` variable. For more information, see the *FortiManager CLI Reference*.

**To get groups from FSSO:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity* **3.** Click *Create New > Fortinet Single Sign-On Agent* from the dropdown list. **4.** Enter a unique name for the agent in the *Name* field. **5.** Enter the IP address or name, password, and port number of the FSSO servers in the FSSO Agent field. Add and remove servers as needed by clicking the *Add* and *Remove* icons at the end of the rows. **6.** Select *Collector Agent* in the *User Group Source* field. **7.** Click *Apply & Refresh*. The *Retrieve FSSO User Groups* dialog box will open.

**8.** Click *Next*. The groups are retrieved from the FSSO. **9.** Click *OK*. The groups can now be used in user groups, which can then be used in policies.

**To get groups from an LDAP server:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **3.** Click *Create New > Fortinet Single Sign-On Agent* from the dropdown list.

<!-- page 626 -->

**4.** Enter a unique name for the agent in the *Name* field. **5.** Select *Local* in the *User Group Source*. **6.** Select an LDAP server from the drop-down list. LDAP Servers can be added and configured from *User &* *Device > LDAP Servers*. **7.** Optionally, toggle *Proactively Retrieve from LDAP Server* to *ON*. When this setting is enabled, the managed FortiGate will be configured to proactively retrieve updates from the LDAP server based on the specified *Search Filter* and *Interval*. See the FortiGate/FortiOS Administration Guide for more information.

The *Proactively Retrieve from LDAP Server* setting does **not** proactively retrieve user groups on the FortiManager. To get the latest FSSO user groups from the FSSO Collector Agent on FortiManager, edit the connector and click *Apply & Refresh*.

**8.** Specify the value for the *Search Filter* and the *Interval* in minutes. **9.** For the Select LDAP Groups option, select *Remote Server*. Alternatively, select *Manually Specify* and specify the group names. **10.** Select *OK*.

<!-- page 627 -->

**To get groups via a remote FortiGate:**

The FortiGate device configuration must be synchronized or retrieving the FSSO user groups will fail. See Checking device configuration status on page 243.

**1.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **2.** Click *Create New > Fortinet Single Sign-On Agent* from the dropdown list. The *Create New Fortinet Single* *Sign-On Agent* window opens.

**3.** Enter a unique name for the agent in the *Name* field. **4.** Enter the IP address or name, password, and port number of the FSSO servers in the FSSO Agent field. Add and remove servers as needed by clicking the *Add* and *Remove* icons at the end of the rows. **5.** Select *Via FortiGate* in the *Select FSSO Groups* field. **6.** Click *Apply & Refresh*. The *Retrieve FSSO User Groups* wizard will open.

**7.** Click *Next* to proceed with the wizard. **8.** Select the device that the FSSO groups will be imported from. This device must be authorized for central management by FortiManager, its configuration must be synchronized, and it must be able to communicate with the FSSO server. **9.** Click *Next*. The FSSO agent is installed on the FortiGate, the FortiGate retrieves the groups, and then the groups are imported to the FortiManager.

<!-- page 628 -->

**10.** After the groups have been imported, click *Finish*. The imported groups will be listed in the *User Groups* field.

**11.** Click *OK*. The groups can now be used in user groups, which can then be used in policies.

You must rerun the wizard to update the group list. It is not automatically updated.

**To get groups from AD:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **3.** Click *Create New > Poll Active Directory Server* from the dropdown list. **4.** Configure the server name, local user, password, and polling. **5.** Select an LDAP server from the drop-down list. LDAP Servers can be added and configured from *User &* *Device > LDAP Servers*. **6.** Select groups from the *Groups* tab, then select *Add Selected* to add the groups. You can also select *Manually Specify* in the *Select LDAP Groups* field, and then manually enter the group names. **7.** Select *OK*.

<!-- page 629 -->

## VIP mapping

Normally, Virtual IP (VIP) objects map to a single interface, or *ANY*, just as with FortiOS. In the special case where the interface that the VIP is bound to belongs to a zone, FortiManager handles importing and installing the object in a unique way.

When importing a policy package, the VIP is bound to the zone instead of the interface. If per-device mapping is enabled for the VIP, FortiManager automatically adds dynamic mapping for that device that maps the VIP to the specific interface. To use the VIP on another FortiGate, you can add an interface mapping entry for the other FortiGate. The zone acts as filter, limiting the interfaces that can be selected. That is, you can only select an external interface that is a member of the selected zone.

FortiManager binds the VIP to a zone because it needs to know which policies the VIP could be applied to. FortiGate devices use different logic because they already know the zone membership.

In FortiOS, VIPs can only by bound to an interface, and not a zone. Consequently, if there is no matching per-device mapping, FortiManager will convert the binding to *ANY* when installing configuration changes to FortiGate. Depending on the circumstance, this can be avoided by:

- Leaving per-device mapping enabled on the VIP at the ADOM, and letting FortiManager add the required per-device mappings.

- If you are configuring FortiManager to start using the VIP on other FortiGates, adding the per-device mappings manually.

## Shaping profiles

To manage traffic on your network, you can create a new shaping profile to define the rules for bandwidth allocation and priority. Once created, you can assign this profile to an interface, allowing you to control the flow of traffic entering or leaving that interface.

Shaping profiles can be assigned to each interface where you want to apply traffic shaping, and they can also be set as default or dynamically mapped to specific interfaces. Any changes made to the shaping profile are applied to the FortiGate devices dynamically.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new shaping profile:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Firewall Objects > Shaping Profile*. **3.** Click *Create New*. The *Create New Shaping Profile* pane opens.

<!-- page 630 -->

**4.** Select or specify the values for the following and click *OK*:

| **Name** | Specify the name for the shaping profile. |
|---|---|
| **Comments** | Optionally enter comments about the shaping profile. |
| **Additional Shaping Groups** | Click *Create New* and configure the following: **Traffic Shaping** **Class ID** Select an existing traffic shaping class ID or click the add icon to create a new traffic class. **Guaranteed** **Bandwidth (%)** Configure the guaranteed bandwidth amount as a percentage of the total available bandwidth. **Maximum** **Bandwidth (%)** Configure the maximum bandwidth amount as a percentage of the total available bandwidth. **Priority** Set the priority level. |

| **Traffic Shaping** **Class ID** | Select an existing traffic shaping class ID or click the add icon to create a new traffic class. |
|---|---|
| **Guaranteed** **Bandwidth (%)** | Configure the guaranteed bandwidth amount as a percentage of the total available bandwidth. |
| **Maximum** **Bandwidth (%)** | Configure the maximum bandwidth amount as a percentage of the total available bandwidth. |
| **Priority** | Set the priority level. |

**5.** Assign the shaping profile to an interface. See Assigning a shaping profile on page 630.

### Assigning a shaping profile

You can assign an interface-based shaping profile to an interface in the device's configuration menu on FortiManager.

**To assign a shaping profile to a FortiGate interface:**

**1.** Go to *Device Manager* > *Device & Groups*. **a.** In the tree menu, select the device group. **b.** Below the tree menu, select a device. **2.** In the dashboard toolbar, go to *Network > Interfaces*. **3.** Select an interface from the list. The *Edit Interface* page opens.

<!-- page 631 -->

**4.** In the *Traffic Shaping* section, you can enable the *Egress* (outbound) and *Ingress* (inbound) shaping profile options. **5.** Select a shaping profile from the dropdown, and then click *OK*.

Shaping profiles can also be assigned to normalized interfaces. See Creating normalized interfaces on page 595.

### Viewing the traffic shaping widget

You can view the *Traffic Shaping* widget when viewing a device's configuration in the *Device Manager* or from the SD-WAN Monitor.

See also QoS speed tests and traffic shaping for SD-WAN on page 674

To view traffic shaping information, you must enable traffic shaping history. Traffic shaping history can be enabled in the CLI using the following commands:

```
config system admin setting
   set traffic-shaping-history enable
end
```

**To view the Traffic Shaping monitor:**

**1.** Go to *Device Manager* > *Device & Groups*, and select a device. **2.** In the device database's toolbar, select or create a *Dashboard*. **3.** On the dashboard page, click *Add Widget* in the toolbar, and select the *Traffic Shaping (Interface-based)*. The *Traffic Shaping (Interface-based)* widget is added to the dashboard. From the dropdown, select an interface.

<!-- page 632 -->

- The *Bandwidth* chart shows the real-time bandwidth for each class.

- The *Dropped Bytes* chart shows the real-time statistics for bytes dropped after shaping is applied.

## Intrusion prevention (IPS)

This section includes the following topics for IPS.

- Intrusion prevention filtering options on page 632

- Intrusion prevention signatures on page 634

- Get detailed information about IPS packages and signatures using the API on page 637

Restricted IPS administrators can be configured in FortiManager. See the following topics for more information:

- Intrusion prevention restricted administrator on page 1270

- Intrusion prevention profiles on page 1271

- Intrusion prevention signatures on page 1274

- Intrusion prevention diagnostics on page 1275

- Intrusion prevention hold-time and CVE filtering on page 1276

- Intrusion prevention FortiGuard packages on page 1276

- Intrusion prevention licenses and services on page 1278

- Intrusion prevention templates on page 1279

- Intrusion prevention global headers and footers on page 1281

- IPS administration permissions on page 1282

### Intrusion prevention filtering options

Intrusion Prevention (IPS), detects and blocks network-based attacks. You can configure IPS sensors based on IPS signatures, IPS filters, outgoing connections to botnet sites, and rate-based signatures. FortiManager includes the following preloaded IPS sensors:

<!-- page 633 -->

- *all_default*

- *all_default_pass*

- *default*

- *g-default*

- *g-sniffer-profile*

- *g-wifi-default*

- *high_security*

- *protect_client*

- *protect_email_server*

- *protect_http_server*

- *sniffer-profile*

- *wifi-default*

You can customize these sensors, or you can create your own and apply it to a firewall policy.

This functionality requires a subscription to FortiGuard IPS Service.

### Add Filter

**To add an IPS filter:**

**1.** Go to *Policy & Objects > Security Profiles > Intrusion Prevention*. If you are logged in as a Restricted Admin, go to *Intrusion Prevention > Profiles.* **2.** Create a new profile or select the profile you want to update. **3.** In the *IPS Signatures and Filters* section, create a new filter or select a filter to update. The *Create New IPS Signatures and Filters* dialog box is displayed. **4.** Add the filter. **a.** Click *Add Filter*. **b.** Click the *Add Filter* option and select a filter type from the dropdown menu, and enter the corresponding filter data. Available filters include: *Applications*, *OS*, *Protocol*, *Severity*, *Target*, *Default* *Action*, *Default Status*, *Vulnerability Type*, and *CVE-ID*.

*Default Action*, *Default Status*, and *Vulnerability Type* are only available in 7.2 ADOMs and later.

**5.** Click *Use Filters*, and click *OK*.

### Hold-time

If the IPS on hold time is enabled, when FortiGuard pushes an IPS signature update, brand-new or updated signatures aren't immediately enforced. Instead, they're put "on hold" for the configured signature-hold-time (0 up to 21 days, in ##d##h format, per VDOM).

During the hold, the signature runs in *monitor mode*: traffic that matches is logged with msg=*"... (signature is on* *hold)"* but the configured action (block/reset) is not applied. This protects customer from false positives in freshly released signatures and provides visibility for a few days before applying the configured action.

<!-- page 634 -->

The option *override-signature-hold-by-id* gives administrator an option to override signature on-hold state, as follows:

- When enabled (the default), specific signatures identified by their rule ID can override (bypass) the hold and become fully active immediately, regardless of signature-hold-time set. This is how FortiGuard can push a critical signature, for example, an actively exploited zero-day, and have it enforced right away instead of sitting in monitor mode for 3 days.

- When disabled, the hold time applies uniformly to all new signatures, no exceptions.

**To delay an IPS signature activation:**

**1.** Go to *Device Manager > Device & Groups*. **2.** Select a managed device. **3.** In the toolbar, click *CLI Configuration*. To display the menu, see Device DB - CLI Configurations on page 263. **4.** In configurations menu, go to *System > IPS*. The *system ips* dialog box is displayed. **5.** Ensure *override-signature-hold-by-id* is enabled. **6.** In the *signature-hold-time* field, enter the number of days or hours hold and monitor the IPS signatures.

### CVE pattern

The CVE pattern option allows you to filter IPS signatures based on CVE IDs or with a CVE wildcard, ensuring that any signatures tagged with that CVE are automatically included.

**To add an IPS CVE filter:**

**1.** Go to *Policy & Objects > Security Profiles > Intrusion Prevention*. If you are logged in as a Restricted Admin, go to *Intrusion Prevention > Profiles.* **2.** Create a new profile or select the profile you want to update. **3.** In the *IPS Signatures and Filters* section, create a new filter or select a filter to update. The *Create New IPS Signatures and Filters* dialog box is displayed. **4.** Add the CVE filter. **a.** Click the *Filter* icon. **b.** Click *Add Filter > CVE ID*. **c.** Enter the CVE ID, then click *Use Filters*, and click *OK*. **5.** Click *OK*.

### Intrusion prevention signatures

Use the *IPS Signatures* monitor page to see where a signature is used, create a new IPS profile, or add the signature to an existing profile.

<!-- page 635 -->

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

To view the IPS Signatures page as a Restricted Administrator, see Intrusion prevention signatures on page 1274.

The *ID* field displayed for IPS signatures in the FortiManager GUI corresponds with the following: The `attackid` log field on FortiGate, the *ID* field in the FortiOS GUI, the *Rule* field when diagnosing the IPS signature on FortiOS, and the IPS entry ID in the FortiGuard IPS encyclopedia.

### Managing IPS signatures

Right-click a signature in the page to view where the signature is used, or add it to a new or existing IPS profile.

**To view where a signature is used:**

**1.** Right-click a signature, and select *Where Used*. The *Where <signature_name> is used* window displays. **2.** (Optional) Select a signature in the list, and click *Edit* to modify the signature. **3.** (Optional) Select a signature in the list, and click *View* to display the signature details.

**To create a new IPS profile:**

**1.** Right-click a signature, and select *Add to IPS Profile*. The *Add to IPS Profile* dialog is displayed. **2.** Click *Create New IPS Profile*. **3.** In the *Profile Name* field, type a name for the profile. **4.** From the *Action* dropdown, select the profile action. **5.** (Optional) In the *Comments* field, describe the IPS profile. **6.** (Optional) Click *Signatures* to add more signatures to the profile. **7.** Click *OK*.

**To add signatures to an existing profile:**

**1.** Right-click a signature, and select *Add to IPS Profile*. The *Add to IPS Profile* dialog is displayed. **2.** Click *Profile(s)* to select the profiles, and then click *OK*. **3.** In the *Profile Name* field, type a name for the profile. **4.** From the *Action* dropdown, select the profile action. **5.** (Optional) Click *Signatures* to add more signatures to the profile. **6.** Click *OK*.

<!-- page 636 -->

**To check device on-hold status:**

**1.** Go to *Policy & Objects > Security Profiles > IPS Signatures*. **2.** In the toolbar, click *More > Check On-Hold Status*. **3.** Select a device from the *Device* list dropdown, and click *OK*. The *All On-Hold Signatures* monitor is displayed showing the current list of on-hold IPS signatures for the selected device.

**To make a signature global:**

Right-click a signature, and select *Promote to Global*.

### Viewing IPS Signature details

To view IPS Signature *Information* page, click the IPS signature name. The following information is displayed:

| **Section** | **Description** |
|---|---|
| **Name** | The IPS signature name. |
| **Risk** | Displays the risk level. |
| **Summary** | Describes the threats and vulnerabilities detected by the IPS signature. |
| **Affected Products** | Displays the products that are vulnerable to the attack. |
| **Action** | Provides recommendations to prevent an attack. |
| **Analysis** | Provides specific details about how the vulnerability can be exploited. |
| **References** | A list of links you can visit for more information. |
| **Miscellaneous** | The signature ID. |

To view information about the signature ID in FortiGuard, click the ID link in the *ID* column.

<!-- page 637 -->

### Get detailed information about IPS packages and signatures using the API

Administrators can use the FortiManager API to get detailed information about IPS packages and signatures using the `um/query/productapi` endpoint.

The following information can be obtained by performing a GET request to the endpoint by adding target information to the data parameter in a query.

**1.** Fetch signature details using the signature ID:

```
"target": "/fgd/lookup/ency?source=ips&id=58947"
```

**2.** Fetch all signature IDs and details for a given package release version:

```
"target": "/srvupd/detail/ips/34.089?detail=1&offset=0&limit=10"
```

**3.** Fetch delta signature IDs (only) between two versions:

```
"target": "/srvupd/detail/ips/34.085/34.089?detail=1&offset=0&limit=10"
```

**4.** Paginated query (for example: limit of 10, starting from offset 20):

```
"target": "/srvupd/detail/ips/34.089?detail=1&offset=20&limit=10"
```

<!-- page 638 -->
**5.** Query the total count of signatures for a given version:

```
"target": "/srvupd/count-detail/ips/34.099"
```

**6.** Query the total count of signatures between two versions:

```
"target": "/srvupd/count-detail/ips/34.080/34.089"
```

**7.** List the latest IPS packages (for example, the latest 10 IPS packages):

```
"target": "/srvupd/summary?types=ips&limit=10"
```

**8.** Change log info for a specific signature:

```
"target": "/srvupd/history/ips/58389"
```

### Example

For example, the following request is sent to get details for the Signature with ID 25536.

**Request:**

```
{
    "method": "get",
    "params": [
        {
            "data": {
                "target": "/fgd/lookup/ency?source=ips&id=25536"
            },
            "url": "um/query/productapi"
        }
    ],
}
```

**Response:**

```
{
    "cid": 60,
    "result": [
        {
            "data": "{\"OutbreakAlert\":[],\"ThreatSignal\":
[],\"CVE\":\"\",\"Type\":\"ips\",\"ID\":25536,\"Name\":\"1024CMS.Standard.PHP.File.Inclusion\",\"i
sActive\":true,\"Risk\":\"high\",\"RiskID\":4,\"Summary\":\"This indicates an attack attempt
against a remote command-execution vulnerability in 1024 CMS.<br/><br/>A vulnerability has been
reported in 1024 CMS that may allow an attacker to execute shell commands on a vulnerable system.
This is possible because the user input filters fail to properly sanitize the php_include
parameter value that is passed to \\\"standard.php\\\". An attacker may include shell commands by
supplying an injection string through the URL.\",\"Symptoms\":\"1024 CMS 1.4.4 and prior
versions\",\"Analysis\":\"System Compromise: Remote attackers can gain control of vulnerable
systems.\",\"Action\":\"Currently we are not aware of any patches supplied by the vendor for this
issue.\",\"DefaultAction\":\"drop\",\"BehaviorList\":[],\"cve_id\":\"\",\"max_epss\":\"\",\"kev\":
[],\"os_list\":[\"Windows\",\"Linux\",\"BSD\",\"Solaris\",\"MacOS\"],\"app_list\":[\"PHP_
app\"],\"SecurityRefs\":
[{\"reftype\":\"other\",\"refid\":\"\",\"url\":\"http://secunia.com/advisories/30951/\"}],\"Detect
ionAvailability\":[{\"product\":\"fgt\",\"sigdb\":\"av_active\",\"status\":false},
{\"product\":\"fgt\",\"sigdb\":\"av_extended_low\",\"status\":false},
{\"product\":\"fgt\",\"sigdb\":\"av_extended_high\",\"status\":false},
{\"product\":\"fgt\",\"sigdb\":\"mobile\",\"status\":false},{\"product\":\"fct\",\"sigdb\":\"av_
active\",\"status\":false},{\"product\":\"fct\",\"sigdb\":\"av_extended\",\"status\":false},
{\"product\":\"fct\",\"sigdb\":\"vuln\",\"status\":true},{\"product\":\"fml\",\"sigdb\":\"av_
active\",\"status\":false},{\"product\":\"fgt\",\"sigdb\":\"ips\",\"status\":false},
{\"product\":\"fgt\",\"sigdb\":\"ips_
extended\",\"status\":true}],\"GroupID\":440,\"Released\":\"2011-05-03
12:00:00\",\"Created\":\"2011-05-03 12:00:00\",\"Updated\":\"2021-11-03
12:00:00\",\"VulnType\":\"Code Injection\",\"Telemetry\":false}",
            "status": {
                "code": 0,
                "message": "OK"
            },
            "url": "um/query/productapi"
        }
    ]
}
```

<!-- page 639 -->
## Default address space objects

FortiManager includes default addresses for RFC1918 addresses spaces which are commonly used when setting up firewall objects and policies in FortiManager. RFC1918 default addresses are included in an address group for ease of use in your policies.

To view default RFC1918 addresses and address groups, go to *Policy & Objects > Firewall Objects > Addresses*.

The following default RFC1918 address objects are available under *Address*:

- *RFC1918-10* with IP/Netmask: 10.0.0.0/255.0.0.0

- *RFC1918-172* with IP/Netmask: 172.16.0.0/255.240.0.0

- *RFC1918-192* with IP/Netmask: 192.168.0.0/255.255.0.0

The following default RFC1918 address group containing the three address objects is available under *Address* *Group*:

<!-- page 640 -->

- *RFC1918-GRP*

## Zero Trust Network Access (ZTNA) objects

Zero Trust Network Access (ZTNA) objects can be configured on the FortiManager in the *Policy* *& Objects > ZTNA* page.

The ZTNA objects available on FortiManager depend on the current ADOM version, which corresponds to a specific FortiOS syntax version.

Some features must be enabled before they are available. See Feature visibility on page 426.

**ZTNA object configuration** For information about ZTNA object usage and configurations, see the FortiGate Administration Guide - Basic ZTNA configuration.

ZTNA objects on FortiManager include the following:

- ZTNA web server on page 640

- ZTNA Traffic forwarding servers

- Security posture tags on page 641

- Security posture tag groups on page 642

- ZTNA web portals on page 641

- ZTNA destinations on page 644

- ZTNA ports on page 643

- Geographic IP objects on page 644

### ZTNA web server

To configure a ZTNA server, map a ZTNA port to the real servers that clients will connect to. If a ZTNA port is not defined, you can also create a new one directly on the ZTNA server definition page.

**To create a ZTNA web server:**

**1.** Go to Policy & Objects > ZTNA > Web Server. **2.** Click *Create New*. The *Create New ZTNA Server* slide-in window is displayed. **3.** Configure the following:

<!-- page 641 -->

| **Name** | Name of the web server object. |
|---|---|
| **IP Version** | Select IPv4 or IPv6. |
| **Host** | Name of the virtual host that your end users are accessing. |
| **ZTNA Port** | • **Use existing**: Select a previously configured ZTNA port. • **Create new**: Input settings for a new ZTNA port. |
| **Internal Server IP** | • **DNS default**: Automatically resolves the virtual host and configure the real server to be the IP of the resolved host. • **Specify**: Configure the real server manually. Select Service (HTTP/HTTPS) and IP. By default, the port will be 443. |
| **Advanced Options** | Configure advanced options. |

**4.** Click *OK*.

### ZTNA web portals

**To create a ZTNA web portal:**

**1.** Go to Policy & Objects > ZTNA > Web Portal. **2.** Click *Create New*. The *Create New ZTNA Portal* slide-in window is displayed. **3.** Configure the following:

| **Name** | Name of the web server object. |
|---|---|
| **IP Version** | Select IPv4 or IPv6. |
| **Host** | Name of the virtual host that your end users are accessing. |
| **ZTNA Port** | • **Use existing**: Select a previously configured ZTNA port. • **Create new**: Input settings for a new ZTNA port. |
| **Authentication Scheme** | The authentication scheme defines the method used to authenticate users. When enabled, you can select the following: • Authentication scheme: Create or select an authentication scheme. • IP-based authentication: Enable or disable IP-based authentication. |
| **Advanced Options** | Configure advanced options. |

**4.** Click *OK*.

### Security posture tags

*Security Posture Tag* displays the security posture tags synchronized to FortiGate from FortiClient EMS or FortiClient EMS Cloud. You can dynamically synchronize security posture tags using a FortiClient EMS connector.

Security posture tags can be edited, cloned and deleted from this dashboard.

<!-- page 642 -->

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

Once a security posture tag has been configured, you can select the object in a proxy policy with the ZTNA proxy type. See Create a new proxy policy on page 490.

**To view security posture tags:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Firewall Objects > Security Posture Tag.* Security posture tags synchronized from the FortiGate are displayed.

**To clone security posture tags:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Firewall Objects > Security Posture Tag*. **3.** Right-click on an existing tag, and select *Clone*. **4.** Enter a name for the tag. **5.** Configure the details of for the tag. **6.** Click *OK* to save the *Security PostureTag*.

### Security posture tag groups

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

Once a security posture tag group has been configured, you can select the object in a proxy policy with the ZTNA proxy type. See Create a new proxy policy on page 490.

**To create a security posture tag group:**

**1.** Go to *Policy & Objects > Firewall Objects > Security Posture Tag*, and click *Create New*. The *Create New Security Posture Tag Group* window opens.

<!-- page 643 -->

**2.** Enter a name for the group. **3.** Select a *Security Posture Tag* type from one of the following:

- EMS

- Geographic IP **4.** Select *Members* to add to the security posture tag group.

- When configuring an *EMS* tag group, members are configured in *Policy & Objects > Firewall Objects* *> Security PostureTag* with an *IP* or *MAC* object type. See Security posture tags on page 641.

- When configuring a *Geographic IP* tag group, members are configured in *Policy & Objects > Firewall* *Objects > Addresses* as a *Firewall Address* with the *Type* set as *Geography*. See Geographic IP objects on page 644. **5.** Click *OK* to save the group.

### ZTNA ports

The ZTNA port is the FortiGate ZTNA gateway that clients make HTTPS connections to.

The ZTNA port can be configured separately before being mapped to a server. This allows the ZTNA port to be decoupled from the ZTNA real-server(s) and be referenced by more than one set of servers.

**To create a ZTNA port:**

**1.** Go to *Policy & Objects > ZTNA > Port*. **2.** Click *Create New* and select *IPv4 Port* or *IPv6 Port*. The *Create New ZTNA Server* slide-in window is displayed. **3.** Enter a name for the ZTNA port.

<!-- page 644 -->

**4.** Select an Interface. **5.** Enter an IP address. **6.** Enter the port to connect to. **7.** Select a default certificate. **8.** Click *OK*.

### ZTNA destinations

**To create ZTNA destinations:**

**1.** Go to *Policy & Objects > ZTNA > Destination*. **2.** Click *Create New*. The *Create New ZTNA Destination* slide-in window is displayed. **3.** Configure the *Name*. **4.** Select the *Type* as either *On-premises* or *SaaS*. **5.** Select an *Address* object. **6.** Enter a *Port* or port range (1-65535) separated by "-" **7.** Choose the *Protocol*. **8.** Click *OK*.

### Geographic IP objects

**To create a geographic IP address object:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*, click *Create New*, and select *Address*. The Create New Address window opens.

**2.** Enter a name for the address object. **3.** Select *Geography* as the *Type*, and choose a location from the *Geography* dropdown.

<!-- page 645 -->

**4.** Select *OK* to save the address object.

## FortiProxy content analysis objects

Content analysis objects are only available in FortiProxy ADOMs. See FortiProxy ADOMs on page 1191.

Content analysis objects can be enabled in FortiProxy ADOMs using the *Feature Visibility* menu in the *Tools* dropdown. Content analysis objects include the following types:

- ICAP profile on page 645

- ICAP remote server on page 646

- ICAP load balancing on page 646

For more information, see the FortiProxy Administration Guide on the Fortinet Document Library.

### ICAP profile

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

Content analysis objects are only available in FortiProxy ADOMs. See FortiProxy ADOMs on page 1191.

**To create an ICAP profile:**

**1.** Go to *Policy & Objects > Content Analysis > ICAP Profile*, and click *Create New*. The *Create New ICAP Profile* window appears. **2.** Enter the following information:

| **Name** | Enter a name for the ICAP profile. |
|---|---|
| **Enable Request Processing** | Enable or disable request processing. If you enable request processing, select a server from the dropdown menu, specify the path on the server to the processing component, and then select the behavior on failure, either *Error* or *Bypass*. |
| **Enable Response** **Processing** | Enable or disable response processing. If you enable response processing, select a server from the dropdown menu, specify the path on the server to the processing component, and then select the behavior on failure, either *Error* or *Bypass*. |
| **Enable Streaming Media** | Enable to allow streaming media to ignore offloading to the ICAP server. |

<!-- page 646 -->

> **Bypass**

### ICAP remote server

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

Content analysis objects are only available in FortiProxy ADOMs. See FortiProxy ADOMs on page 1191.

**To create an ICAP remote server:**

**1.** Go to *Policy & Objects > Content Analysis > ICAP Remote Server*, and click *Create New*. The *Create New ICAP Remote Server* window appears. **2.** Enter the following information:

| **Name** | Enter a name for the ICAP remote server. |
|---|---|
| **Address Type** | Select the address type. |
| **IP Address** | Enter the IP address of the ICAP remote server. |
| **Plain ICAP Connection and** **Secure ICAP Connection** | Select whether the ICAP connection is plain or secure. Only one setting can be enabled at a time. |
| **Max Connections** | Configure the maximum number of connections. |

### ICAP load balancing

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

Content analysis objects are only available in FortiProxy ADOMs. See FortiProxy ADOMs on page 1191.

**To create an ICAP load balancing object:**

**1.** Go to *Policy & Objects > Content Analysis > ICAP Load Balancing*, and click *Create New*. The *Create New ICAP Load Balancing* window appears.

<!-- page 647 -->

**2.** Enter the following information:

| **Name** | Enter a name for the ICAP load balancer. |
|---|---|
| **Method** | Select the load balancing method from *Weighted*, *Least Session*, or *Active Passive*. |
| **Remote Server** | Click to add a remote server. You can select a remote server from the dropdown menu and then apply weighting to the selected servers. |

## FortiProxy explicit web proxy objects

FortiManager supports explicit web proxy object management under the FortiProxy ADOM.

**To configure explicit web proxy in the GUI:**

**1.** Add the FortiProxy device to FortiManager. **a.** Enter the FortiProxy ADOM. **b.** In the FortiManager *Device Manager*, add the FortiProxy device. **c.** Ensure the device is successfully authorized and the *Policy Package* is in sync with the FortiManager database. **2.** Enable the explicit proxy feature: **a.** Go to *Policy & Objects*. **b.** In the toolbar, click the *Tools* dropdown and select *Feature Visibility*. **c.** Find *Explicit Web-Proxy* and put a checkmark on it to enable it within the *Objects* menu.

**3.** Create the explicit web-proxy object: **a.** Go to *Policy & Objects > Firewall Objects > Explicit Web Proxy*. **b.** Configure the object to enable HTTP, HTTPS, FTP, and SOCKS.

<!-- page 648 -->

**4.** Use the object in a policy. **a.** Navigate to *Policy & Objects > Policy Packages > [Your Package Name]*. **b.** Create a new *Explicit Proxy Policy* and select your previously created proxy object as the listener.

**5.** Initiate the *Install Wizard* and select your policy package. Below is a sample install preview:

```
=== Preview result ===
config firewall address
       edit "all"
               set uuid 6bc4ff40-499e-51f1-4e1e-0980a7c25a94
       next
end
config web-proxy explicit-proxy
       edit "demo_explicit_proxy"
               set status enable
               set interface "any"
               set secure-web-proxy enable
               set ftp-over-http enable
               set socks enable
               set http-incoming-port 8080
               set https-incoming-port 8443
               set ftp-incoming-port 2121
               set socks-incoming-port 1080
               set secure-web-proxy-cert "Fortinet_SSL"
       next
end
config firewall policy
       edit 1
               set type explicit-web
               set name "demo_explicit_policy"
               set uuid e1be2878-49a0-51f1-55fa-0d02c928650b
               set explicit-web-proxy "demo_explicit_proxy"
               set dstintf "any"
               set srcaddr "all"
               set dstaddr "all"
               set action accept
               set schedule "always"
               set service "webproxy"
               set logtraffic all
               set utm-status enable
               set ssl-ssh-profile "certificate-inspection"
               set av-profile "default"
               set ia-profile "default"
               set webfilter-profile "default"
               set dlp-profile "default"
               set file-filter-profile "default"
               set ips-sensor "default"
               set application-list "default"
               set icap-profile "default"
       next
end
```

<!-- page 649 -->
**6.** Proceed with the config push to the FortiProxy hardware. **7.** Verify the success by checking the *Install Log* to ensure all commands were accepted.

```
To configure explicit web proxy in the CLI:config web-proxy explicit-proxy
       edit <object_name>
               set status enable
               set interface "any"
               set secure-web-proxy enable
               set ftp-over-http enable
               set socks enable
               set http-incoming-port 8080
               set https-incoming-port 8443
               set ftp-incoming-port 2121
               set socks-incoming-port 1080
               set secure-web-proxy-cert "Fortinet_SSL"
       next
end
config firewall policy
       edit <policy>
               set type explicit-web
               set name "demo_explicit_policy"
               set explicit-web-proxy "demo_explicit_proxy"
               set dstintf "any"
               set srcaddr "all"
               set dstaddr "all"
               set action accept
               set schedule "always"
               set service "webproxy"
               set logtraffic all
               set utm-status enable
               set ssl-ssh-profile "certificate-inspection"
               set av-profile "default"
               set ia-profile "default"
               set webfilter-profile "default"
               set dlp-profile "default"
               set file-filter-profile "default"
               set ips-sensor "default"
               set application-list "default"
               set icap-profile "default"
       next
end
```

<!-- page 650 -->
