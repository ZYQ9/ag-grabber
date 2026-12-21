---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Administrators"
title: "Workspace settings"
pages: [1306, 1335]
---

# Workspace settings

<!-- page 1306 -->

Workspace settings allow you to enable or disable workspace or workflow modes which are used for managing configurations on the FortiManager.

The following options are available:

| **Mode** | **Description** |
|---|---|
| **Disable** | This is the default FortiManager operation. Administrators are able to make configuration changes on the FortiManager without locking an ADOM or creating a session. Administrators are not restricted from concurrently making changes to the same devices, policies or objects which can cause conflicts to occur in environments where many administrators may be working in the same ADOM or on the same policies. |
| **All ADOMs** | Enable workspace settings for all ADOMs. |

| **Workspace (All** **ADOMs)** | Workspace mode enables locking ADOMs, devices, or policy packages so that an administrator can prevent other administrators from making changes to the elements that they are working in. In workspace mode, ADOMs, or individual devices or policy packages must be locked before policy, object, or device changes can be made. Multiple administrators can lock different devices and policy packages within a single, unlocked ADOM at the same time. When an individual device or policy package is locked, other administrators can only lock the ADOM that contains the locked device or policy package by disconnecting the administrator that locked it. In workspace mode, the ADOM must be locked before changes can be made in AP Manager, FortiClient Manager, VPN Manager, and FortiSwitch Manager, and some settings in System Settings. See Workspace mode on page 1309. |
|---|---|
| **Workflow (All** **ADOMs)** | Workflow mode allows administrators to create sessions in which to perform their configuration changes. New sessions must be created or ongoing sessions must be opened before any configuration changes can be made. Multiple administrators are able to create and work in sessions concurrently. Once the changes are completed, the administrator can submit the session. The session can then be selectively approved by an administrator assigned to the *Approval Group*. See Workflow mode on page 1318. ADOM, policy or device locking is not required in workflow mode. See Workflow mode on page 1318. |
| **Mode** | **Description** |

| **Per-Admin** | Per-admin mode allows administrators to stage policy and object changes in an ADOM within their own unique session. Sessions are preserved automatically until they are synchronized to the ADOM database or manually discarded. An administrator's session is carried over even when an administrator logs out. Changes made within a per-admin session are not synchronized to the ADOM database automatically. Policy and object changes are only visible to that administrator and can not be installed until the administrator commits their changes. Before committing their changes, administrators can validate their session to check for conflicts. Changes committed to the ADOM database by other administrators can be synchronized and merged before or during the commit. See Per-admin mode on page 1328. |
|---|---|

| **Per-ADOM** | Enable workpsace settings per-ADOM. |
|---|---|

| **Workspace (Per-** **ADOM)** | Workspace mode (Per-ADOM) allows you to set the workspace mode settings on a per-ADOM basis. When this option is enabled, you can select a workspace mode to apply to the ADOM in the ADOM's settings. See Configure workspace mode settings on page 1307. For example, you can set ADOM1 to *Workspace*, ADOM2 to *Workflow*, and ADOM3 to *Disable*. |
|---|---|

<!-- page 1307 -->

### Configure workspace mode settings

Workspace mode settings can be applied to all ADOMs or on a per-ADOM basis.

After changing the workspace mode, you will be automatically logged out of the FortiManager.

**To configure workspace mode settings in the GUI:**

**1.** Go to *System Settings > Advanced > Workspace*. **2.** Select a workspace *Mode* from one of the following options:

- *Disable*

- *All ADOMs > Workspace*

- *All ADOMs > Workflow*

- *All ADOMs > Per-Admin*

- *Per-ADOM* For more information on the different modes, see Workspace settings on page 1306.

<!-- page 1308 -->

**3.** Click *Apply*. Your session ends, and the FortiManager login screen is displayed. **4.** Optionally, if *Per-ADOM* mode is selected, you can configure each ADOM's individual workspace setting. See Configuring workspace mode settings per-ADOM on page 1308.

**To configure workspace mode settings in the CLI:**

In the *CLI Console* enter the following CLI commands:

```
config system global
    set workspace-mode {disabled | normal | per-admin | per-adom | workflow}
end
```

See the FortiManager CLI Reference for more information.

### Configuring workspace mode settings per-ADOM

When *Workspace (Per-ADOM)* mode has been enabled, you can choose workspace mode settings for each ADOM while editing the ADOM's settings.

**To configure workspace settings per ADOM in the GUI:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click an ADOM, or right-click the ADOM and select *Edit*. The *Edit ADOM* page is displayed. **3.** In the *Workspace Mode* area, select a workspace mode to apply to the ADOM.

This option is only displayed when *Workspace Mode (Per-ADOM)* is enabled.

<!-- page 1309 -->

**4.** Click *OK*. Your session ends, and the FortiManager login screen is displayed.

## Workspace mode

Workspace mode is used to control the creation, configuration, and installation of devices, policies, and objects. It helps to ensure that only one administrator can make changes to an element at one time.

