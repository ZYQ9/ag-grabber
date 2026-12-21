---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Administrators"
title: "Restricted administrators"
pages: [1265, 1288]
---

# Restricted administrators

<!-- page 1265 -->

Restricted administrator accounts are used to delegate management of Web Filter, IPS, and Application Control profiles, and then install those objects to their assigned ADOM.

Workspace mode is supported for restricted administrators. See Workspace mode for restricted administrators on page 1287.

<!-- page 1266 -->

When a restricted administrators logs in to the FortiManager, they enter the *Restricted Admin Mode*. This mode consists of a simplified GUI where they can make changes to the profiles that they have access to, and then install those changes using the *Install* command in the toolbar, to their designated ADOM.

**To create a restricted administrator:**

**1.** Create an administrator profile with the *Type* set to *Restricted Admin* and the required permissions selected. See Creating administrator profiles on page 1294. **2.** Create a new administrator and select the restricted administrator profile for the *Admin Profile*, then select the specific ADOMs and profiles that the administrator can manage. See Creating administrators on page 1256

Starting in FortiManager 7.0.3, you can select multiple ADOMs with restricted administrator profiles when creating or editing an administrator account.

Restricted administrators can create new custom signatures for Intrusion Prevention and Application Control. See Intrusion prevention restricted administrator on page 1270 and Application control restricted administrator on page 1283.

<!-- page 1267 -->

## Web Filter restricted administrator

Web filtering restricts or controls user access to web resources.

**To create a profile:**

**1.** Log in as a Restricted Administrator. **2.** In the tree menu, select *Web Filter*, and then select a profile category. **3.** In the toolbar, click *Create New*. **4.** Configure the profile settings, and click *OK*.

To clone an existing profile, right-click the profile in the content pane, and select *Clone*.

**To edit a profile:**

**1.** Log in as a Restricted Administrator. **2.** In the tree menu, select *Web Filter*, and then select a profile category. **3.** In the content pane select a profile and take one of the following actions:

- In the toolbar, click *Edit*.

- Right-click the profile, and select *Edit*. **4.** Edit the settings, and click *OK*.

| **Name** | The profile name. |
|---|---|
| **Comment** | Optionally, enter a description of the profile. |
| **Advanced Options** | Configure advanced options, including: |
|  | • *https-replacemsg*: enable/disable • *replacemsg-group*: select a group from the list • *web-filter-activex-log*: enable/disable • *web-filter-command-block-log*: enable/disable • *web-filter-cookie-removal-log*: enable/disable • *web-filter-js-log*: enable/disable • *web-filter-jscript-log*: enable/disable • *web-filter-referer-log*: enable/disable • *web-filter-unknown-log*: enable/disable • *web-filter-vbs-log*: enable/disable • *wisp*: enable/disable • *wisp-algorithm*: *auto-learning*, *primary-secondary*, or *round-robin* |
| **Inspection Mode** | Select *Proxy* or *Flow Based*. |
| **Log all URLs** | Select to log all URLs. |
| **FortiGuard Categories** | Select FortiGuard categories. Right-click on a category to change the action: *Allow*, *Block*, *Warning*, *Monitor*, *Authenticate*, or, if available, *Disable*. Use the filter drop-down menu to filter the categories shown in the table based on the action. |
| **Allow Users to override** **blocked categories** | Select to allow users to override blocked categories. This option is only available if *Inspection Mode* is *Proxy*. |

| **Override Permit** | Select the override permits: *bannedword-override*, *contenttype-check-* *override*, *fortiguard-wf-override*, and *urlfilter-override*. |
|---|---|
| **Groups that can** **override** | Select groups that can override blocked categories. |
| **Profile can switch** **to** | Select profiles that the user can switch to. |
| **Switch applies to** | Select what the switch applies to: *ask*, *browser*, *ip*, *user*, or *user-group*. |
| **Switch Duration** | Select the switch duration, either *ask* or *constant*. |
| **Duration** | Enter the duration of the switch. This option is only available if *Switch Duration* is *constant*. |

