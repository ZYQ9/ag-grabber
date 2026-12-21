---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Using policy blocks"
pages: [546, 574]
---

# Using policy blocks

<!-- page 546 -->

Policy blocks can be created to group multiple policies together. Policy blocks can be appended to a policy package. When creating a policy package, the administrator does not need to add one policy at a time. By appending a policy block to a policy package, the administrator can ensure that all policies in the policy block are added to the policy package together.

Policy blocks are supported for the following policy types:

- Firewall Policies

- Proxy Policies

- Firewall Virtual Wire Pair Policies

Policy blocks are enabled by default and appear at the top of the tree menu in *Policy & Objects > Policy* *Packages*. You can configure policy block visibility from within *Policy & Objects* by going to *Tools > Feature* *Visibility* and selecting/unselecting the *Policy Block* checkbox.

Policy blocks can also be used within the Global Database ADOM. Policy blocks created in the Global Database ADOM can be appended to global header and footer policies, and then assigned to an ADOM's policy packages. For more information on global policies, see Global policy packages on page 425.

## Creating policy blocks

**To create a new policy block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Right-click *Policy Blocks* and click *New* or select *Policy Blocks* and click *Create New* from the toolbar. The *Create New Policy Block* dialog opens.

**4.** Configure the following details, then click *OK* to create the policy block.

<!-- page 547 -->

| **Name** | Enter a name for the new Policy Block. |
|---|---|
| **Central NAT** | Toggle *Central NAT* to *ON* to enable *Central SNAT* and *Central DNAT* policy types. This option is not available in the Global Database ADOM. |
| **NGFW Mode** | Select the NGFW mode, *Profile-based* (default) or *Policy-based*. This option is not available in the Global Database ADOM. |
| **Policy Offload Level** | Select the policy offload level. Available options include *Disable*, *Default*, *DoS Offload*, or *Full Offload*. |

## Editing policy blocks

You can edit policy blocks from within the *Policy Blocks* section or from within a policy package.

**To edit a policy block:**

**1.** Go to *Policy & Objects > Policy Packages > Policy Blocks* or select the policy block from within a policy package to which it is appended. **2.** Double click on a policy block or select it from the table and click *Edit*. **3.** Edit the details of the policy block, and click *OK*. A reminder message is displayed that changes to the policy block will be reflected in all Policy Packages which are using the Policy Block.

<!-- page 548 -->

**4.** (Optional) Click on *Where Policy Block is Used* to see all policy packages where the policy block is assigned.

## Adding policies to a policy block

Policies can be added to a policy block in the following ways:

- Creating policies in a policy block on page 548

- Add existing policies from a policy package to a policy block on page 549

### Creating policies in a policy block

**To create a new policy in a policy block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Go to *Policy Blocks > [Policy Block Name] > [Policy type]*. **4.** Click *Create New*. See Creating policies on page 447 for more information about how to create a new policy.

For information on creating a Proxy Policy in policy blocks, see Creating proxy policies in policy blocks on page 560

<!-- page 549 -->

### Add existing policies from a policy package to a policy block

**To copy a policy into a policy block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Click *[Policy_Package_Name]*. For example, click *default*. **4.** Select one or more policies. **5.** Right-click and select *Copy*. **6.** Go to *Policy Blocks > [Policy Block Name] > [Policy type]*. **7.** Right-click and select *Paste*.

Once a policy is copied from an existing policy package (source) to a policy block (destination), it becomes an independent policy with no link to the original policy. Modifying or deleting the original policy will not affect the policy in the policy block.

**Add a selection of existing policies to a policy block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Click *[Policy Package Name]*. For example, click *default*. **4.** Select multiple policies within the policy package. **5.** Right-click, and select *Add to Policy Block*. You have two choices:

- *Add to Existing*: The selected policies will be added to the chosen existing policy block.

- *Create New*: The selected policies will be added to a new policy block.

## Importing policy block configuration from FortiGate

