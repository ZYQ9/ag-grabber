---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Administrators"
title: "Workspace"
pages: [1165, 1186]
---

# Workspace

<!-- page 1165 -->

Workspace mode enables locking ADOMs, devices, or policy packages so that an administrator can prevent other administrators from making changes to the elements that they are working in.

In workspace mode, ADOMs, or individual devices or policy packages must be locked before policy, object, or device changes can be made. Multiple administrators can lock devices and policy packages within a single, unlocked ADOM at the same time. When an individual device or policy package is locked, other administrators can only lock the ADOM that contains the locked device or policy package by disconnecting the administrator that locked it.

In workflow mode, only the entire ADOM can be locked. The ADOM must be locked before changes can be made, and a workflow session must be started before policy changes can be made. See Workflow mode on page 1175.

In both modes, the ADOM must be locked before changes can be made in AP Manager, FortiClient Manager, VPN Manager, and FortiSwitch Manager, and some settings in System Settings.

Workspace mode can be applied per ADOM or on all ADOMS. See Enable workspace mode on page 1166.

**To enable or disable workspace in the GUI:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click an ADOM or device. The *Edit ADOM* page is displayed. **3.** In the *Workspace Mode* area, click *Disable*, *Workspace*, or *Workflow*.

**4.** Click *OK*. Your session ends, and the FortiManager login screen is displayed.

<!-- page 1166 -->

**To enable or disable workspace in the CLI:**

**1.** In the *CLI Console* enter the following CLI commands:

```
config system global
   set workspace-mode {workflow | normal | disable}
end
```

A green padlock icon indicates that the current administrator locked the element. A red padlock icon indicates that another administrator locked the element.

## Workspace mode

Workspace mode is used to control the creation, configuration, and installation of devices, policies, and objects. It helps to ensure that only one administrator can make changes to an element at one time.

When workspace mode is enabled, individual devices and policy packages can be locked, as well as entire ADOMs. When an individual device or policy package is locked, other administrators can only lock the ADOM that contains the locked device or policy package by disconnecting the administrator that locked it and thus breaking the lock.

Devices and policy packages can only be added if the entire ADOM is locked.

Individual devices cannot be locked if ADOMs are in advanced mode (ADOM device modes on page 1065).

The entire ADOM must be locked to create a script, but the script can be run directly on a device when only the device is locked. See Run a script on page 256.

### Enable workspace mode

Workspace mode can be enabled per ADOM or in all ADOMs.

After changing the workspace mode, your session will end, and you will be required to log back into the FortiManager.

<!-- page 1167 -->

**To enable workspace mode on all ADOMs in the GUI:**

**1.** Go to *System Settings > Advanced > Workspace*. **2.** Click *Workspace (ALL ADOMS)*.

**3.** Click *Apply*. Your session ends, and the FortiManager login screen is displayed.

**To enable workspace mode on all ADOMs in the CLI:**

```
config system global
   set workspace-mode normal
end
```

When workspace mode is enabled, *Device Manager* and *Policy & Objects* are read-only. You must lock the ADOM, a device, or a policy package before you can make any changes.

**To enable workspace mode per ADOM in the GUI:**

**1.** Ensure ADOMs are enabled. **2.** Go to *System Settings > Advanced > Workspace*.

<!-- page 1168 -->

**3.** Click *Workspace (Per-ADOM)*. The Per-ADOM setting is enabled.

**4.** Click *Apply*. Your session ends, and the FortiManager login screen is displayed. **5.** Log in to FortiManager, and go to *System Settings > ADOMs*. Ensure you are in the correct ADOM. **6.** Double-click an ADOM, or right-click the ADOM and select *Edit*. The *Edit ADOM* page is displayed. **7.** In the *Workspace Mode* area, click *Workspace*.

**8.** Click *OK*. Your session ends, and the FortiManager login screen is displayed.

**To enable Per-ADOM mode in the CLI:**

```
config system global
   set workspace-mode per-adom
end
```

After the Per-ADOM setting is enabled, you can update the workspace setting in the GUI.

<!-- page 1169 -->

### Locking an ADOM