| **Enforce 'Safe Search' on** **Google, Yahoo!, Bing, Yandex** | Select to enforce *Safe Search*. This option is only available if *Inspection Mode* is *Proxy*. |
|---|---|
| **Log all search keywords** | Select to log all search keywords. This option is only available if *Inspection Mode* is *Proxy*. |
| **Block Invalid URLs** | Select to block invalid URLs. This option is only available if *Inspection Mode* is *Proxy*. |
| **URL Filter** | Select to enable URL filters. |
|  | Select URL filters from the dropdown list, and/or create and manage filters in the table. |
| **Block malicious URLs** **discovered by FortiSandbox** | Select to block URLs that FortiSandbox deems malicious. |
| **Web Content Filter** | Select to apply web content filters. Click *Add* to add filters to the table. Edit and delete filters as required. |
| **Allow Websites When a** **Rating Error Occurs** | Select to allow access to websites if a rating error occurs. |
| **Rate URLs by Domain and IP** **Address** | Select to rate URLs by both their domain and IP address. |
| **Block HTTP Redirects by** **Rating** | Select to block HTTP redirects based on the site's rating. This option is only available if *Inspection Mode* is *Proxy*. |
| **Rate Images by URL (Blocked** **images will be replaced with** **blanks)** | Select to rate images based on the URL. This option is only available if *Inspection Mode* is *Proxy*. |
| **Restrict Google account** **usage to specific domains** | Select to restrict Google account usage to specific domains. Click *Add* to add the domains to the table. This option is only available if *Inspection Mode* is *Proxy*. |
| **Provide Details for Blocked** **HTTP 4xx and 5xx Errors** | Select to receive details about blocked HTTP errors. This option is only available if *Inspection Mode* is *Proxy*. |
| **HTTP POST Action: Block** | Select to set the HTTP POST action to block. This option is only available if *Inspection Mode* is *Proxy*. |
| **Remove Java Applet Filter** | Select to remove the Java applet filter. This option is only available if *Inspection Mode* is *Proxy*. |
| **Remove ActiveX Filter** | Select to remove the ActiveX filter. This option is only available if *Inspection Mode* is *Proxy*. |
| **Remove Cookie Filter** | Select to remove the cookie filter. This option is only available if *Inspection Mode* is *Proxy*. |

<!-- page 1268 -->

<!-- page 1269 -->

**To view where a profile is being used:**

**1.** Log in as a restricted administrator. **2.** In the tree menu, select *Profiles*. **3.** In the content pane, select a profile from the list, and click *Where Used* in the *More* dropdown menu. The dialog window displays the ADOM and policy package/block where the package is currently being used. **4.** (Optional) Select a policy in the list, and click *View* to display the policy details.

<!-- page 1270 -->

## Intrusion prevention restricted administrator

An Intrusion Prevention System (IPS) can be used to detect and block network-based attacks. In FortiManager, a restricted administrator profile can be created to allow an administrator to configure IPS settings without interfering with FortiManager's networking capabilities and functions.

Restricted administrators can create new profiles and signatures, add signatures and filters to a profile, and define the action (Allow, Monitor, Block, Reset, Default, Quarantine) that will occur for detected signatures. They are also able to view IPS diagnostics, FortiGuard package status, licenses and services, and create IPS templates.

Restricted administrator profiles can be used when migrating from a standalone IPS system to give the IPS administrator granular control over what IPS profiles and signatures to deploy.

Optionally, restricted administrator profiles can be configured with permissions to install changes to managed FortiGate devices. See Installing profiles as a restricted administrator on page 1286.

For firewall administrators, read-write access to IPS related objects can be configured in each administrator profile using the CLI. For more information, see `ips-objects` in Permissions on page 1290.

**To create an IPS restricted administrator:**