Policy block configurations can be imported from FortiGate devices that previously had a policy blocks installed. During the *Import Configuration* process, FortiManager detects if FortiGate was previously configured with a policy blocks and re-creates the policy block configuration.

With this feature, policy blocks are preserved during configuration import to ensure:

- Policy organization remains intact after import.

- Manual recreation of policy blocks is not required.

- Configuration consistency is maintained between FortiGate and FortiManager.

- The risk of outages caused by incomplete policy packages is reduced.

When importing policy blocks from FortiGate, FortiManager will handle the import in the following ways:

- **Exact match**: If the imported policy sequence exactly matches the sequence of policies from an existing Policy Block in the ADOM, FortiManager detects it as an exact match and imports the policies under the same existing Policy Block.

- **Exact match with modified content**: If the policy block policy content is modified on the FortiGate, but the policy sequence remains unchanged, FortiManager still detects it as an exact match and imports the policy

<!-- page 550 -->

block while overriding the existing content in FortiManager.

- **Sequence mismatch**: If the imported policy sequence does not match any existing Policy Block sequence in FortiManager, the policy block is not imported and a warning is displayed.

- **New policy block sequence detected**: When a device is moved to a new adom or added to another FortiManager, if the imported policy block sequence does not exist, FortiManager detects the new policy block sequence and prompts the administrator to enter policy block name before importing it.

### Example 1: Exact match

If the imported policy sequence exactly matches an existing policy block sequence, FortiManager imports the policies under the same existing policy block:

**Step summary:**

Import a policy package that already exists in ADOM and contains policy blocks where there are no policy sequence changes and no configuration changes made on the FortiGate. The *Import Configuration* wizard will detect the policy block as an exact match, as shown in the example below.

**To import a policy block that exactly matches:**

**1.** Navigate to *Device Manager* and select a device in the table. **2.** Click *Import Configuration > Import Policy Package > Next*.

Observe that under *Review detected Policy Blocks*, the policy block is shown as *Exact Match*.

<!-- page 551 -->

**3.** Click *Next > Next* to complete the import.

**4.** Verify under *Policy & Objects > Policy Packages* that the imported policy package still contains the policy block.

<!-- page 552 -->

### Example 2: Exact match with modified content

If the policy block policy content is modified on the FortiGate, but the policy sequence remains unchanged, FortiManager still detects it as an exact match and imports the policy block while overriding the existing content in FortiManager.

**Step summary:**

Import a policy package that already exists in the ADOM and contains policy blocks, where there are no policy sequence changes, but configuration changes were made directly on the FortiGate. The *Import Configuration* wizard will detect the policy block as *Exact Match with Modified Content*.

**To import a policy block that exactly matches with modified content:**

**1.** In the *Device Manager*, the FortiManager shows that policy package *FGTVM81_root* is out of sync because changes were made on the device and must be imported to synchronize FortiManager.

<!-- page 553 -->

**2.** Click *Import Configuration > Import Policy Package > Next*.

Observe that under *Review detected Policy Blocks*, the policy block is shown as *Content modified*, indicating that FortiManager will save the content changes.

<!-- page 554 -->

**3.** Click *Next > Next* to complete the import. After the import finishes, the content changes will be reflected in FortiManager.

### Example 3: Sequence mismatch

If the imported policy sequence does not match any existing policy block sequence in FortiManager, the policy block is not imported and a warning is displayed.

**Step summary:**

Import a policy package that already exists in the ADOM and contains policy block after modifying the policy block sequence directly on the FortiGate. The *Import Configuration* wizard will detect the policy block as a *Sequence Mismatch* and will not import it.

**To import a policy that contains a policy block sequence mismatch:**

**1.** FortiManager shows that policy package *FGTVM81_root* is out of sync because changes were made on the device and must be imported to synchronize FortiManager.

**2.** Navigate to *Device Manager* and select a device in the table. **3.** Click *Import Configuration > Import Policy Package > Next*.

