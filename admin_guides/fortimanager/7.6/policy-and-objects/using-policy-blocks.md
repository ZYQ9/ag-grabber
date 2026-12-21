---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Policy & Objects"
title: "Using Policy Blocks"
pages: [491, 510]
---

# Using Policy Blocks

<!-- page 491 -->

Policy Blocks are created to store multiple policies. Policy Blocks can be appended to a Policy Package. When creating a Policy Package, the administrator does not need to add one policy at a time. By appending a Policy Block to a Policy Package, the administrator can ensure that all policies in the Policy Block are added to the policy package together.

Policy Blocks are supported for the following types:

- Firewall Policies

- Proxy Policies

<!-- page 492 -->

- Firewall Virtual Wire Pair Policies

Policy Blocks can be used within the Global Database ADOM and appended to global header and footer poilicies, and then assigned to an ADOM's policies. With Policy Blocks, you can use policies across multiple Global Policy Packages. See Global policy packages on page 383.

You must enable Policy Blocks before you can use them. On the *Policy & Objects* pane, from the *Tools* menu, select *Feature Visibility*, and then select the *Policy Block* checkbox to display the option.

This topic includes the following sections:

- Creating Policy Blocks on page 492

- Editing Policy Blocks on page 493

- Adding policies to a Policy Block on page 494

- Creating Proxy Policies in Policy Blocks on page 495

- Appending a Policy Block to a Policy Package on page 496

- Installing Policy Blocks to target devices on page 497

- Using Policy Blocks versus Global Policy Packages on page 500

- Controlling access to Policy Blocks on page 501

- Migrating global policies to policy blocks on page 504

## Creating Policy Blocks

**To create a new Policy Block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Right-click *Policy Blocks* and click *New*. The *Create New Policy Block* window opens. If *Policy Blocks* is not visible, you can enable it in *Feature Visibility*.

<!-- page 493 -->

**4.** Configure the following details, then click *OK* to create the Policy Block.

| **Name** | Enter a name for the new Policy Block. |
|---|---|
| **Central NAT** | Toggle *Central NAT* to *ON* to enable *Central SNAT* and *Central DNAT* policy types. This option is not available in the Global Database ADOM. |
| **NGFW Mode** | Select the NGFW mode, *Profile-based* (default) or *Policy-based*. This option is not available in the Global Database ADOM. |
| **Policy Offload Level** | Select the policy offload level. Available options include *Disable*, *Default*, *DoS Offload*, or *Full Offload*. |

## Editing Policy Blocks

You can edit Policy Blocks from within the Policy Blocks section or from within a Policy Package.

Policy Blocks must be enabled in Policy & Object's *Feature Visibility* before they can be created and edited in an ADOM.

**To edit a Policy Block:**

**1.** Go to *Policy & Objects > Policy Packages > Policy Blocks* or select the Policy Block from within a Policy Package to which it is appended. **2.** Double click on a Policy Block or select it from the table and click *Edit*. **3.** Edit the details of the Policy Block, and click *OK*. A reminder message is displayed that changes to the Policy Block will be reflected in all Policy Packages which are using the Policy Block.

**4.** (Optional) Click on *Where Policy Block is Used* to see all Policy Packages to which the Policy Block is assigned.

<!-- page 494 -->

## Adding policies to a Policy Block

Policies can be added to a Policy Block in two ways. Create a new policy within a Policy Block or append an existing policy from a Policy Package to a Policy Block.

**To create a new policy in a Policy Block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Go to *Policy Blocks > [Policy Block Name] > [Policy type]*. **4.** Click *Create New*. See Creating policies on page 401 for more information about how to create a new policy.

For information on creating a Proxy Policy in Policy Blocks, see Creating Proxy Policies in Policy Blocks on page 495

**To copy a policy into a Policy Block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Click *[Policy_Package_Name]*. For example, click *default*. **4.** Select one or more policies. **5.** Right-click and select *Copy*. **6.** Go to *Policy Blocks > [Policy Block Name] > [Policy type]*.

<!-- page 495 -->

**7.** Right-click and select *Paste*.

Once a policy is copied from an existing Policy Package (source) to a Policy Block (destination), it becomes an independent policy with no link to the original policy. Modifying or deleting the original policy will not affect the policy in the Policy Block.