**When workspace mode is enabled:**

- Individual devices and policy packages can be locked, as well as entire ADOMs.

- Other administrators are unable to make changes to the locked element.

- *Device Manager* and *Policy & Objects* are read-only by default. You must lock the ADOM, a device, or a policy package before you can make any changes.

- New devices and policy packages can only be added when the entire ADOM is locked.

- When an individual device or policy package is locked, other administrators can only lock the ADOM that contains the locked device or policy package by disconnecting the administrator that locked it, thus breaking the lock.

Individual devices cannot be locked if ADOMs are in advanced mode (ADOM device modes on page 1194).

The entire ADOM must be locked to create a script, but the script can be run directly on a device when only the device is locked. See Run a script on page 278.

### Locking an ADOM

If workspace is enabled, you must lock an ADOM prior to making changes in Policy & Objects, AP Manager, VPN Manager, FortiSwitch Manager, and Extender Manager, as well as performing any device-level changes to

<!-- page 1310 -->

a device, such as upgrading firmware for a device.

When using the FortiManager API, the ADOM does not need to be locked in order to perform device-level changes.

Policy packages, policies, objects, policy blocks, and devices can be individually locked. See:

- Locking a policy package on page 1312

- Locking a policy on page 1313

- Locking an object on page 1314

- Locking a Policy Block on page 1314

- Locking a device on page 1311

In the GUI, the padlock icon shown next to the ADOM name on the banner and in the *All ADOMs* list will turn green when you lock an ADOM. If it is red, it means that another administrator has locked the ADOM.

When an ADOM is locked, other administrators are unable to make changes in that ADOM until you either unlock the ADOM, or log out of the FortiManager. Optionally, ADOM lock override can be enabled, allowing an administrator to unlock an ADOM that has been locked by another administrator and discard all of their unsaved changes.

**To lock the ADOM you are in:**

**1.** Ensure you are in the ADOM that will be locked. **2.** Click the padlock icon in the banner, next to the ADOM name. The padlock icon changes to a locked state, and the ADOM is locked.

**To lock an ADOM from System Settings:**

**1.** Go to *System Settings > ADOMs*. **2.** Right-click on the ADOM operating in workspace mode and select *Lock*, or select the ADOM then click *More* *> Lock* in the toolbar. You do not need to be in that ADOM to lock it. The padlock icon next to the ADOM's name changes to a locked state, and the ADOM is locked.

Locking an ADOM automatically removes locks on devices and policy packages that you have locked within that ADOM. If you have unsaved changes, a confirmation dialog box will give you the option to save or discard them.

**To unlock the ADOM you are in:**

**1.** Ensure you are in the locked ADOM. **2.** Ensure that you have saved any changes by clicking *Save* in the toolbar. **3.** Click the locked padlock icon in the banner, next to the ADOM name. Only the administrator who locked the ADOM can unlock it. If you have not saved your changes, a

<!-- page 1311 -->

confirmation dialog box will give you the option to save or discard your changes. The padlock icon changes to an unlocked state, and the ADOM is unlocked.

**To unlock an ADOM from System Settings:**

**1.** Go to *System Settings > ADOMs*. **2.** Right-click on the locked ADOM and select *unlock*, or select the ADOM then click *More > Unlock* in the toolbar. You do not need to be in that ADOM to unlock it, but you must be the administrator that locked it. If you have not saved your changes, a confirmation dialog box will give you the option to save or discard your changes. The padlock icon next to the ADOM's name changes to a locked state, and the ADOM is unlocked.

All elements are unlocked when you log out of the FortiManager. If you have unsaved changes, a confirmation dialog box will give you the option to save or discard your changes.

**To enable or disable ADOM lock override:**

Enter the following CLI commands:

```
config system global
   set lock-preempt {enable | disable}
end
```

### Locking a device

In workspace mode, a device must be locked before changes can be made to it. You can lock a device by locking the ADOM that the device is in or by locking the individual device.

Other administrators will be unable to make changes to that device until you unlock it, log out of the FortiManager, or they forcibly disconnect you when they are locking the ADOM that the device is in.

Individual device locks will be removed if you lock the ADOM that the device is in.

**To lock an individual device:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups*. **3.** In the device list, right-click on the device and select *Lock*. A padlock icon in the locked state is shown next to the device name to indicate that the device is locked. Other administrators are now unable to make changes to the device, and cannot lock the ADOM without first forcing you to disconnect.

Individual devices cannot be locked if ADOMs are in advanced mode (ADOM device modes on page 1194).

<!-- page 1312 -->

**To unlock a device:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups*. **3.** Ensure that you have saved any changes by clicking *Save* in the toolbar. **4.** In the device list, right-click on the locked device and select *Unlock*. If you have not saved your changes, a confirmation dialog box will give you the option to save or discard your changes. After unlocking, the padlock icon next to the device name is removed, and the device is unlocked. The device will also be unlocked when you log out of the FortiManager.