If workspace is enabled, you must lock an ADOM prior to making changes in Policy & Objects, AP Manager, VPN Manager, FortiSwitch Manager, and Extender Manager, as well as performing any device-level changes to a device, such as upgrading firmware for a device.

When using the FortiManager API, the ADOM does not need to be locked in order to perform device-level changes.

Policy packages, policies, objects, policy blocks, and devices can be individually locked. See:

- Locking a policy package on page 1171

- Lock an individual policy on page 1172

- Lock an individual object on page 1173

- Locking an individual Policy Block on page 1173

- Locking a device on page 1170

In the GUI, the padlock icon shown next to the ADOM name on the banner and in the *All ADOMs* list will turn green when you lock an ADOM. If it is red, it means that another administrator has locked the ADOM.

When an ADOM is locked, other administrators are unable to make changes in that ADOM until you either unlock the ADOM, or log out of the FortiManager. Optionally, ADOM lock override can be enabled, allowing an administrator to unlock an ADOM that has been locked by another administrator and discard all of their unsaved changes.

**To lock the ADOM you are in:**

**1.** Ensure you are in the ADOM that will be locked. **2.** Click *Lock* in the banner, next to the ADOM name. The padlock icon changes to a locked state, and the ADOM is locked.

**To lock an ADOM from System Settings:**

**1.** Go to *System Settings > ADOMs*. **2.** Right-click on the ADOM and select *Lock*, or select the ADOM then click *Lock* in the toolbar. You do not need to be in that ADOM to lock it. The padlock icon next to the ADOM's name changes to a locked state, and the ADOM is locked.

Locking an ADOM automatically removes locks on devices and policy packages that you have locked within that ADOM. If you have unsaved changes, a confirmation dialog box will give you the option to save or discard them.

<!-- page 1170 -->

**To unlock the ADOM you are in:**

**1.** Ensure you are in the locked ADOM. **2.** Ensure that you have saved any changes by clicking *Save* in the toolbar. **3.** Click *Unlock* in the banner, next to the ADOM name. Only the administrator who locked the ADOM can unlock it. If you have not saved your changes, a confirmation dialog box will give you the option to save or discard your changes. The padlock icon changes to an unlocked state, and the ADOM is unlocked.

**To unlock an ADOM from System Settings:**

**1.** Go to *System Settings > ADOMs*. **2.** Right-click on the locked ADOM and select *unlock*, or select the ADOM then click *Unlock* in the toolbar. You do not need to be in that ADOM to unlock it, but you must be the administrator that locked it. If you have not saved your changes, a confirmation dialog box will give you the option to save or discard your changes. The padlock icon next to the ADOM's name changes to a locked state, and the ADOM is unlocked.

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

<!-- page 1171 -->

Individual devices cannot be locked if ADOMs are in advanced mode (ADOM device modes on page 1065).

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

<!-- page 1172 -->

All policy packages are unlocked when you log out of the FortiManager. If you have unsaved changes, a confirmation dialog box will give you the option to save or discard them.

### Lock an individual policy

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

<!-- page 1173 -->

A green padlock icon next to the sequence number of the policy indicates that the current administrator locked the policy. A red padlock icon indicates that another administrator locked the policy.

**Sequence lock:**

If you add two or more policies, a sequence lock appears at the top. The sequence lock ensures that the order of the policies is managed by one administrator at any given time, other administrators see a red padlock icon at the top.

Once you save your changes, the sequence lock disappears allowing other administrators to change the order of the policies.

If an administrator sets up a sequence lock, other administrators can neither create a new policy nor insert a policy. They can however, edit an existing policy.

### Lock an individual object

In Workspace mode, when you lock an ADOM, all objects in that ADOM are locked, and other administrators are prevented from modifying any objects within the ADOM.

You can alternatively lock individual objects so that others remain available for other administrators to modify. To lock an individual object, you must first lock a policy package or individual policy (if per-policy lock is enabled). Once the policy package or policy is locked, you can proceed to lock and modify individual objects in the ADOM.

When editing a policy package or policy, you do not need to lock an individual object before editing it, but doing so will prevent any potential conflicts that may occur if another administrator chooses to edit the same object at the same time.