**1.** Go to *System Settings > Admin Profiles*, and create an administrator profile with the *Type* set to *Restricted* *Admin* and the permissions set as *Intrusion Prevention*. See Creating administrator profiles on page 1294. **2.** Optionally, toggle *Allow to Install* if you want this administrator to be able to install changes to FortiGate devices.

**3.** Go to *System Settings > Administrators*, and create a new administrator. **4.** Select the restricted IPS profile for the *Admin Profile*, then select the ADOMs and *Intrusion Prevention* profiles that the administrator can manage. See Creating administrators on page 1256. You can select *All ADOMs*, *All ADOMs except specified ones*, or *Specify* to select ADOMs that the restricted admin is able to access. Restricted administrators can only view and install changes to devices included in the specified ADOMs.

<!-- page 1271 -->

For more information about restricted administrator profiles, see Restricted administrators on page 1265.

To configure IPS settings as a restricted administrator, see:

- Intrusion prevention profiles on page 1271

- Intrusion prevention signatures on page 1274

- Intrusion prevention diagnostics on page 1275

- Intrusion prevention hold-time and CVE filtering on page 1276

- Intrusion prevention FortiGuard packages on page 1276

- Intrusion prevention licenses and services on page 1278

- Intrusion prevention templates on page 1279

- Intrusion prevention global headers and footers on page 1281

- IPS administration permissions on page 1282

### Intrusion prevention profiles

Intrusion prevention profiles can be used to manage IPS filters and signatures, block malicious URLs, and configure Botnet C&C scanning.

Profiles can be installed to the FortiGate devices included in ADOMs that are assigned to the restricted administrator account. The administrator can select which devices to install changes to, giving them the ability to test signatures and filters on a subset of devices before installing the changes to all managed devices.

<!-- page 1272 -->

You can see where each profile in the Profile table is being used by enabling *Used* in the *Column Settings*.

Intrusion prevention profiles include the revision history of changes made to the profile. Using the revision history you can compare two previous versions of the profile, and if needed, revert to a previous revision.

**To create a IPS profile:**

**1.** Log in as a restricted administrator. **2.** In the tree menu, select *Intrusion Prevention > Profiles*. **3.** In the toolbar, click *Create New*. **4.** Configure the profile settings, and click *OK*.

| **Name** | The profile name. |
|---|---|
| **Comment** | Optionally, enter a description of the profile. |
| **Block malicious URLs** | Enable this setting to block malicious URLs in the malicious URL database. This feature uses a local malicious URL database to assist in detection of drive-by exploits, such as adware that allows automatic downloading of a malicious file when a page loads without the user's detection. For more information, see the FortiGate Administration Guide. |
| **IPS Signatures and** **Filters** | Click *Create New* and select the *Type* as either *Filter* or *Signature* to add IPS signatures and filters to the table. The table list can be filtered to simplify adding them. You can quickly edit an existing signature or filter by double- clicking it in the list. |

| **Filters** | When creating filters, the following settings are available: *Action (Allow,* *Monitor, Block, Reset, Default, Quarantine)*, *Packet Logging*, *Status*, and *Filter*. Click the edit filter icon to create a new filter. For information on hold-time and CVE filter options, see Intrusion prevention hold-time and CVE filtering on page 1276. |
|---|---|

<!-- page 1273 -->

| **Signatures** | When selecting signatures, the following settings are available: *Action (Allow,* *Monitor, Block, Reset, Default, Quarantine)*, *Packet Logging*, *Status*, *Rate-* *based Setting*, *Exempt IPs*, and *Signatures*. Click *Add Signature* to select a new signature. As a restricted administrator, custom IPS signatures can be created by navigating to *Intrusion Prevention > IPS Signatures* in the tree menu. See Intrusion prevention signatures on page 1274. |
|---|---|