**Add a selection of existing policies to a Policy Block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Click *[Policy Package Name]*. For example, click *default*. **4.** Select multiple policies within the policy package. **5.** Right-click, and select *Add to Policy Block*. You have two choices:

- *Add to Existing*: The selected policies will be added to the chosen existing policy block.

- *Create New*: The selected policies will be added to a new policy block.

## Creating Proxy Policies in Policy Blocks

FortiManager Policy Blocks support Proxy Policies.

**To create a Proxy Policy in a Policy Block:**

**1.** Go to *Policy & Objects*, and enable *Policy Block* and *Proxy Policy* under Feature Visibility. Both features must be enabled. See Feature visibility on page 385. **2.** Create the Proxy Policy in a Policy Block: **a.** Go to *Policy & Objects > Policy Packages*, and select a *Policy Block* in the tree menu. For information on creating a new Policy Block, see Creating Policy Blocks on page 492. **b.** Select *Proxy Policy* under the Policy Block. **c.** Configure the details of the Proxy Policy, and click *OK*. For more information, see Create a new proxy policy on page 443. **3.** Append the Policy Block to the Policy Package. See Appending a Policy Block to a Policy Package on page 496. **4.** Install the Policy Package to your device. See Installing Policy Blocks to target devices on page 497.

## Creating Virtual Wire Pair Policy in Policy Blocks

FortiManager Policy Blocks support Firewall Virtual Wire Pair (VWP) Policies.

**To create a Proxy Policy in a Policy Block:**

**1.** Go to *Policy & Objects*, and enable *Policy Block* and *Virtual Wire Pair Policy* under Feature Visibility. Both features must be enabled. See Feature visibility on page 385. **2.** Create the VWP Policy in a Policy Block:

<!-- page 496 -->

**a.** Go to *Policy & Objects > Policy Packages*, and select a *Policy Block* in the tree menu. For information on creating a new Policy Block, see Creating Policy Blocks on page 492. **b.** Select *Firewall Virtual Wire Pair Policy* under the Policy Block. **c.** Configure the details of the VWP Policy, and click *OK*. For more information, see Create a new firewall virtual wire pair policy on page 426. **3.** Append the Policy Block to the Policy Package. See Appending a Policy Block to a Policy Package on page 496. **4.** Install the Policy Package to your device. See Installing Policy Blocks to target devices on page 497.

## Appending a Policy Block to a Policy Package

Once a Policy Block is created, it can be appended to a Policy Package. After appending the Policy Block to a Policy Package, assigning installation targets and installing the Policy Package to the installation targets, all the policies in the Policy Block are installed to the target.

After a Policy Block is appended to a Policy Package, you can add or remove policies from the Policy Block. You need to append the Policy Block to the Policy Package only once. It is not required to append the Policy Block to the Policy Package again after adding or removing policies from the Policy Block.

**To append an existing policy to a Policy Block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Click *[Policy Package Name] > [Policy Type]*. For example, *default > Firewall Policy*. **4.** In the toolbar, select *Policy Block > Append Policy Block*.

**5.** Select the Policy Block from the drop-down and click *OK*.

Deleting a Policy Block after it is appended to a Policy Package will automatically remove the Policy Block (and the included policies) from the Policy Package.

<!-- page 497 -->

## Installing Policy Blocks to target devices

**To install Policy Blocks to targets using Install On:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** From the *Tools* menu, select *Feature Visibility*, and enable *Policy Block*. **3.** Install from the Policy Blocks menu: **a.** Select a Policy Block from the tree menu. **b.** Click the edit icon in the *Install On* column. **c.** Select the target device(s) for installation. You can select any installation targets.

**4.** Install from the Policy Package: **a.** Go to a Policy Package where the Policy Block is installed, and select the Policy Block. **b.** Click the edit icon in the *Install On* column.

<!-- page 498 -->

**c.** Select the target device(s) for installation. You can select any installation targets, including ones not assigned to the Policy Package's installation targets.

**5.** Click *Apply*, and install the Policy Block using Installation Targets. In the example below, Policy *a1*, *a4*, and *a5* are installed.

<!-- page 499 -->

Below is the example copy log:

```
config firewall policy
   edit 1071741825
      set name "pb1-a1"
      set uuid 0722adfadea-729d-51ee-0fad-*************
      set srcintf "any"
      set dstintf "any"
      set srcaddr "all"
      set dstaddr "all"
      set schedule "always"
      set service "ALL"
      set logtraffic all
   next
   edit 1071741834
      set name "pb1-a4"
      set uuid 99adsfadsf34e-7375-51ee-c3a4-*************
      set srcintf "any"
      set dstintf "any"
      set srcaddr "all"
      set dstaddr "all"
      set schedule "always"
      set service "ALL"
      set logtraffic all
   next
   edit 1071741835
      set name "pb1-a5"
      set uuid 9ffdca46-7375-51ee-ca51-*************
      set srcintf "any"
      set dstintf "any"
      set srcaddr "all"
      set dstaddr "all"
      set schedule "always"
      set service "ALL"
      set logtraffic all
   next
end
```

<!-- page 500 -->
## Using Policy Blocks versus Global Policy Packages

The use of Policy Blocks over Global Policy Packages simplifies the process of upgrading your ADOMs in order to use policy features or objects introduced in later versions.

To upgrade a Global Database ADOM with Global Header and Footer policies, all of the local ADOMs that the Global Policy Package is assigned to must first be upgraded to the *same version or one version higher* than the desired Global Database ADOM version.

For example, to upgrade the Global Database ADOM to version 7.0, all of the local ADOMs and their managed devices making use of the Global Policy Package must be on version 7.0 or 7.2 before upgrading the Global Database ADOM. For more information, see Global database version on page 1084.

In cases where some of the local ADOMs cannot be upgraded to a later version (for example, they include FortiGate devices that are unsupported on later versions), the Global Database ADOM would not be able to be upgraded.

Policy Blocks store multiple policies so they can be appended to a local Policy Package together to simplify the administration of a large number of policies. Because local Policy Blocks are configured per-ADOM, you only need to update the local ADOM where the Policy Blocks are stored. This means you don't need to worry about other ADOMs which may not be upgradable.

Policy Blocks are also supported in the Global Database ADOM, however, using Global Policy Blocks introduces the same upgrade limitations that exist when using Global Header and Footer Policies.

**Example of upgrading the Global Database ADOM with Global Policy Packages:**

**1.** Upgrade each local ADOM and its managed devices to the same or higher version as the desired Global Database ADOM version. **2.** Upgrade the Global Database ADOM version. **3.** Edit the Global Header and Footer policies **4.** Re-assign the policies to the relevant ADOMs and then install the changes to your managed devices.

<!-- page 501 -->

**Example of upgrading local ADOMs with Policy Blocks:**

**1.** Upgrade your local ADOM and its managed devices to the desired version. **2.** Edit the policies included in the Policy Block as desired. **3.** Install the changes to your managed devices.

To limit who is able to edit Policy Blocks, you can enable role-based access control settings for Policy and Objects in the desired ADOM. See Controlling access to Policy Blocks on page 501

### Migrating Global Policies to local Policy Blocks

Direct migration of Global Header and Footer policies to local policy blocks is not currently supported. To migrate Global Header and Footer policies from the Global Database ADOM into local policy blocks, you must manually recreate the policies in the local ADOM and then group them into a Policy Block. See Creating policies on page 401 and Creating Policy Blocks on page 492

## Controlling access to Policy Blocks

This topic includes the following sections:

- Role-based access control for Policy Blocks on page 501

- Individual administrator access control for Policy Blocks on page 501

### Role-based access control for Policy Blocks

FortiManager supports role-based access control (RBAC) for Policy Packages and objects. In order to configure read-only access to Policy Blocks using profiles, an administrator profile must be created with *Read-Only* permissions for *Policy Packages & Objects*. This permission level limits the administrator to read-only permissions for all FortiManager policy and object configuration, including Policy Blocks.

For more information on configuring an administrator profile, see Creating administrator profiles on page 1159 and Permissions on page 1155.

### Individual administrator access control for Policy Blocks

You can restrict an individual administrator's access to specific Policy Blocks, and the administrator will only be able to edit, move, and delete those Policy Blocks.

The administrator will be able to view unspecified Policy Blocks in *Policy & Objects* and in Policy Packages, but will not be able to access, edit, move, or delete them.