<!-- page 555 -->

Observe that under *Review detected Policy Blocks*, the policy block is shown as *Sequence mismatch*.

**4.** Click *Next > Next* to complete the import. After the import finishes, policy block *PB_1* will **not** be imported because the policy sequence no longer matches.

<!-- page 556 -->

### Example 4: New policy block sequence detected

When a device is moved to a new adom or added to another FortiManager, if the imported Policy Block sequence does not exist, FortiManager detects the new Policy Block sequence and prompts the administrator to enter a Policy Block name before importing it.

**Step summary:**

Move the device to a new ADOM and import the policy package. During import, FortiManager detects the new policy block sequence and prompts the administrator to enter a policy block name.

**To import existing policy blocks from a device into a new ADOM:**

**1.** Create or edit an ADOM and add the existing device with policy block to it.

**2.** In the new ADOM, go to the *Device Manger* and click *Import Configuration > Import Policy Package > Next*.

<!-- page 557 -->

Observe that under *Review detected Policy Blocks*, the policy block is shown as *New Policy Block*.

**3.** Enter a name for each detected policy block (for example PB_1 and PB_2 in the example below).

<!-- page 558 -->

**4.** Click *Next > Next* to complete the import.

**5.** After the import finished, verify that the policy blocks were successfully imported under *Policy & Objects* *> Policy Packages*.

<!-- page 559 -->

## Exporting and importing policy blocks

Policy block export and import allows administrators to export policy blocks to an encrypted file and import them into another ADOM on the same FortiManager or into a different FortiManager instance.

You can export a single policy block, multiple policy blocks, or an entire policy package that references policy blocks. During import, the selected policy blocks are recreated in the target ADOM or FortiManager.

Exported policy blocks also include the configurations of used objects. If an object does not already exist on the importing ADOM, it will be created. If the same object already exists, it will be replaced by the imported object.

**Scope and limitations**

- Policy blocks are exported to an encrypted file; the password supplied at export must match the password supplied at import, otherwise the file cannot be decrypted.

- You cannot import a policy block into an ADOM if a policy block already exists with the same name. To replace an existing policy block with an imported one, you can delete the existing policy block from the ADOM before proceeding with the import.

- A policy package that references policy blocks can be exported as a whole; the related policy blocks are included in the exported file and imported together with the package.

- Policy blocks can only be imported into ADOMs that are on the same version as the originating ADOM. For example, if a policy block is exported from a ADOM on version 7.6, it can only be imported into another ADOM on version 7.6.

- Local policy blocks cannot be imported into the Global Database ADOM.

**To export a policy block from an ADOM:**

**1.** Enter the target ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select *Policy Blocks* in the tree menu. **4.** Choose one or more policy blocks in the table.

<!-- page 560 -->

**5.** In the toolbar, select *More > Export Policy Block*. **6.** In the *Password* field, enter a password for the policy block file, and then enter it again in the *Confirm* *Password* field. **7.** Click *OK* to export the file.

**To import a policy block in an ADOM:**

**1.** Enter the target ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select *Policy Blocks* in the tree menu. **4.** In the toolbar, select *More > Import Policy Block*. **5.** In the *File* field, browse to the file location or drag-and-drop it into the selection window. **6.** In the *Password* field, enter the password set when the policy block was exported. **7.** Click *OK*.

## Creating proxy policies in policy blocks

FortiManager policy blocks support proxy policies.

**To create a proxy policy in a policy blocks:**

**1.** Go to *Policy & Objects*, and enable *Policy Block* and *Proxy Policy* under *Feature Visibility*. Both features must be enabled. See Feature visibility on page 426. **2.** Create the proxy policy in a policy block: **a.** Go to *Policy & Objects > Policy Packages*, and select a *Policy Block* in the tree menu. For information on creating a new policy block, see Creating policy blocks on page 546. **b.** Select *Proxy Policy* under the policy block. **c.** Configure the details of the proxy policy, and click *OK*. For more information, see Create a new proxy policy on page 490. **3.** Append the policy block to the policy package. See Appending a policy block to a policy package on page 561. **4.** Install the policy package to your device. See Installing policy blocks on target devices on page 562.