**To lock an individual object in Workspace mode:**

**1.** Lock a Policy Package or individual Policy. See Locking a policy package on page 1171 and Lock an individual policy on page 1172 **2.** Go to *Policy & Objects* and locate the object you want to modify. **3.** Right-click on the object in the table, and select *Lock*. The object is now locked. Other administrators will see a red lock icon next to the object indicating that it cannot be edited. **4.** Complete and save your changes to the object. **5.** Right-click on the object in the table, and select *Unlock*.

## Locking an individual Policy Block

In Workspace mode, administrators can lock an individual Policy Blocks in order to perform create, edit, or delete operations. This allows the administrator to perform these operations in Workspace Mode without

<!-- page 1174 -->

needing to lock the entire ADOM.

**To lock a Policy Bock in Workspace mode:**

**1.** When Workspace Mode is enabled, right-click on a Policy Block, and click *Lock*. **2.** When a Policy Block is locked, the *Save* button is highlighted after changes have been made to the Policy Block. **3.** Click *Save* to save your changes.

**4.** After editing a Policy Block, you can lock the ADOM or an individual Policy Package and then insert the Policy Block into it.

- If the Policy Block is inserted into a Policy Package, the same user can't lock the Policy Package and the Policy Block at the same time.

<!-- page 1175 -->

For example, the Policy Block "Policy-Block" is inserted into the package "default". The administrator can only lock either "Policy-Block" or "default". If they attempt to lock both, they will get the error: "Lock conflict with other types of locks".

## Workflow mode

Workflow mode is used to control the creation, configuration, and installation of policies and objects. It helps to ensure all changes are reviewed and approved before they are applied.

<!-- page 1176 -->

When workflow mode is enabled, the ADOM must be locked and a session must be started before policy or object changes can be made in an ADOM. Workflow approvals must be configured for an ADOM before any sessions can be started in it.

Once the required changes have been made, the session can either be discarded and the changes deleted, or it can be submitted for approval. The session can also be saved and continued later, but no new sessions can be created until the saved session has been submitted or discarded.

When a session is submitted for approval, email messages are sent to the approvers, who can then approve or reject the changes directly from the email message. Sessions can also be approved or rejected by the approvers from within the ADOM itself.

Sessions must be approved in the order they were created.

If one approver from each approval group approves the changes, then another email message is sent, and the changes are implemented. If any of the approvers reject the changes, then the session can be repaired and resubmitted as a new session, or discarded. When a session is discarded, all later sessions are also discarded. After multiple sessions have been approved, a previous session can be reverted to, undoing all the later sessions.

The changes made in a session can be viewed at any time from the session list in the ADOM by selecting *View* *Diff*. The ADOM does not have to be locked to view the differences.

### Enable workflow mode

Workflow mode can be enabled per ADOM or in all ADOMs at the same time.

After changing the workspace mode, your session will end, and you will be required to log back in to the FortiManager.

**To enable workflow mode on all ADOMs in the GUI:**

**1.** Go to *System Settings > Advanced > Workspace*. **2.** Click *Workflow (ALL ADOMS)*. **3.** Create the workflow approvals. **a.** Click Create New. **b.** Click the *ADOM* dropdown, and select an ADOM. **c.** Click the *Approval Group # 1* dropdown, select the users who will approve changes. **d.** (Optional) Click the add (*+*) button to add another approval group. **e.** In the *Send an Email Notification to* field, select the user who will receive the email notification. **f.** (Optional) from the *Mail Server* dropdown, select the mail server. **g.** Click *OK*. **4.** Click *Apply*. Your session ends, and the FortiManager login screen is displayed.

<!-- page 1177 -->

**To enable workflow mode per-ADOM in the GUI:**