All devices are unlocked when you log out of the FortiManager. If you have unsaved changes, a confirmation dialog box will give you the option to save or discard them.

### Locking a policy package

In workspace mode, a policy package must be locked before changes can be made to it. You can lock a policy package by locking the ADOM that the policy package is in or by locking the individual policy package.

Other administrators will be unable to make changes to that policy package until you unlock it, log out of the FortiManager, or they forcibly disconnect you when they are locking the ADOM that the package is in.

Individual device locks will be removed if you lock the ADOM that the package is in.

**To lock an individual policy package:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the policy package list, right-click on the package and select *Lock*. A padlock icon in the locked state is shown next to the package name to indicate that it is locked. Other administrators are now unable to make changes to the policy package, and cannot lock the ADOM without first forcing you to disconnect.

**To unlock a policy package:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Ensure that you have saved any changes by clicking *Save* in the toolbar. **4.** In the policy package list, right-click on the locked package and select *Unlock*. If you have not saved your changes, a confirmation dialog box will give you the option to save or discard your changes. After unlocking, the padlock icon next to the package name is removed, and the package is unlocked. The package will also be unlocked when you log out of the FortiManager.

All policy packages are unlocked when you log out of the FortiManager. If you have unsaved changes, a confirmation dialog box will give you the option to save or discard them.

<!-- page 1313 -->

### Locking a policy

In workspace mode, administrators can lock individual policies, except for policies used by policy blocks. You cannot lock an individual policy when the policy is used in a policy block.

If you want to modify a policy, you don't need to lock the entire policy package. Once you lock a policy, a padlock icon appears beside the policy. Others are now unable to modify your policy or lock the policy package where the locked policy is in, and unable to lock the ADOM.

You cannot lock an individual policy when the policy it is used in a policy block.

If you move your cursor to the padlock icon, you can see who locked the policy and the time at which it was locked.

**To enable per-policy lock in the GUI:**

**1.** Go to *System Settings > Advanced > Workspace*. **2.** Enable Workspace mode. **3.** Toggle the *Per-Policy Lock* setting to the *ON* position.

**To enable per policy lock in the CLI:**

**1.** In the *CLI Console* widget enter the following CLI commands:

```
config system global
   set per-policy-lock enable
end
```

**To lock a policy:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* > *Policy Packages*. **3.** In the policy package list, select the policy package, and right-click on the policy and select *Edit*. The *Edit IPv4 Policy* pane opens. **4.** In the *Edit IPv4 Policy* pane, modify the name and then click *OK*. A padlock icon in the locked state is shown next to the policy name to indicate that it is locked. You can still lock the policy package or the whole ADOM with confirmation. Other administrators are now unable to make changes to this policy or the policy package, and cannot lock the ADOM without first forcing you to disconnect. **5.** Click *Save* in the toolbar to save your changes.

A green padlock icon next to the sequence number of the policy indicates that the current administrator locked the policy. A red padlock icon indicates that another administrator locked the policy.

<!-- page 1314 -->

**Sequence lock:**

If you add two or more policies, a sequence lock appears at the top. The sequence lock ensures that the order of the policies is managed by one administrator at any given time, other administrators see a red padlock icon at the top.

Once you save your changes, the sequence lock disappears allowing other administrators to change the order of the policies.

If an administrator sets up a sequence lock, other administrators can neither create a new policy nor insert a policy. They can however, edit an existing policy.

### Locking an object

In Workspace mode, when you lock an ADOM, all objects in that ADOM are locked, and other administrators are prevented from modifying any objects within the ADOM.

You can alternatively lock individual objects so that others remain available for other administrators to modify. To lock an individual object, you must first lock a policy package or individual policy (if per-policy lock is enabled). Once the policy package or policy is locked, you can proceed to lock and modify individual objects in the ADOM.

When editing a policy package or policy, you do not need to lock an individual object before editing it, but doing so will prevent any potential conflicts that may occur if another administrator chooses to edit the same object at the same time.

**To lock an individual object in Workspace mode:**

**1.** Lock a Policy Package or individual Policy. See Locking a policy package on page 1312 and Locking a policy on page 1313 **2.** Go to *Policy & Objects* and locate the object you want to modify. **3.** Right-click on the object in the table, and select *Lock*. The object is now locked. Other administrators will see a red lock icon next to the object indicating that it cannot be edited. **4.** Complete and save your changes to the object. **5.** Right-click on the object in the table, and select *Unlock*.

### Locking a Policy Block

In Workspace mode, administrators can lock an individual Policy Blocks in order to perform create, edit, or delete operations. This allows the administrator to perform these operations in Workspace Mode without needing to lock the entire ADOM.

**To lock a Policy Bock in Workspace mode:**

**1.** When Workspace Mode is enabled, right-click on a Policy Block, and click *Lock*. **2.** When a Policy Block is locked, the *Save* button is highlighted after changes have been made to the Policy Block.

<!-- page 1315 -->