**To configure an administrator's access to Policy Blocks:**

**1.** Go to *System Settings > Administrators* and create or edit an administrator. **2.** Under *Policy Block*, you can specify the Policy Blocks that the administrator will have read/write access to.

<!-- page 502 -->

- *All Policy Blocks*: The administrator has access to all Policy Blocks.

- *Specify*The administrator will only have access to the specified Policy Blocks. The administrator can see that unspecified Policy Blocks exist and can see them in Policy Packages, but they cannot be edited, moved, or deleted.

Only Policy Blocks in ADOMs to which the Administrator has access are displayed in the *Specify* list.

**3.** Click *OK* to save the administrator.

**Example of specifying administrator access to Policy Blocks:**

**1.** In an ADOM , two Policy Blocks have been configured: *PB1* and *PB2*.

**2.** An new administrator is configured with permissions to allow management for two Policy Packages and Policy Block *PB1*.

<!-- page 503 -->

**3.** In *Policy & Objects > Policy Packages*, the administrator can see the Policy Packages and both Policy Blocks, but only has edit/move/delete permissions for *PB1*.

<!-- page 504 -->

**4.** The administrator can see that Policy Block *PB2* exists in the Policy Package, but cannot edit, add, or remove it.

## Migrating global policies to policy blocks

Existing global policies can be migrated to local policy blocks using the CLI to get the configuration and using FortiManager scripts to recreate the policies in a local ADOM.

In the example below, the global policy package contains 20 firewall header and footer policies. These policies are assigned to a local ADOM and installed to FortiGate devices.

**To migrate global policies to a Policy Block:**

**1.** Get the header and footer policy configuration from the Global Database ADOM. **a.** Open the FortiManager CLI terminal and enter the following command to get the header policy configurations:

<!-- page 505 -->

`execute fmpolicy print-adom-package Global 1 <package ID> 1474 all` **b.** Copy the output from the script. **c.** Repeat these steps for the footer policy using the following command: `execute fmpolicy print-adom-package Global 1 <package ID> 1476 all`

**2.** Save the policy configuration into FortiManager scripts in the local ADOM. **a.** In the local ADOM, go to *Device Manager > Scripts* and click *Create New > Script*. **b.** Paste the contents from the CLI output from the previous step into a separate header and footer script. **c.** In the pasted *Script Details*, change the *Policy ID* to `0` and change the script's first line from '`config` `global header policy`' to '`config firewall policy`' and save the changes, otherwise the local ADOM will not recognize when the script is run using global syntax and gives an error. **d.** For *Run script on* select *Policy Package or ADOM Database*.

<!-- page 506 -->

**3.** Unassign the global policy package. This removes the global configuration from the local ADOM so that you can re-create the policies as policy blocks using the configured script. **a.** In the Global Database ADOM, go to *Policy & Objects > Policy Packages*. **b.** Select the policy package and click *Action > Unassign*.

**4.** Import the objects used by the Global policy package into the local ADOM. **a.** In the local ADOM, go to *Device Manager > Device & Groups*. **b.** Select the managed FortiGate and choose *Import Configuration > Import all objects*.

**5.** Create the header and footer policy blocks. **a.** In the local ADOM, create two policy blocks named *Top-Policy Block* and *Bottom-Policy Block* respectively. The purpose is to append one policy block to the top of the local policy package as the header and the other at the bottom as the footer.

<!-- page 507 -->

**b.** Append *Top-Policy Block* to the top of the policy package and *Bottom-Policy Block* at the bottom.

**6.** Run the script to create the local policies. **a.** Go to *Device Manager > Scripts*. **b.** Run the header script on *Top-Policy Block*.

<!-- page 508 -->

**c.** Run the footer script on *Bottom-Policy Block*.

**7.** In the local ADOM, go to *Policy & Objects > Policy Packages > Firewall Policy*. The local policy package has the global policies added through the policy block after running the scripts.

**8.** Install the policy package to the managed FortiGate devices to remove the global policy and re-create the policy with thew new local policy blocks.

<!-- page 509 -->

On FortiGate, the policies re-created through the *Top-Policy Block* and *Bottom-Policy Block* are shown in sequence, and the migration from the global policy package to policy blocks is complete.

<!-- page 510 -->