**1.** Enable Per-ADOM mode. **a.** Go to *System Settings > Advanced > Workspace*. **b.** Click *Workspace (Per-ADOM)*. **c.** Click *Apply*.Your session ends, and the FortiManager login screen is displayed. **2.** Log in to FortiManager, and go to *System Settings > ADOMs*. **3.** Double-click an ADOM, or right-click the ADOM and select *Edit*. The *Edit ADOM* page is displayed. **4.** In the *Workspace Mode* area, click *Workflow*. **5.** In the *Approval Group* field, select the users who will approve changes. **6.** (Optional) Click the add (*+*) button to add another approval group. **7.** In the *Send an Email Notification to* field, select the user who will receive the email notification.

**8.** (Optional) from the *Mail Server* dropdown, select the mail server. **9.** Click *OK*. Your session ends, and the FortiManager login screen is displayed.

When workflow mode is enabled, *Device Manager* and *Policy & Objects* become read-only. You must lock the ADOM to create a new workflow session.

**To disable workflow mode in all ADOMs in the GUI:**

**1.** Go to *System Settings > Advanced > Workspace*. **2.** Click *Disable*.

**To enable per-ADOM mode in the CLI:**

```
config system global
   set workspace-mode per-adom
end
```

<!-- page 1178 -->
Once `per-adom` is enabled, you can configure the workflow setting in the GUI.

**To enable workflow mode in all ADOMs in the CLI:**

```
config system global
   set workspace-mode workflow
end
```

When `workspace-mode` is `workflow`, *Device Manager* and *Policy & Objects* are read-only. You must lock the ADOM to create a new workflow session.

### Workflow approval

Workflow approval matrices specify which users must approve or reject policy changes for each ADOM.

Up to eight approval groups can be added to an approval matrix. One user from each approval group must approve the changes before they are accepted. An approval email will automatically be sent to each member of each approval group when a change request is made.

Email notifications are automatically sent to each approver, as well as other administrators as required. A mail server must be configured, see Mail Server on page 1103, and each administrator must have a contact email address configured, see Managing administrator accounts on page 1119.

This menu is only available when `workspace-mode` is set to `workflow`.

**To create a new approval matrix:**

**1.** Go to *System Settings > Advanced > Workspace* and ensure *Mode* is set to *Workflow (ALL ADOMs)*. **2.** Click *Create New*.

**3.** Configure the following settings:

| **ADOM** | Select the ADOM from the dropdown list. |
|---|---|
| **Approval Group** | Select to add approvers to the approval group. Select the add icon to create a new approval group. Select the delete icon to remove an approval group. |
|  | At least one approver from each group must approve the change for it to be adopted. |
| **Send an Email Notification** **to** | Select to add administrators to send email notifications to. The administrator must have a valid email address. See Creating administrators on page 1121. |
| **Mail Server** | Select the mail server from the dropdown list. A mail server must already be configured. See Mail Server on page 1103. |

<!-- page 1179 -->

**4.** Click *OK* to create the approval matrix.

## Workflow sessions

Administrators use workflow sessions to make changes to policies and objects. The session is then submitted for review and approval or rejection by the administrators defined in the ADOMs workflow approval matrix.

Administrators with the appropriate permissions will be able to approve or reject any pending requests. When viewing the session list, they can choose any pending sessions, and click the approve or reject buttons. They can also add a comment to the response. A notification will then be sent to the administrator that submitted the session and all of the approvers.

You cannot prevent administrators from approving their own workflow sessions.

If the session was approved, no further action is required. If the session was rejected, the administrator will need to either repair or discard the session.

The Global Database ADOM includes the *Assignment* option, for assigning the global policy package to an ADOM. Assignments can only be created and edited when a session is in progress. After a global database session is approved, the policy package can be assigned to the configured ADOM. A new session will be created on the assigned ADOM and automatically submitted; it must be approved for the changes to take effect.

A session can be discarded at any time before it is approved.

After multiple sessions have been submitted or approved, a previously approved session can be reverted to, undoing all the later sessions. This creates a new session at the top of the session list that is automatically submitted for approval.

A workflow approval matrix must be configure for the ADOM to which the session applies before a workflow session can be started. See Workflow approval on page 1178.

<!-- page 1180 -->

### Starting a workflow session

A workflow session must be started before changes can be made to the policies and objects. A session can be saved and continued at a later time, discarded, or submitted for approval.

While a session is in progress, devices cannot be added or installed.