**3.** Click *Save* to save your changes.

**4.** After editing a Policy Block, you can lock the ADOM or an individual Policy Package and then insert the Policy Block into it.

- If the Policy Block is inserted into a Policy Package, the same user can't lock the Policy Package and the Policy Block at the same time.

For example, the Policy Block "Policy-Block" is inserted into the package "default". The administrator can only lock either "Policy-Block" or "default". If they attempt to lock both, they will get the error: "Lock conflict with other types of locks".

<!-- page 1316 -->

### Adding new devices and policy packages without locking the ADOM

The following global command is available in the FortiManager CLI to allow administrators to add devices and policy packages without needing to lock the ADOM while in Workspace mode. By default, this command is set to disabled.

```
set device-policy-package-lock-allow-add {enable | disable}
```

<!-- page 1317 -->
**To allow administrators to add devices and policy packages without locking the ADOM:**

**1.** In the FortiManager CLI, enter the following commands:

```
config system global
       set device-policy-package-lock-allow-add enable
end
```

**2.** Enter an unlocked ADOM with Workspace mode enabled. **3.** Go to *Device Manager > Devices  & Groups*. Administrators are able to add devices using the *Add Device* menu in the toolbar. After a device is added, it becomes locked. **4.** Go to *Policy & Objects > Policy Packages*. Administrators are able to create new policy packages using the *Policy Packages* menu in the toolbar. After the policy package is created, it becomes locked.

### Install and unlock setting for Workspace mode

You can optionally configure Workspace mode to include the *Install and Unlock* option when performing an installation.

This setting is helpful for ensuring that ADOMs do not remain locked after the administrator has completed their work.

This setting can only be configured in the CLI after workspace mode has been enabled.

**To enable the install and unlock setting in Workspace mode:**

**1.** In the FortiManager CLI, enter the following commands:

```
config system global
set workspace-unlock-after-install enable
```

**2.** The next time an administrator performs work in a locked ADOM and opens the Install Wizard, they will see the following option included to *Install and Unlock*. When selecting this option, the ADOM will be automatically unlocked once the install is complete.

<!-- page 1318 -->

## Workflow mode

Workflow mode is used to control the creation, configuration, and installation of policies and objects. It helps to ensure all changes are reviewed and approved before they are applied. In workflow mode, administrators make their changes within an ADOM by opening a session. Submitted sessions can then be approved to apply those changes to the ADOM.

**When workflow mode is enabled:**

- Administrators must start a session before configuration changes can be made in an ADOM.

New sessions cannot be created by the administrator until the active session has been saved and closed, submitted, or discarded.

- Once changes have been made, the session can either be discarded and the changes deleted, saved and continued later, or submitted for approval.

- When a session is submitted for approval, email messages are sent to the approvers, who can then approve or reject the changes directly from the email message or within the ADOM itself. See Workflow approval on page 1319.

- If one approver from each approval group approves the changes, then another email message is sent, and the changes are implemented. If any of the approvers reject the changes, then the session can be repaired and resubmitted as a new session, or discarded.

- Sessions can be approved in any order, and conflicts between sessions are identified and can be merged or discarded. The changes made in a session can be viewed at any time from the session list in the ADOM by selecting *View Diff*.

<!-- page 1319 -->

### Workflow approval

Workflow approval matrices specify which users must approve or reject policy changes for each ADOM.

Up to eight approval groups can be added to an approval matrix. One user from each approval group must approve the changes before they are accepted. An approval email will automatically be sent to each member of each approval group when a change request is made.

Email notifications are automatically sent to each approver, as well as other administrators as required. A mail server must be configured, see Mail Server on page 1238, and each administrator must have a contact email address configured, see Managing administrator accounts on page 1254.

This menu is only available when `workspace-mode` is set to `workflow`.

### Configuring workflow approvals in workflow (All ADOMs) mode

In Workflow (All ADOMs) mode, the approval matrix for all ADOMs can be configured under workflow settings.

**To create a new approval matrix:**

**1.** Go to *System Settings > Advanced > Workspace* and ensure *Mode* is set to *Workflow (ALL ADOMs)*. **2.** Click *Create New*.

**3.** Configure the following settings:

| **ADOM** | Select the ADOM from the dropdown list. |
|---|---|
| **Approval Group** | Select to add approvers to the approval group. Select the add icon to create a new approval group. Select the delete icon to remove an approval group. At least one approver from each group must approve the change for it to be adopted. |
| **Send an Email Notification** **to** | Select to add administrators to send email notifications to. The administrator must have a valid email address. See Creating administrators on page 1256. |
| **Mail Server** | Select the mail server from the dropdown list. A mail server must already be configured. See Mail Server on page 1238. |

**4.** Click *OK* to create the approval matrix.

<!-- page 1320 -->

### Configuring workflow approvals in workspace (Per-ADOM)

In Workspace (Per-ADOM) mode, the approval matrix for each ADOM is configurable in the ADOM's settings.