| **Botnet C&C** | Enable Botnet C&C to scan outgoing connections to botnet sites. Botnet C&C can be set to *Block*, *Disable*, or *Monitor*. |
|---|---|
| **Advanced Options** | Enable or disable extended logging. |
| **Revision** | Enter a change note that includes details about the change made to the IPS profile. |
| **Revision History** | View the revision history for this profile. Select *View Diff* in the toolbar to compare two versions in revision history. Select *Revert* in the toolbar to revert to a previous version based on revision history. |

To clone an existing profile, right-click the profile in the content pane, and select *Clone*.

**To edit a IPS profile:**

**1.** Log in as a restricted administrator. **2.** In the tree menu, select *Intrusion Prevention > Profiles*. **3.** In the content pane, select a profile, and take one of the following actions:

- In the toolbar, click *Edit*.

- Right-click the profile, and select *Edit*. **4.** Edit the settings, and click *OK*.

**To view where a profile is being used:**

**1.** Log in as a restricted administrator. **2.** In the tree menu, select *Profiles*. **3.** In the content pane, select a profile from the list, and click *Where Used* in the *More* dropdown menu. The dialog window displays the ADOM and policy package/block where the package is currently being used. **4.** (Optional) Select a policy in the list, and click *View* to display the policy details.

<!-- page 1274 -->

**To revert a profile to a previous version:**

**1.** Log in as a restricted administrator. **2.** In the tree menu, select *Intrusion Prevention > Profiles*. **3.** In the content pane, edit the profile that you want to revert from the list. Past changes made to this profile are listed in a table under *Revision History*. **4.** Select a saved revision from the table and click *Revert*, and click *OK* in the window confirming that you want to revert the profile.

**To view IPS profile usages:**

**1.** Log in as a restricted administrator. **2.** In the tree menu, select *Intrusion Prevention > Profiles*. **3.** In the toolbar, select *More > IPS Profile Usages*. The IPS Profile Usages window displays the status (synced or modified) and timestamps for each IPS sensor installed on managed devices. **4.** When an IPS sensor has been modified, you can click *Show Diff* in the status column to view modifications made to the IPS profile that are not installed to the device.

### Intrusion prevention signatures

As a restricted administrator, you can view and create IPS signatures by going to *Intrusion Prevention* *> IP Signatures* in the FortiManager tree menu.

Configured IPS signatures can be added to an IPS profile and installed to devices.

<!-- page 1275 -->

**To create a custom signatures as a restricted administrator:**

**1.** Log on as a restricted administrator. **2.** Go to *Intrusion Prevention > IPS Signatures*. **3.** Click *Create New*. The *Create New Custom Signature* screen appears.

**4.** Specify the values for the following and click *OK*.

- Name - specify a name for the custom signature.

- Signature - add a custom signature.

- Status - toggle the status to ON.

For additional information on managing IPS signatures and viewing signature details, see Intrusion prevention signatures on page 634 in Policy & Objects.

### Intrusion prevention diagnostics

IPS Diagnostics are available to IPS restricted administrators in *Intrusion Prevention > IPS Diagnostics*. The IPS Diagnostics page displays a list of devices in the ADOM with the following information:

| **Device Name** | The name of the FortiGate device. |
|---|---|
| **CPU% (IPS)** | The CPU used by IPS processes as a percentage for the device. |
| **MEM% (IPS)** | The memory used by IPS processes as a percentage for the device. |
| **Decoder Packets** | The number of transmitted decoder packets. |
| **Session Packets** | The number of transmitted sesion packets. |
| **Protocol Packets** | The number of transmitted protocol packets. |
| **Application Packets** | The number of transmitted application packets. |

<!-- page 1276 -->

### Intrusion prevention hold-time and CVE filtering

IPS signature filter options include hold-time and CVE pattern.

### IPS signature hold-time