**To start a workflow session:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** Click *Lock* in the banner. The padlock icon changes to a locked state and the ADOM is locked. **4.** From the *Sessions* menu, select *Session List*. The *Session List* dialog box opens; see The session list on page 1184. **5.** Click *Create New Session*.

**6.** Enter a name for session, add a comment describing the session, then click *OK* to start the session. You can now make the required changes to the policy packages and objects. See Policy & Objects on page 379.

### Saved sessions

A session can be saved and continued later.

A new session cannot be started until the in-progress or saved session has either been submitted for approval or discarded.

**To save your session:**

While currently working in a session, click *Save* in the toolbar. After saving the session, the ADOM will remain locked, and you can continue to edit it.

**To continue a saved session:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and lock the ADOM. **3.** Go to *Sessions > Session List*. The *Session List* dialog box opens.

<!-- page 1181 -->

**4.** Click *Continue Session In Progress* to continue the session.

### View session diff

A session diff can be viewed prior to submitting the session for approval.

**To view the session diff:**

**1.** While currently working in a session, ensure that the session has been saved. See Saved sessions on page 1180. **2.** Click *Sessions > View Diff*. The *Revisions Diff* dialog box opens.

**3.** Select *Details* to view specific changes within a policy package or the policy objects.

**4.** Select *CLI Diff* to view the specific CLI configuration changes. **5.** Click *Download* to download a CSV file of the changes to your management computer. **6.** Click *Close* to close the dialog box and return to the session.

### Discarding a session

A session can be discarded at any time before it is approved. A session cannot be recovered after it is discarded.

<!-- page 1182 -->

When a session is discarded, all sessions after it in the session list will also be discarded.

**To discard an in-progress session:**

**1.** Select *Session > Discard*. **2.** Enter comments in the *Discard Session* dialog box. **3.** Click *OK*. The changes are deleted and the session is discarded.

**To discard saved, submitted, or rejected sessions:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and lock the ADOM. **3.** Go to *Sessions > Session List*. The *Session List* dialog box opens. **4.** Select the session that is to be discarded, then click *Discard*. **5.** Select *OK* in the *Discard* Session pop-up.

### Submitting a session

When all the required changes have been made, the session can be submitted for approval. A session must be open to be submitted for approval.

When the session is submitted, email messages are sent to all of the approvers and other administrators defined in the approval matrix (see Workflow approval on page 1178), and the ADOM is automatically unlocked.

**To submit a session for approval:**

**1.** Select *Sessions > Submit*. **2.** Enter the following in the *Submit for Approval* dialog box:

| **Comments** | Enter a comment describing the changes that have been made in this session. |
|---|---|
| **Attach configuration** **change details** | Select to attach configuration change details to the email message. |

**3.** Click *OK* to submit the session.

### Approving or rejecting a session

Sessions can be approved or rejected by the members of the approval groups either directly from the email message that is generated when the session is submitted, or from the session list. Sessions must be approved in order they were submitted. A session that has been rejected must be repaired or discarded before the next session can be approved.

When a session is approved or rejected, new email messages are sent out.

<!-- page 1183 -->

**To approve or reject a session from the email message:**

**1.** If the configuration changes HTML file is attached to the email message, open the file to review the changes. **2.** Select *Approve this request* or *Reject this request* to approve or reject the request. You can also Select *Login FortiManager to process this request* to log in to the FortiManager and approve or reject the session from the session list. A web page will open showing the basic information, approval matrix, and session log for the session, highlighting if the session was approved or rejected. A new email message will also be sent containing the same information. **3.** On the last line of the session log on the web page, select *Click here to add comments* to add a comment about why the session was approved or rejected.

**To approve a session from the session list:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and lock the ADOM. **3.** Go to *Sessions > Session List*. The *Session List* dialog box opens; see The session list on page 1184. **4.** Select a session that can be approved from the list. **5.** Optionally, click *View Diff* to view the changes that you are approving. **6.** Click *Approve*. **7.** Enter a comment in the *Approve Session* pop-up, then click *OK* to approve the session.