**To create a new approval matrix for an ADOM in Per-ADOM mode:**

**1.** Go to *System Settings > Advanced > Workspace* and ensure *Mode* is set to *Workspace (Per-ADOM)*. **2.** Go to *System Settings > ADOMs*. **3.** Choose an *ADOM* and select *Edit* in the toolbar. **4.** Under *Workspace Mode*, ensure that *Workflow* is selected. **5.** Configure the *Approval Group*, *Send Email Notification to*, and *Mail Server* settings as required, and click *OK*.

## Workflow sessions

Administrators use workflow sessions to make changes to policies and objects. The session is then submitted for review and approval or rejection by the administrators defined in the ADOMs workflow approval matrix.

Administrators with the appropriate permissions are able to approve or reject any pending requests . When viewing the session list, they can choose any pending sessions, and click the approve or reject buttons. They can also add a comment to the response. A notification will then be sent to the administrator that submitted the session and all of the approvers.

Sessions can be approved in any order, and are not restricted to being approved in the order that they are submitted. See Approving or rejecting a session on page 1323.

If the session was approved, no further action is required. If the session was rejected, the administrator will need to either repair or discard the session. See Repairing a rejected session on page 1324.

Administrators can also fix conflicts that are detected while approving sessions. See Resolving session conflicts on page 1324

Sessions can be discarded at any time before it is approved. See Discarding a session on page 1322

The Global Database ADOM includes the *Assignment* option, for assigning the global policy package to an ADOM. Assignments can only be created and edited when a session is in progress. After a global database session is approved, the policy package can be assigned to the configured ADOM. A new session will be created on the assigned ADOM and automatically submitted; it must be approved for the changes to take effect.

### Starting a workflow session

A workflow session must be started before changes can be made to the policies and objects. A session can be saved and continued at a later time, discarded, or submitted for approval.

While a session is in progress, devices cannot be installed.

<!-- page 1321 -->

**To start a workflow session:**

**1.** Ensure that you are in the correct ADOM. **2.** From the *Sessions* menu in the toolbar, select the *Workflow Session* dropdown.

**3.** Click *New*.

**4.** Enter a name for session, add a comment describing the session, then click *OK* to start the session. You can now make the required changes to the policy packages and objects. See Policy & Objects on page 419.

### Saved sessions

A session can be saved and continued later.

A new session cannot be started until the in progress or saved session has either been closed, submitted for approval, or discarded.

**To save your session:**

While currently working in a session, click *Save* in the toolbar. After saving the session, you can continue to edit it.

**To open an in progress session:**

**1.** Ensure you are in the correct ADOM. **2.** Select the *Workflow Session* dropdown. **3.** Click *Open*. The *Open Session* dialog is displayed. **4.** Select a session from the *Sessions in Progress* dropdown, and click *OK*.

<!-- page 1322 -->

### View session diff

A session diff can be viewed prior to submitting the session for approval.

**To view the session diff:**

**1.** While currently working in a session, ensure that the session has been saved. See Saved sessions on page 1321. **2.** Click *Workflow Session > View Diff*. The *Session Diff* dialog box opens. New changes introduced by the session are identified in green.

**3.** Click *Close* to close the dialog box and return to the session.

### Discarding a session

A session can be discarded at any time before it is approved. A session cannot be recovered after it is discarded.

**To discard an in progress session:**

**1.** Ensure you are in the correct ADOM. **2.** Open the in progress session to be discarded. **3.** Select *Workflow Session > Discard*. **4.** Click *OK*. The changes are deleted and the session is discarded.

### Submitting a session

When all the required changes have been made, the session can be submitted for approval. A session must be open to be submitted for approval.

<!-- page 1323 -->

When the session is submitted, email messages are sent to all of the approvers and other administrators defined in the approval matrix (see Workflow approval on page 1319).

**To submit a session for approval:**

**1.** Select *Workflow Sessions > Submit*. **2.** Enter the following in the *Submit for Approval* dialog box:

| **Comments** | Enter a comment describing the changes that have been made in this session. |
|---|---|
| **Attach configuration** **change details** | Select to attach configuration change details to the email message. |

**3.** Click *OK* to submit the session.

### Approving or rejecting a session

Sessions can be approved or rejected by the members of the approval groups either directly from the email message that is generated when the session is submitted, or from the session list. Sessions can be approved or rejected in any order.

When a session is approved or rejected, new email messages are sent out.

### Approve or reject from the email

**To approve or reject a session from the email message:**

**1.** If the configuration change details was submitted with the session, review the diff at the bottom of the email or by opening the HTML file. **2.** Select *Approve this request* or *Reject this request* in the *Action* section to approve or reject the request. A web page will open showing the approve workflow, basic information, approval matrix, and session log for the session. **3.** Add a *Description* with information about why the session was approved or rejected. **4.** Click *Approve* or *Reject* in the *Approve Workflow* section. A new email message will be sent containing the same information.