## Creating virtual wire pair policies in policy blocks

FortiManager policy blocks support firewall virtual wire pair (VWP) policies.

**To create a virtual wire pair policy in a policy block:**

**1.** Go to *Policy & Objects*, and enable *Policy Block* and *Virtual Wire Pair Policy* under *Feature Visibility*. Both features must be enabled. See Feature visibility on page 426. **2.** Create the VWP policy in a policy block:

<!-- page 561 -->

**a.** Go to *Policy & Objects > Policy Packages*, and select a *Policy Block* in the tree menu. For information on creating a new policy block, see Creating policy blocks on page 546. **b.** Select *Firewall Virtual Wire Pair Policy* under the policy block. **c.** Configure the details of the VWP policy, and click *OK*. For more information, see Create a new firewall virtual wire pair policy on page 473. **3.** Append the policy block to the policy package. See Appending a policy block to a policy package on page 561. **4.** Install the policy package to your device. See Installing policy blocks on target devices on page 562.

## Appending a policy block to a policy package

Once a policy block is created, it can be appended to a policy package. After appending the policy block to a policy package, assigning installation targets, and installing the policy package to the installation targets, all of the policies in the policy block are installed to the target.

After a policy block has been appended to a policy package, you can freely add or remove policies that make up the policy block without needing to reappend the policy block to the policy package each time.

**To append an existing policy to a policy block:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Click *[Policy Package Name] > [Policy Type]*. For example, *default > Firewall Policy*. **4.** In the toolbar, select *Policy Block > Append Policy Block*.

**5.** Select the policy block from the dropdown and click *OK*.

Deleting a policy block after it is appended to a policy package will automatically remove the policy block (and the included policies) from the policy package.

<!-- page 562 -->

## Installing policy blocks on target devices

**To install policy blocks on targets using Install On:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** Install from the policy blocks menu: **a.** Select a policy block from the tree menu. **b.** Click the edit icon in the *Install On* column. **c.** Select the target device(s) for installation. You can select any installation targets.

**3.** Install from the policy package: **a.** Go to a policy package where the policy block is installed, and select the policy block. **b.** Click the edit icon in the *Install On* column. **c.** Select the target device(s) for installation. You can select any installation targets, including ones not assigned to the policy package's installation targets.

<!-- page 563 -->

**4.** Click *Apply*, and install the policy block using *Installation Targets*. In the example below, Policy *a1*, *a4*, and *a5* are installed.

<!-- page 564 -->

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

<!-- page 565 -->
## Controlling access to policy blocks

This topic includes the following sections:

- Role-based access control for policy blocks on page 565

- Individual administrator access control for policy blocks on page 565

### Role-based access control for policy blocks

FortiManager supports role-based access control (RBAC) for policy packages and objects. In order to configure read-only access to policy blocks using profiles, an administrator profile must be created with *Read-Only* permissions for *Policy Packages & Objects*. This permission level limits the administrator to read-only permissions for all FortiManager policy and object configuration, including policy blocks.

For more information on configuring an administrator profile, see Creating administrator profiles on page 1294 and Permissions on page 1290.

### Individual administrator access control for policy blocks

You can restrict an individual administrator's access to specific policy blocks, and the administrator will only be able to edit, move, and delete those policy blocks.

The administrator will be able to view unspecified policy blocks in *Policy & Objects* and in policy packages, but will not be able to access, edit, move, or delete them.

<!-- page 566 -->

**To configure an administrator's access to policy blocks:**

**1.** Go to *System Settings > Administrators* and create or edit an administrator. **2.** Under *Policy Block*, you can specify the policy blocks that the administrator will have read/write access to.