**To reject a session from the session list:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and lock the ADOM. **3.** Go to *Sessions > Session List*. The *Session List* dialog box opens; see The session list on page 1184. **4.** Select a session that can be rejected from the list. **5.** Optionally, click *View Diff* to view the changes that you are rejecting. **6.** Click *Reject*. **7.** Enter a comment in the *Reject Session* pop-up, then click *OK* to reject the session.

### Repairing a rejected session

When a session is rejected, it can be repaired to correct the problems with it.

**To repair a workflow session:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and lock the ADOM. **3.** Go to *Sessions > Session List*. The *Session List* dialog box opens; see The session list on page 1184. **4.** Select a rejected session, then click *Repair*. A new session is created and started, with the changes from the rejected session, so it can be corrected.

<!-- page 1184 -->

### Reverting a session

A session can be reverted to after other sessions have been submitted or approved. If this session is approved, it will undo all the changes made by later sessions, though those sessions must be approved before the reverting session can be approved. You can still revert to any of those sessions without losing their changes.

When a session is reverted, a new session is created and automatically submitted for approval.

**To revert a session:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects* and lock the ADOM. **3.** Go to *Sessions > Session List*. The *Session List* dialog box opens; see The session list on page 1184. **4.** Select the session, then click *Revert*.

### The session list

To view the session list, In *Policy & Objects*, go to *Sessions > Session List*. Different options will be available depending on the various states of the sessions (in progress, approved, etc.). When an ADOM is unlocked, only the comments and *View Diff* command are available.

The following options and information are available:

| **Approve** | Approve the selected session. Enter comments in the *Approve Session* dialog box as required. See Approving or rejecting a session on page 1182. |
|---|---|
| **Reject** | Reject the selected session. Enter comments in the *Reject Session* dialog box as required. A rejected session must be repaired before the next session in the list can be approved. See Approving or rejecting a session on page 1182. |
| **Discard** | Discard the selected session. If a session is discarded, all later sessions are also discarded. |
| **Repair** | Repair the selected rejected session. A new session will be created and added to the top of the session list with the changes from the rejected session so they can be repaired as needed. See Repairing a rejected session on page 1183. |
| **Revert** | Revert back to the selected session, undoing all the changes made by later sessions. A new session will be created, added to the top of the session list, and automatically submitted for approval. See Reverting a session on page 1184. |
| **View Diff** | View the changes that were made prior to approving or rejecting the session. Select *Details* to view specific changes within a policy package. |
| **ID** | A unique number to identify the session. |
| **Name** | The user-defined name to identify the session. The icon shows the status of the session: waiting for approval, approved, rejected, repaired, or in progress. Hover the cursor over the icon to see a description. |
| **User** | The administrator who created the session. |
| **Date Submitted** | The date and time the session was submitted for approval. |
| **Approved/...** | The number of approval groups that have approved the session out of the number of groups that have to approve the session. Hover the cursor over the table cell to view the group members. |
| **Comments** | The comments for the session. All the comments are shown on the right of the dialog box for the selected session. Session approvers can also add comments to the selected session without having to approve or reject the session. |
| **Create New Session** | Select to create a new workflow session. This option is not available when a session has been saved or is already in progress. |
| **Continue Session in** **Progress** | Select to continue a session that was previously saved or is already in progress. This option is only available when a session is in progress or saved. |
| **Continue Without** **Session** | Select to continue without starting a new session. When a new session is not started, all policy and objects are read-only. |

<!-- page 1185 -->

## Install and unlock setting for Workspace mode

You can optionally configure Workspace mode to include the *Install and Unlock* option when performing an installation.

This setting is helpful for ensuring that ADOMs do not remain locked after the administrator has completed their work.

This setting can only be configured in the CLI after workspace mode has been enabled.

**To enable the install and unlock setting in Workspace mode:**

**1.** In the FortiManager CLI, enter the following commands:

```
config system global
set workspace-unlock-after-install enable
```

<!-- page 1186 -->
**2.** The next time an administrator performs work in a locked ADOM and opens the Install Wizard, they will see the following option included to *Install and Unlock*. When selecting this option, the ADOM will be automatically unlocked once the install is complete.