The *Approve this request* and *Reject this request* options are only available when config changes are attached to the submitted session. When the config changes are not attached, the admin can instead click *Login FortiManager to* *process this request* to log in to the FortiManager, and view the diff, approve or reject the session from the session list.

<!-- page 1324 -->

### Approve or reject from the session list

**To approve a session from the session list:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Workflow Session > Session List*. The *Session List* dialog box opens; see Viewing the session list on page 1327. **3.** Select a session that can be approved from the list. **4.** Optionally, click *View Diff* to view the changes that you are approving. **5.** Click *Approve*. **6.** Enter a comment in the *Approve Session* window, then click *OK* to approve the session.

**To reject a session from the session list:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Workflow Session > Session List*. The *Session List* dialog box opens; see Viewing the session list on page 1327. **3.** Select a session that can be rejected from the list. **4.** Optionally, click *View Diff* to view the changes that you are rejecting. **5.** Click *Reject*. **6.** Enter a comment in the *Reject Session* window, then click *OK* to reject the session. A session that has been rejected can be repaired and resubmitted by the admin who created it. See Repairing a rejected session on page 1324.

### Repairing a rejected session

When a session is rejected, it can be repaired to correct the problems with it.

**To repair a workflow session:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Workflow Session > All Sessions*. The *Session List* dialog box opens; see Viewing the session list on page 1327. **3.** Select a rejected session, then click *Repair*. The session is opened so it can be corrected. **4.** Make the configuration changes required to correct it, and then resubmit the session for approval.

### Resolving session conflicts

Because workflow mode allows administrators to approve sessions in any order, changes can effect each other and cause conflicts to occur. When this occurs, the approving administrator will see a conflict error when attempting to approve the session. The administrator can review the changes and has the option to merge non conflicting changes and resubmit the session for approval.

<!-- page 1325 -->

**To resolve a conflict during session approval:**

**1.** As an approver, go to *Workflow Session > All Sessions*. **2.** Select and approve the desired session. When a conflict is detected, the *Session Diffs* window is displayed and administrators must resolve the conflict by merging or discarding configuration changes before the session can be approved.

**3.** Merge the changes through one of the following methods: **a.** Click *Merge All* to attempt to merge all configuration changes. **b.** Select the *Merge* option next to each individual configuration change you want to attempt to merge. Configuration blocks are identified as one of the following:

- *Merged* (green background): The configuration is merged successfully.

- *Merge Conflict* (red background): The configuration is in conflict and cannot be merged.

- *Not Merged* (gray background): The configuration has not been merged. **4.** Click *Continue to Fix Conflict*.

- FortiManager will copy the latest database along with the session's successfully merged changes, and opens the session for editing.

- All configurations labeled *Merge Conflict* or *Not Merged* and are permanently removed. **5.** Continue to edit the session and resubmit the session for approval as needed.

### Example: Resolving a session conflict

**1.** *admin1* creates a new session named *Session3*, and makes the following changes: **a.** Edits an existing policy named *policy1* and changes the *Incoming Interface* from *any* to *port1*. **b.** Creates a new policy called *policy3*. **2.** admin2 creates *Session4* and deletes *policy1*.

<!-- page 1326 -->

**3.** Both users save and submit their sessions.

**4.** First, admin2 approves Session4 which causes the removal of policy1 from the ADOM. **5.** Next, admin1 attempts to approve Session3, but because Session3 modifies policy1 which was already removed with the approval of Session4, a conflict is identified. **6.** admin1 clicks *Merge All* to attempt to merge all of the changes made in Session3 with the latest configuration database.

- Changes to policy3 are identified as *Merged* (green background) because there is no conflict when adding a new policy.

- Changes to policy1 are identified as *Merge Conflict* (red background) because policy1 no longer exists.

**7.** admin1 clicks *Continue to Fix Conflict* to copy the latest configuration database, including the configuration after Session4 was approved and all of Session3's merged (non-conflicting) changes, and the session is reopened for editing. All unmerged changes are permanently removed. **8.** admin1 can now make additional changes, resubmit, and approve Session3.

<!-- page 1327 -->

### Viewing the session list

To view the session list, select the *Workflow Session* dropdown and choose *All Sessions*. Different options will be available depending on the various states of the sessions (in progress, approved, etc.).

The following options are available:

| **Create New** | Select to create a new workflow session. This option is not available when a session has been saved or is already in progress. |
|---|---|
| **Open** | Continue an in progress session. |
| **View Diff** | View the changes that were made prior to approving or rejecting the session. Select *Details* to view specific changes within a policy package. |
| **Approve** | Approve the selected session. Enter comments in the *Approve Session* dialog box as required. See Approving or rejecting a session on page 1323. |
| **Reject** | Reject the selected session. Enter comments in the *Reject Session* dialog box as required. A rejected session must be repaired before the next session in the list can be approved. See Approving or rejecting a session on page 1323. |
| **Repair** | Repair the selected rejected session. A new session will be created and added to the top of the session list with the changes from the rejected session so they can be repaired as needed. See Repairing a rejected session on page 1324. |
| **Discard** | Discard the selected session. If a session is discarded, all later sessions are also discarded. |
| **Edit Session Info** | Select to edit the session name and apply comments. |
| **View Logs** | View the activity logs for a session. For example, when the session was started, submitted, discarded, rejected, rebased, or approved. |