- *All Policy Blocks*: The administrator has access to all policy blocks.

- *Specify*The administrator will only have access to the specified policy blocks. The administrator can see that unspecified policy blocks exist and can see them in policy packages, but they cannot be edited, moved, or deleted.

Only policy blocks in ADOMs to which the administrator has access are displayed in the *Specify* list.

**3.** Click *OK* to save the administrator.

**Example of specifying administrator access to policy blocks:**

**1.** In an ADOM , two policy blocks have been configured: *PB1* and *PB2*.

**2.** An new administrator is configured with permissions to allow management for two policy packages and policy block *PB1*.

<!-- page 567 -->

**3.** In *Policy & Objects > Policy Packages*, the administrator can see the policy packages and both policy blocks, but only has edit/move/delete permissions for *PB1*.

<!-- page 568 -->

**4.** The administrator can see that policy block *PB2* exists in the policy package, but cannot edit, add, or remove it.

## Migrating global policies to policy blocks

Existing global policies can be migrated to local policy blocks using the CLI to get the configuration and using FortiManager scripts to recreate the policies in a local ADOM.

In the example below, the global policy package contains 20 firewall header and footer policies. These policies are assigned to a local ADOM and installed to FortiGate devices.

**To migrate global policies to a Policy Block:**

**1.** Get the header and footer policy configuration from the Global Database ADOM. **a.** Open the FortiManager CLI terminal and enter the following command to get the header policy configurations:

<!-- page 569 -->

`execute fmpolicy print-adom-package Global 1 <package ID> 1474 all` **b.** Copy the output from the script. **c.** Repeat these steps for the footer policy using the following command: `execute fmpolicy print-adom-package Global 1 <package ID> 1476 all`

**2.** Save the policy configuration into FortiManager scripts in the local ADOM. **a.** In the local ADOM, go to *Device Manager > Scripts* and click *Create New > Script*. **b.** Paste the contents from the CLI output from the previous step into a separate header and footer script. **c.** In the pasted *Script Details*, change the *Policy ID* to `0` and change the script's first line from '`config` `global header policy`' to '`config firewall policy`' and save the changes, otherwise the local ADOM will not recognize when the script is run using global syntax and gives an error. **d.** For *Run script on* select *Policy Package or ADOM Database*.

<!-- page 570 -->

**3.** Unassign the global policy package. This removes the global configuration from the local ADOM so that you can re-create the policies as policy blocks using the configured script. **a.** In the Global Database ADOM, go to *Policy & Objects > Policy Packages*. **b.** Select the policy package and click *Action > Unassign*.

**4.** Import the objects used by the Global policy package into the local ADOM. **a.** In the local ADOM, go to *Device Manager > Device & Groups*. **b.** Select the managed FortiGate and choose *Import Configuration > Import all objects*.

**5.** Create the header and footer policy blocks. **a.** In the local ADOM, create two policy blocks named *Top-Policy Block* and *Bottom-Policy Block* respectively. The purpose is to append one policy block to the top of the local policy package as the header and the other at the bottom as the footer.

<!-- page 571 -->

**b.** Append *Top-Policy Block* to the top of the policy package and *Bottom-Policy Block* at the bottom.

**6.** Run the script to create the local policies. **a.** Go to *Device Manager > Scripts*. **b.** Run the header script on *Top-Policy Block*.

<!-- page 572 -->

**c.** Run the footer script on *Bottom-Policy Block*.

**7.** In the local ADOM, go to *Policy & Objects > Policy Packages > Firewall Policy*. The local policy package has the global policies added through the policy block after running the scripts.

**8.** Install the policy package to the managed FortiGate devices to remove the global policy and re-create the policy with the new local policy blocks.

<!-- page 573 -->

On FortiGate, the policies re-created through the *Top-Policy Block* and *Bottom-Policy Block* are shown in sequence, and the migration from the global policy package to policy blocks is complete.

<!-- page 574 -->