If the IPS on hold time is enabled, when FortiGuard pushes an IPS signature update, brand-new or updated signatures aren't immediately enforced. Instead, they're put "on hold" for the configured signature-hold-time (0 up to 21 days, in ##d##h format, per VDOM).

During the hold, the signature runs in *monitor mode*: traffic that matches is logged with msg=*"... (signature is on* *hold)"* but the configured action (block/reset) is not applied. This protects customer from false positives in freshly released signatures and provides visibility for a few days before applying the configured action.

The option *override-signature-hold-by-id* gives administrator an option to override signature on-hold state, as follows:

- When enabled (the default), specific signatures identified by their rule ID can override (bypass) the hold and become fully active immediately, regardless of signature-hold-time set. This is how FortiGuard can push a critical signature, for example, an actively exploited zero-day, and have it enforced right away instead of sitting in monitor mode for 3 days.

- When disabled, the hold time applies uniformly to all new signatures, no exceptions.

See also, Intrusion prevention filtering options on page 632 in Policy & Objects.

### CVE pattern filters

The CVE pattern option allows you to filter IPS signatures based on CVE IDs or with a CVE wildcard, ensuring that any signatures tagged with that CVE are automatically included.

For more information on configuring CVE filters, see Intrusion prevention filtering options on page 632 in Policy & Objects.

### Intrusion prevention FortiGuard packages

Intrusion prevention restricted administrators can view FortiGuard packages at *Intrusion Prevention* *> FortiGuard Package*. IPS restricted administrators can only see IPS packages from FortiGuard.

<!-- page 1277 -->

Each FortiGuard package name includes a link to the package details on the FortiGuard website. Click on a package name to view detailed information about the package, including the changes that happened with the latest versions.

FortiGuard packages can be imported or exported.

**To import a FortiGuard package:**

**1.** As a restricted administrator, go to *Intrusion Prevention > FortiGuard Package*. **2.** Click *Import* in the toolbar. **3.** Drag and drop the file or browse to the location of the file and select it.

<!-- page 1278 -->

**4.** (Optional) Enter the checksum value obtained when exporting the package to verify the file's integrity.

**5.** Click *OK*.

**To export a FortiGuard package:**

**1.** As a restricted administrator, go to *Intrusion Prevention > FortiGuard Package*. **2.** Click *Export* in the toolbar. A dialog appears to confirm the number and size of the objects you have selected to export. **3.** Click *OK*, and the *Export* window appears to confirm the status of the task. **4.** (Optional) Record the checksum value to include when importing this package in order to verify its integrity.

### Intrusion prevention licenses and services

Intrusion prevention restricted administrators can view the *IPS License* and *FortiGuard Service Status* for managed devices at *Intrusion Prevention > License and Services*. You can refresh the information in this pane by right clicking on a list in the table and clicking *Refresh*.

The *Feature Visibility* dropdown in the toolbar includes settings to *Show Pending Device Only* and *Group By* *ADOMs*.

Restricted administrators can push pending updates for managed FortiGate units by selecting the device in the table and clicking *Push Pending*.

The *License and Services* table includes the following information:

<!-- page 1279 -->

| **Device Name** | The FortiGate device's name. |
|---|---|
| **Serial Number** | The FortiGate device's serial number. |
| **Platform** | The FortiGate device's platform type. |
| **firmware_version** | The FortiGate device's firmware version. |
| **IPS License** | The status of the IPS license for the FortiGate device. Valid licenses include a green checkmark icon and display the expiration date of the license. |
| **FortiGuard Service Status** | The status of the FortiGuard service for the FortiGate device. The status includes only IPS related objects. |
| **Last Update Time** | The last updated time. |

### Intrusion prevention templates

IPS administrators can use IPS templates to modify and assign IPS objects to devices. Once a template has been created, it can be assigned to a device or device group in the ADOM.

IPS templates can be created, edited, deleted and cloned.

**To create an IPS template:**

**1.** Log in as an Administrator, and go to *Device Manager > Provisioning Templates > IPS Templates*. Alternatively, if you are using a IPS restricted administrator profile, go to *Intrusion* *Prevention > IPS Templates*. **2.** Click *Create New* to create a new IPS template. The *Create IPS Template* wizard opens. **3.** Enter a name and optional description for the template, and click *OK*. The template is created and you can now edit the IPS template details. **4.** Enable and configure one or more of the following IPS objects: *IPS Global* (global settings), *System IPS* (VDOM-based), and *IPS Settings* (VDOM-based).

When copying the IPS template to a device VDOM, if the target is "root" or "mgmt", only the IPS Global are coppied.

<!-- page 1280 -->

**5.** Optionally, configure the *Override Signature Hold By ID* and *Signature Hold Time* settings. If the IPS on hold time is enabled, when FortiGuard pushes an IPS signature update, brand-new or updated signatures aren't immediately enforced. Instead, they're put "on hold" for the configured signature-hold-time (0 up to 21 days, in ##d##h format, per VDOM). During the hold, the signature runs in *monitor mode*: traffic that matches is logged with msg=*"... (signature* *is on hold)"* but the configured action (block/reset) is not applied. This protects customer from false positives in freshly released signatures and provides visibility for a few days before applying the configured action. The option *override-signature-hold-by-id* gives administrator an option to override signature on-hold state, as follows:

- When enabled (the default), specific signatures identified by their rule ID can override (bypass) the hold and become fully active immediately, regardless of signature-hold-time set. This is how FortiGuard can push a critical signature, for example, an actively exploited zero-day, and have it enforced right away instead of sitting in monitor mode for 3 days.

- When disabled, the hold time applies uniformly to all new signatures, no exceptions. **6.** Click *OK* to save the template.

**To assign a template to a device or group:**

**1.** Log in as an Administrator, and go to *Device Manager > Provisioning Templates > IPS Templates*. Alternatively, if you are using a IPS restricted administrator profile, go to *Intrusion* *Prevention > IPS Templates*. **2.** Select a IPS template from the table, and click *Assign to Device/Group* in the toolbar. **3.** In the *Available Entries* pane, double-click a device to add it to the *Selected Entries* pane, and click *OK*.

<!-- page 1281 -->

### Intrusion prevention global headers and footers

Restricted IPS admins can manage the IPS headers and footers and perform IPS installations in the *Global* *Database* ADOM.

For more information, see Global Database on page 1217 and Header/Footer IPS on page 1219.

**To manage IPS headers and footers in the global ADOM:**

**1.** Sign in to FortiManager as a restricted IPS administrator. **2.** Go to the *Global Database* ADOM. **3.** Go to *Intrusion Prevention > Header/Footer IPS*.

- Restricted administrators can create, modify, and assign global IPS headers and footers from the *Global Database* ADOM.

- When assigning IPS headers and footers, you can select the option to *Automatically Install Used* *IPS Profiles to ADOM Devices*.

<!-- page 1282 -->

### IPS administration permissions

FortiManager includes IPS specific administrator profile permissions that can be used to determine an administrator's ability to view and manage IPS objects and IPS attributes within policies.

The following IPS permissions can be applied to an administrator profile. See Administrator profiles on page 1288.

| **Permission** | **Description** |
|---|---|
| **IPS Objects** `ips-object` | Determines an administrator's ability to view and manage IPS objects. |
| **Policy IPS Attributes** `policy-ips-attrs` | Determines the administrator's ability to manage IPS attributes (IPS and SSL/SSH Inspection) in Policies. |

For more information on configuring administrator profile permissions, see Permissions on page 1290.

### Firewall and IPS administrators with role separation

**To configure firewall and IPS administrators with role separation:**

**1.** Create a new admin profile with *Read Only* permissions for *IPS Objects* and *Edit Policy IPS Attributes*, and assign the admin profile to a firewall administrator. The firewall administrators will have the following permissions for IPS objects and attributes:

- The firewall admin can create and update Policies, but cannot set or change IPS sensors and SSH/SSL inspection profiles in Policies.

- The firewall admin can set and change Profile Groups and apply them to a Policy, but cannot set or change the IPS sensors and SSH/SSL inspection profiles in a Profile Group.

- The firewall admin has Read-only permission for IPS objects. **2.** Create a new restricted IPS administrator using the default *IPSadmin* admin profile. The IPS administrator will have the following permissions for IPS objects and attributes:

- The IPS admin can set and change IPS sensors and SSH/SSL inspection profiles in Policies after the Firewall administrator has created the Policy.

- The IPS admin can set and change IPS sensor and SSH/SSL inspection profiles in Profile Groups after the Firewall administrator has created the Profile Group.

- The IPS admin can create and update IPS sensors and SSH/SSL inspection profiles and their settings within Policies.

- The IPS admin can select individual IPS sensors or SSH/SSL inspection profiles to install to devices.

**To configure a firewall admin profile in the CLI:**

```
config system admin profile
   edit "FirewallAdmin"
      set system-setting read-write
      ...
      ...
      set ips-objects read <------ this is for IPS and SSH/SSL Inspection objects
      ...
      set policy-ips-attrs read <------ this is for IPS and SSH/SSL Inspection attributes setting
            in policy
      next
```

<!-- page 1283 -->
**To view the default IPS admin profile in the CLI:**

```
config sys admin profile
    edit IPSadmin
   show
      config system admin profile
         edit "IPSadmin"
            set type restricted
            set web-filter enable
            set ips-filter enable
            set app-filter enable
            set device-fortiextender none
            set update-incidents none
            set triage-events none
            set run-report none
            set fgt-gui-proxy disable
            set ips-lock none
            set policy-ips-attrs none
         next
      end
```

## Application control restricted administrator

Restricted application control administrators are administrator accounts that are granted permissions only for application control management tasks in FortiManager.

This role helps organizations delegate application control administration while limiting access to unrelated system settings and management functions, supporting the principle of least privilege.

Restricted Application Control Admins can manage application control profiles, templates, and related configurations on FortiManager.

Application control sensors specify what action to take with network traffic generated by a large number of applications.

This section includes the following:

- Application control profiles on page 1283

- Custom signatures for application control on page 1285

- Application control templates for restricted administrators on page 1286

### Application control profiles

**To create a profile:**

**1.** Log in as a Restricted Administrator. **2.** In the tree menu, select *Application Control > Profiles*, and then select a profile category. **3.** In the toolbar, click *Create New*.

<!-- page 1284 -->

**4.** Configure the profile settings, and click *OK*.

To clone an existing profile, right-click the profile in the content pane, and select *Clone*.

**To edit a profile:**

**1.** Log in as a Restricted Administrator. **2.** In the tree menu, select *Application Control*, and then select a profile category. **3.** In the content pane select a profile, and take one of the following actions:

- In the toolbar, click *Edit*.

- Right-click the profile, and select *Edit*. **4.** Edit the settings, and click *OK*.

| **Name** | The profile name. |
|---|---|
| **Comment** | Optionally, enter a description of the profile. |
| **Categories** | Select the action to take for each of the available categories: *Allow*, *Monitor*, *Block*, *Traffic Shaping*, *Quarantine*, or *Reset*. |
| **Application Overrides** | Click *Add Signatures* to add application override signatures to the table. The signatures list can be filtered to simplify adding them. Right-click on a signature to change the action (*Allow*, *Monitor*, *Block*, *Traffic Shaping*, *Quarantine*, or *Reset*). |
| **Filter Overrides** | Click *Add Filter* to add filter overrides to the table. The filters list can be searched and filtered to simplify adding them. Right-click on an override to change the action (*Allow*, *Monitor*, *Block*, *Traffic Shaping*, *Quarantine*, or *Reset*). |
| **Deep Inspection of Cloud** **Applications** | Select to enable deep inspections of cloud applications. |
| **Allow and Log DNS Traffic** | Select to allow and log DNS traffic. |
| **Replacement Messages for** **HTTP-based Applications** | Select to enable replacement messages for HTTP based applications. |
| **Logging of Other** **Applications** | Select to enable the logging of other applications. |
| **Logging of Unknown** **Applications** | Select to enable the logging of unknown applications. |
| **Advanced Options** | Configure advanced options: • p2p-block-list: Select from *bittorent*, *edonkey*, and *skype*. • replacemsg-group: Select an option from the dropdown list. |

<!-- page 1285 -->

**To view where a profile is being used:**

**1.** Log in as a restricted administrator. **2.** In the tree menu, select *Profiles*. **3.** In the content pane, select a profile from the list, and click *Where Used* in the *More* dropdown menu. The dialog window displays the ADOM and policy package/block where the package is currently being used. **4.** (Optional) Select a policy in the list, and click *View* to display the policy details.

### Custom signatures for application control

**To create a custom signature for Application Control:**

**1.** Log on as a Restricted Administrator. **2.** Go to *Application Control > Custom Signatures*. **3.** Click *Create New*. The *Create New Custom Application Signature* screen appears.

<!-- page 1286 -->

**4.** Specify the values for the following and click *OK*.

- **Name**: Specify a name for the custom signature.

- **Signature**: Add a custom signature.

- **Comment**: Toggle the status to ON.

### Application control templates for restricted administrators

Restricted administrators with permissions for *Application Control* can create, edit, and assign *Application* *Control Templates*.

For more information, see Application control templates on page 367.

## Installing profiles as a restricted administrator

Restricted administrators can install the profiles they can access to their designated devices. Administrators can also view where a profile is used.

Restricted administrators must have *Allow to Install* enabled to install a profile. See Creating administrator profiles on page 1294.

**To install a profile:**

Use this option to install a modified profile to specified devices, such as a test environment.

**1.** Log in as a Restricted Administrator. **2.** Select an ADOM.

<!-- page 1287 -->

**3.** In the tree menu, select a profile. **4.** In the content pane, right-click a profile, and select *Install*. The *Select Installation Targets* window opens. **5.** In the *Available Entries* pane, double-click a device to add it to the *Selected Entries* pane. **6.** Click *Install Preview* to view the CLI script that will be installed on the selected devices. Click *Download* to download a copy of the install preview. **7.** Click *Install*. The *Install* window opens and a progress bar appears at the top of the page. **8.** Click *Close*.

**To install IPS profiles:**

**1.** Log in as a Restricted Administrator. **2.** At the top-left side of the page, click *Install Wizard*. **3.** Select the IPS Sensors to be installed, and click *Next*. **4.** In the *Available Entries* pane, double-click a device to add it to the *Selected Entries* pane, and click *Next*. **5.** Click *Install Preview* to view the CLI script that will be installed on the selected devices. Click *Download* to download a copy of the install preview. **6.** Click *Next* to begin installation to the selected device(s). **7.** Click *Close*.

## Workspace mode for restricted administrators

Workspace mode is supported for restricted administrators. For more information on Workspace mode, see Workspace settings on page 1306.

When Workspace mode is enabled on an ADOM (or all ADOMs), a lock icon appears next to the ADOM name for the restricted administrator.

Clicking the lock icon will allow restricted administrators to create, edit, and delete profiles. Once changes have been completed, the administrator can click the unlock icon. Clicking the lock icon as a restricted administrator does not lock the whole ADOM, and IPS, Web Filter, and Application Control objects can still be edited by other local and restricted administrators.

When a local administrator locks an ADOM, the entire ADOM is locked, and restricted administrators will have read-only access permissions to the ADOM until it is unlocked. The lock icon and ADOM name is displayed in red

<!-- page 1288 -->

to indicate the ADOM is locked.

Restricted administrators with read-only access permissions will not see the lock icon when Workspace mode is enabled.

Workflow mode is not supported for restricted administrators. See Workflow mode on page 1318.