The session list table includes the following information for each session:

| **ID** | A unique number to identify the session. |
|---|---|

<!-- page 1328 -->

| **Session Name** | The user-defined name to identify the session. |
|---|---|
| **Current Status** | The status of the session: waiting for approval, approved, rejected, repaired, or in progress. |
| **Created By** | The administrator who created the session. |
| **Date Submitted** | The date and time the session was submitted for approval. |
| **Approval Status** | The number of approval groups that have approved the session out of the number of groups that have to approve the session. Hover the cursor over the table cell to view the group members. |
| **Comments** | The comments for the session. All the comments are shown on the right of the dialog box for the selected session. Session approvers can also add comments to the selected session without having to approve or reject the session. Comments can also be added by editing the session info. |

## Per-admin mode

Per-admin mode allows administrators to stage changes to the ADOM database, including policy and objects, within a private session that is unique to the administrator. Once an administrator has completed staging their changes, they can synchronize them with the ADOM database to apply their changes to the ADOM.

Per-admin mode only applies to changes that affect the ADOM database. Changes to the device database are handled as per normal FortiManager operation.

**When per-admin mode is enabled:**

- Administrators can stage changes that affect the ADOM database within their own private session. Sessions only apply to modifications of the ADOM database. Other changes, including changes to the device database, are not controlled by the session. For example, administrators cannot create, edit, or delete policies or templates without starting a session, but they can create, edit, and delete devices in the *Device Manager*.

- Administrators can only have one active session per ADOM.

- Changes made within a per-admin session are not synchronized to the ADOM database automatically, and are only visible to the administrator who created the session until they manually synchronize the changes to the ADOM database.

- Sessions are preserved automatically until they are synchronized to the ADOM database or discarded. An administrator's session is carried over when they log out.

- Before synchronizing their changes, administrators can validate their changes to check for conflicts.

- When the ADOM database has been modified by another administrator:

- *For administrators without an active session*: The changes are automatically synchronized.

- *For administrators with an active session*: A warning is displayed in the *Per-Admin Mode* banner. The administrator can view a diff of changes committed by the other administrator and synchronize the changes to their active session.

**This section includes the following topics:**

- Managing per-admin sessions on page 1329

- Committing per-admin sessions on page 1331

<!-- page 1329 -->

- Synchronizing per-admin sessions with ADOM database changes on page 1332

- Resolving per-admin session conflicts on page 1333

- Installing changes in per-admin mode on page 1334

### Managing per-admin sessions

Administrators must start a session in order to make changes that affect the ADOM database in an ADOM.

This includes managing policies, objects, templates, scripts, and more.

Sessions are only visible to the administrator that created them and are created per-ADOM. You can only have one active session in an ADOM at a time.

When an administrator is ready to apply their changes, they can commit the session to the ADOM database. Before committing, administrators can view a diff of the session changes and analyze all modifications against the synchronized database. They can also validate the session against the synchronized database to identify conflicts before committing.

Administrators can also permanently discard in-progress sessions.

### Starting a per-admin session

**To start a session:**

**1.** In the FortiManager toolbar, select the *Per-Admin Mode* dropdown. **2.** Click *Start Session*.

A notification appears confirming that the session was started. Once the session has been started, options for creating, editing, and deleting policies, objects, and configurations that affect the ADOM database will be available in the GUI.

### Viewing a per-admin session's changes

**To view your session's changes:**

**1.** In the FortiManager toolbar, select the *Per-Admin Mode* dropdown. **2.** Click *View My Changes*. The *My Changes* dialog opens and displayed the changes generated during the current per-admin session.

<!-- page 1330 -->

### Validating a per-admin session's changes

**To validate your session's changes:**

**1.** In the FortiManager toolbar, select the *Per-Admin Mode* dropdown. **2.** Click *View My Changes*. **3.** Click *Validate Changes*. The changes made within your session will be validated to determine if there are any conflicts, and a message indicating the verification status is displayed.

<!-- page 1331 -->

### Discarding a per-admin session's changes

**To discard session changes:**

**1.** In the FortiManager toolbar, select the *Per-Admin Mode* dropdown. **2.** Click *Discard Session Changes*. The *Discard Sessions Changes* dialog opens where you can review the changes made within this session.

**3.** Click *Discard Session Changes*. Changes from this session are permanently removed. This action cannot be undone.

### Committing per-admin sessions

After you complete your changes in a per-admin session, you can commit them to the ADOM database. Committing a session applies the changes made during that session to the ADOM database, making them available to other administrators in the ADOM and prepares them for installation on managed devices.

