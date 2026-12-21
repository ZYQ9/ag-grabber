---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Policy & Objects"
title: "Policy & Objects"
pages: [379, 382]
---

# Policy & Objects

<!-- page 379 -->

*Policy & Objects* enables you to centrally manage policies and any objects used by those policies for devices that are managed by the FortiManager.

All changes related to policies and objects should be made on the FortiManager device, and not on the managed devices.

This chapter includes the following sections:

- About policies on page 382

- Policy workflow on page 384

- Feature visibility on page 385

- Managing policy packages on page 386

- Managing policies on page 400

- Using Policy Blocks on page 491

- Managing objects and dynamic objects on page 510

- ADOM revisions on page 568

**Administrator permissions** If the administrator account you logged on with does not have the appropriate permissions, you will not be able to edit or delete settings, or apply any changes. Instead you are limited to browsing. To modify these settings, see Administrator profiles on page 1153.

<!-- page 380 -->

**Object selection pane** You can determine the way that objects are displayed in *Policy & Objects* using the following object selection pane settings under the *Tools* menu.

- *Classic Dual Pane*: The *Policy Packages* and *Object Configurations* tabs are displayed on the same pane, with object configurations on the lower half of the screen.

- *Dock to Right*: You can open the objects window by clicking the expand icon on the right side of the screen. See Feature visibility on page 385.

**Workspace and Workflow mode**

- If workspace is enabled, the ADOM must be locked before changes can be made. See Locking an ADOM on page 1079.

- If workflow is enabled, the ADOM must be locked and a session must be started before changes can be made. See Workflow mode on page 1175.

The following sections are available in the tree menu under *Policy & Objects*:

| **Policy Packages** | Click to view and configure policy packages. |
|---|---|
| **Normalized Interface** | Click to view and configure normalized interfaces. |
| **Firewall Objects** | Click to view and configure firewall objects. |
| **Security Profiles** | Click to view and configure security profiles. |
| **User & Authentication** | Click to view and configure user and authentication objects. |
| **Security Fabric** | Click to view and configure Fortinet Security Fabric objects. |
| **Advanced** | Click to view and configure advanced objects including metadata variables and CLI configurations. |

The following options are available in the *Policy Packages* pane:

| **Policy Package** | Click to access the policy package menu. The menu options are the same as the right-click menu options. |
|---|---|
| **Install Wizard** | Click to access the Install Wizard. You can start the Install Wizard where you can install policy packages and device settings. You can also re-install a policy by clicking the dropdown arrow and choosing *Re-install Policy*. |
| **ADOM Revisions** | Click to create, edit, delete, restore, lock, and unlock ADOM Revisions. |
| **Tools** | Click to select one of the following tools from the menu: *Find Unused* *Objects*, *Find Duplicate Objects*, *Find Unused Policies*, *Refresh Hit Counts*, *Feature Visibility*, or *Object Selection Pane*. |
| **Create New** | Create a new policy. See Creating policies on page 401. |
| **Edit** | Edit a policy. See Editing policies on page 473. |
| **Delete** | Delete a policy. |
| **Section** | Create a new policy section. You can apply colors to policy sections to help differentiate your different policies in the table. See Managing policies on page 400. |
| **Policy Lookup** | Perform a policy lookup. See Policy Lookup on page 489 |
| **Collapse/Expand All** | Collapse or expand all the categories in the policy list. |
| **View Mode** | Toggle between the *By Sequence* and *Interface Pair View* display modes. See Managing policies on page 400. View Mode is disabled when policy packages include policies using multiple source/destination interfaces (including the "Any" interface) or when policy blocks are used. |
| **Search** | The tree menu can be searched and sorted using the search field and sorting button at the top of the menu. |
| **Column Settings** | Select which columns are displayed in the policy table. |

<!-- page 381 -->

The following options are available on the objects configuration panes:

| **Install Wizard** | Click to access the Install Wizard. You can start the Install Wizard where you can install policy packages and device settings. You can also re-install a policy by clicking the dropdown arrow and choosing *Re-install Policy*. |
|---|---|
| **ADOM Revisions** | Click to create, edit, delete, restore, lock, and unlock ADOM Revisions. |
| **Tools** | Click to select one of the following tools from the menu: *Find Unused* *Objects*, *Find Duplicate Objects*, *Find Unused Policies*, *Refresh Hit Counts*, *Feature Visibility*, or *Object Selection Pane*. |
| **Create New** | Create a new object. See Creating objects on page 511. |
| **Edit** | Edit an object. See Edit an object on page 514. |
| **Delete** | Delete an object. See Remove an object on page 515. |
| **More** | Select the dropdown to view additional options for objects. |
| **Column Settings** | Select which columns are displayed in the objects table. |

If workspace is enabled, you can select to lock and edit the policy package in the right-click menu. You do not need to lock the ADOM first. The policy package lock status is displayed in the toolbar.

The following options are available:

| **Lock \| Unlock** | Select to lock or unlock the ADOM. |
|---|---|
| **Sessions** | Click to display the sessions list where you can save, submit, or discard changes made during the session. |

<!-- page 382 -->

## Sections

- [About policies](about-policies.md) (p. 382)
- [Policy workflow](policy-workflow.md) (p. 384)
- [Feature visibility](feature-visibility.md) (p. 385)
- [Managing policy packages](managing-policy-packages.md) (p. 386)
- [Managing policies](managing-policies.md) (p. 400)
- [Using Policy Blocks](using-policy-blocks.md) (p. 491)
- [Managing objects and dynamic objects](managing-objects-and-dynamic-objects.md) (p. 510)
- [ADOM revisions](adom-revisions.md) (p. 568)