Changes made in a per-admin session remain visible only to the administrator who made them until the session is committed to the ADOM database.

If other administrators commit changes to the ADOM's database while you have an in-progress per-admin session, those changes are not automatically reflected in your session. To see the latest ADOM database changes, you must synchronize your session. This behavior helps prevent conflicts when multiple administrators are working with the same objects or policies.

**To commit your changes:**

**1.** In the FortiManager toolbar, select the *Per-Admin Mode* dropdown. **2.** Click *Commit to ADOM DB*. The *Commit Changes to ADOM Database* dialog opens where you can review the changes made within this session.

<!-- page 1332 -->

**3.** Click *Commit to ADOM DB*. A message indicating that the changes from this session have been applied to the ADOM database is displayed, and the session is ended.

### Synchronizing per-admin sessions with ADOM database changes

When an administrator has an active session with in-progress changes and another administrator commits changes to the ADOM database, those changes are not automatically synchronized.

The next time the administrator navigates to the ADOM, the *Sync Session with Latest Changes* dialog is displayed. This dialog warns that the ADOM database has been modified by another administrator and provides the option to synchronize the current session with the latest committed changes. The dialog also displays a diff of the changes that other administrators have committed to the ADOM database.

If the administrator does not have any in-progress changes, the committed changes are synchronized automatically.

**To synchronize your session with the latest changes:**

**1.** Navigate the ADOM with pending changes to synchronize. The *Sync Session with Latest Changes* dialog is immediately displayed.

If this dialog is closed, it can be reopened by clicking the warning icon that appears next to the *Per-Admin Mode* dropdown.

**2.** Expand the *Diff changes committed by other administrator(s) to the ADOM database* menu to view the diff of the committed changes.

<!-- page 1333 -->

You can see information about each committed session to be synchronized, including the administrators name, the time the changes were committed, and the session name displayed in a row. Selecting one row filters the diff to only show the changes from the selected session.

**3.** Click *Sync Changes*. A message is displayed that the *Session was successfully synced*.

### Resolving per-admin session conflicts

Administrators can commit their changes without first synchronizing their session with changes made by other administrators. However, the system automatically attempts to synchronize the session before completing the commit. If conflicts are detected between the session's changes and changes that have already been committed, the commit fails.

For example, if an administrator modifies a policy that was deleted in another administrator's committed session, the commit fails, and a message prompts the administrator to synchronize their session with the latest ADOM database changes before continuing. When a conflict is detected during synchronization, a dialog box appears and gives administrators the option to merge their changes.

**To resolve session conflicts:**

**1.** Sync your session with the latest changes. A *Resolve Session Conflicts* dialog is displayed which shows the conflicting changes. **2.** Mouse over each highlighted change to see the current merge status and merge options for that change.

<!-- page 1334 -->

**3.** Optionally, you can click *Merge All* to attempt to merge all present conflicts. If a change cannot be merged, it will be highlighted in red with the status *Merge Conflict*. **4.** Click *Continue with Merged Changes* to finalize the merge process.

All unmerged changes are permanently discarded from your session when completing the merge process.

### Installing changes in per-admin mode

You can use the *Install Wizard* to install your changes to the real FortiGate devices.

When performing installations while per-admin mode is enabled:

- Changes made to the ADOM database will only be included when the session has been committed.

- Changes to the device database are handled as per normal FortiManager operation and are not affected by the commit status of a session.

When *Per-Admin* mode is enabled, the following installation options are available in the *Install Wizard*:

| **Installation Option** | **Description** | **Database Installed** |
|---|---|---|
| **Install Policy Packages,** **Device Settings** **& Templates** | Install selected policy packages. Any device specific settings and templates for devices associated with the packages are also installed. | ADOM database and device Database |
| **Install Device Settings** **& Templates only** | Install only device settings and templates for the selected devices. Policy and object changes are not updated from the last install. | Device database only |
| **Install Policy Packages** **only** | Install the selected policy packages. Device specific settings and templates are not installed. | ADOM database only |

<!-- page 1335 -->

These installation options allow administrators to control which database is installed on the target FortiGate devices: the ADOM database, the device database, or both databases. This helps prevent administrators from inadvertently installing changes made by other administrators.

For example:

- If user-1 and user-2 both make changes to the ADOM database, each administrator can install their own changes independently by selecting the specific policy packages to install. Users can use the *Install Policy* *Packages Only* installation option to ensure that no device database changes are pushed during installation.

Users can specify the policy package(s) to install using one of the following methods:

- Click *Install Wizard* in the toolbar. By default, all modified policy packages in the ADOM are selected.

- Right-click a policy package in the tree menu and select *Install Wizard*. By default, only the selected policy package is included.

- If user-1 makes changes to the device database and user-2 makes changes to the ADOM database, each administrator can install their changes independently by using the *Install Device Settings & Templates Only* and *Install Policy Packages Only* installation options, respectively.

- If user-1 and user-2 both make changes to the device database, the installation includes all device database changes made to the selected device.
