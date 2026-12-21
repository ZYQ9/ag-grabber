---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Device & Groups"
pages: [98, 276]
---

# Device & Groups

<!-- page 98 -->

On the *Device Manager* pane, use the *Device & Group* tree menu to access options for adding devices to FortiManager and authorizing them for management. After the device is managed, you can use the *Device* *& Group* pane to monitor managed devices, install and manage configurations, as well as access the device database for each managed device.

The *Device & Group* pane includes the following options in the banner:

| **Add Device** | Click *Add Device* to display the *Add Device* wizard. With the wizard, you can add an online device, add an offline device, add an HA cluster, and import offline devices from a CSV file. Zero-touch provisioning is supported. See Add devices on page 100. Click the dropdown menu next to *Add Device* in the toolbar to see additional options including *Add FortiAnalyzer* and *Device Blueprint*. See Add FortiAnalyzer or FortiAnalyzer BigData on page 155 or Using device blueprints for model devices on page 120. |
|---|---|

<!-- page 99 -->

|  | You can also add VDOMs to FortiGates. See Adding a VDOM to a managed FortiGate device on page 164. |
|---|---|
| **Device Group** | Click *Device Group* to create groups that you can use to organize managed devices. See Device groups on page 166. |
| **Install Wizard** | Click *Install Wizard* to display the *Install* wizard. With the wizard, you can install policy packages and device settings to managed devices. Alternately, you can install only device settings. See Install wizard on page 199. |

The default view for the *Device Manager > Device & Groups* pane is *Table View*. See Table view on page 167.

Under the banner in *Table View* is a quick status bar for all managed devices. See Using the quick status bar on page 168.

In *Table View*, a tree menu of device groups and devices displays on the left side of the pane. Managed devices are organized into groups. Select a group, such as *Managed FortiGates*, to hide and display the FortiGates in the group. The devices in a group are displayed in the left tree menu and in the content pane:

- In the left tree menu, click a device to display the device database. See Displaying the device database on page 216.

- In the content pane, click a device to use options in the toolbar on *Table View*.

The toolbar for *Table View* contains the following options:

| **Edit** | In the content pane, select a device, and click *Edit* to edit device information. See Editing device information on page 172. |
|---|---|
| **Delete** | In the content pane, select a device, and click *Delete* to remove the device from FortiManager management. |
| **Import Configuration** | In the content pane, select a device, and click *Import Configuration* to start the *Import Device* wizard. See Import Configuration wizard on page 195. |
| **Install** | In the content pane, select a device, and from the *Install menu* menu, select one of the following options: • *Install Wizard* • *Quick Install (Device DB)* • *Re-install Policy* |
| **Table View** | Click the *Table View* menu to choose the view format for managed devices. Choose from the following options: • *Table View* • *Map View* • *Ring View* • *Folder View* |
| **More** | In the content pane, select a device, and from the *More* menu, select one of the following options: • *Configuration* • *Grouping* • *Add VDOM* • *Run Script* |
|  | • *Remote Access* • *Refresh Device* • *Firmware Upgrade* • *Upgrade Status* • *Import/Export* • *Add Multiple Devices* • *Swap Device* • *Enable Auto-link* • *Disable Auto-link* • *Enable SD-WAN Management* • *Disable SD-WAN Management* |
| **Full Screen/Exit Full Screen** | Click to toggle full screen mode for the device table. |
| **Show Charts** | Click the toggle to enable/disable charts in the Devices & Groups pane. Select the dropdown to choose which charts are displayed. |
| **Column Settings** | From the *Column Settings* menu, select what columns to display for *Table* *View*. |

<!-- page 100 -->

You can right-click on a selected managed device to see options in the context menu. The right-click context menu includes the following additional options.

| **Remote Access** | Remotely access the selected FortiGate device. |
|---|---|
| **Policy Package Diff** | View a diff on the policy package for the selected device. |
| **Edit Variable Mapping** | Edit the variable mappings for the selected device. |
| **Fabric Topology** | View the topology for Fabric devices. |
| **Install VM License** | Select to open the Install VM License wizard which includes options to install a BYOL VM license, or install a license from a FortiFlex connector. See Installing VM licenses on managed devices on page 180. |

## Add devices

You must add devices to the *Device Manager* and authorize the devices before you can manage them using FortiManager.

*Central Management* must also be enabled for FortiGate devices to allow FortiManager to manage the device. For more information, see Configuring the FortiGate management address on page 150 and Configuring Central Management in the FortiGate/FortiOS Administration Guide.

<!-- page 101 -->

**Adding a VM device**

By default, FortiManager will not recognize the following VM devices:

- FortiGate-VM

- FortiCarrier-VM

- FortiProxy-VM

- FortiFirewall-VM

- FortiAnalyzer-VM In order to add a VM device to FortiManager, you must first enable management of VM devices. See Enabling management of VM devices on page 128.

**Adding devices using the Add Device wizard**

Use the *Add Device* wizard to add devices to FortiManager using the following methods:

| Add online devices | Use the *Discover Device* option for devices that are currently online and discoverable on your network. • Adding online devices using Discover mode on page 102. • Security Fabric authorization on page 112 • Adding online devices using Discover mode and legacy login on page 114 |
|---|---|
| Add offline model devices | Create offline model devices that auto-link to real devices that come online and connect to FortiManager for zero-touch or low-touch provisioning. • Adding offline model devices on page 115 • Using device blueprints for model devices on page 120 • Import model devices from a CSV file on page 122 • Example: Adding an offline device by serial number on page 125 • Example: Adding an offline device by pre-shared key on page 126 • Example: Adding an offline device with a device template on page 126 See also: • Model devices on page 53 • Zero-touch and low-touch provisioning on page 53 |
| Add a FortiGate HA cluster | Add an online or offline FortiGate HA cluster. • Adding a FortiGate HA cluster on page 129 |
| Add a FortiGate Security Fabric | Add a Security Fabric group. • Adding a Security Fabric group on page 132 |
| Add FortiSASE | Add FortiSASE for central management. • Adding FortiSASE on page 141 |
| Add FortiGate CNF | Add FortiGate CNF for central management. • Adding FortiGate CNF devices on page 145 |
| Add FortiProxy | Add FortiProxy for central management. • FortiProxy ADOMs on page 1191 |

<!-- page 102 -->

**Adding devices using automatic onboarding**

Configure an automatic onboarding rule to allow the automatic onboarding and authorization of FortiGate devices to FortiManager. See Adding FortiGate devices using automatic onboarding on page 133.

**Requesting management from devices**

You can also configure a device to request management by FortiManager. These devices appear on the *Device* *Manager* pane in the unauthorized device list. For example, configuring a FortiGate's central management settings to be managed by FortiManager will cause the FortiGate device to be displayed in the unauthorized device list in FortiManager.

**Authorizing devices**

Once a device has been added to FortiManager, it can be authorized for device management.

- Authorizing devices on page 146

- Hiding unauthorized devices on page 147

- Setting unauthorized device options on page 148

**Importing and exporting device lists**

Using the *Export Device List* option, you can export a large number of devices, device VDOMs, and device groups as JSON format and then import them using *Import Device List*. Device lists can also be exported as CSV and Excel files.

- Importing and exporting device lists on page 148

### Adding online devices using Discover mode

The following steps describe how to add an online device by using the *Add Device* wizard and *Discover* mode.

If FortiGate is running FortiOS 6.4.x and earlier, the wizard automatically switches to the legacy login. See also Adding online devices using Discover mode and legacy login on page 114. For FortiAnalyzer, you cannot use the *Add Device* wizard to add FortiAnalyzer to FortiManager. You must use the *Add FortiAnalyzer* wizard instead. See Add FortiAnalyzer or FortiAnalyzer BigData on page 155.

<!-- page 103 -->

**Adding a VM device**

By default, FortiManager will not recognize the following VM devices:

- FortiGate-VM

- FortiCarrier-VM

- FortiProxy-VM

- FortiFirewall-VM

- FortiAnalyzer-VM In order to add a VM device to FortiManager, you must first enable management of VM devices. See Enabling management of VM devices on page 128.

Use the *Discover* option for devices that are currently online and discoverable on your network. When the wizard completes, the device is added to FortiManager and authorized.

Adding an online device does not result in an immediate connection to the device. Device connection happens only when you successfully synchronize the device.

FortiManager cannot communicate with FortiGate when offline mode is enabled. Enabling offline mode prevents FortiManager from discovering devices.

**To add a device using Discover mode:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups*.

<!-- page 104 -->

**3.** Click *Add Device*. The wizard opens.

**4.** Discover and authorize the device for management by FortiManager: **a.** Select *Discover Device*. **b.** In the box, type the management port IP address for the device, and click *Next*. If you are adding a FortiGate running FortiOS 6.4.x or earlier, the wizard automatically switches to legacy device login where you also type the username and password for the device in the wizard.

<!-- page 105 -->

A login window for the device is displayed. If the login window is not displayed, see Security Fabric authorization on page 112.

**c.** Type the username and password for the device, and click *Login*. An authorization request window for the device is displayed.

<!-- page 106 -->

**d.** Click *Allow*, and then *OK* to authorize management by FortiManager. Authorization proceeds, and the device discovery process is initiated. After the device discovery process completes, the following page of information is displayed.

<!-- page 107 -->

**5.** Configure the following settings, and click *Next*:

| **Name** | Type a unique name for the device. The device name cannot contain spaces or special characters. |
|---|---|
| **Description** | Type a description of the device (optional). |
| **Provisioning Template** | Click the add icon to add provisioning templates to the FortiGate device. System templates can be used to centrally manage certain device-level options from a central location. If required, assign a system template using the dropdown menu. Alternatively, you can configure all settings per-device inside *Device Manager*. For more information, see Provisioning Templates on page 319. |
| **Add to Folder** | Select to add the device to any predefined folders. |
| **Add to Device Group** | Select to add the device to any predefined groups. |
| **Copy Device Dashboard** | Select a device to copy custom device dashboards from (optional). For more information about dashboards in the device database, see Device DB - Dashboard on page 221. |

More information about the device is checked.

After the wizard completes the checks, you are asked to choose whether to import policies and objects for the device now or later.

<!-- page 108 -->

**6.** Click *Import Later* to finish adding the device and close the wizard. If you click *Import Now*, the wizard continues. The next step in the wizard depends on whether you are importing a FortiGate VDOM. If you are importing a FortiGate VDOM, a page is displayed with import options for the VDOM. Select an option, and click *Next*.

If you select *Automatically import one VDOM at a time* or *Automatically Import all VDOMs*, conflict detection for objects will not be performed. If there are conflicting objects between FortiGate and FortiManager, the objects on FortiManager will be overwritten by the objects on FortiGate. For more information, see What to do when an object conflict occurs in the FortiManager Best Practices guide.

If you are not importing a FortiGate VDOM, the following page is displayed.

<!-- page 109 -->

**7.** Set the following options, and click *Next*: **a.** Select *Import Policy Package*. **b.** If you have FortiAP and/or FortiSwitch units connected to the device, select *Import AP Profiles or* *FortiSwitch Templates*. The *Import Device* page is displayed.

<!-- page 110 -->

**8.** Set the following options, then click *Next*: **a.** In the *Policy Selection* section, select *Import All* or *Select Policies to Import*. **b.** In the *Object Selection* section, select *Import only policy dependent objects* or *Import all objects*. **c.** Check the device interface mappings. **d.** Select or clear the *Add mappings for all unused device interfaces* checkbox. The list of objects that will be updated is displayed.

<!-- page 111 -->

**9.** Click *Next*. A detailed summary of the import is shown. Click *Download Import Report* to download a report of the import. The report is only available on this page.

**10.** Click *Finish* to finish adding the device and close the wizard.

<!-- page 112 -->

### Security Fabric authorization

With FortiManager and FortiOS 7.0.0 and later, the *Add Device* wizard and *Discover* mode can use the OAUTH protocol for the authorization step. This topic describes how the authorization step works when the OATH protocol is used. You are not required to use the new authorization method, you can choose to use the legacy login method instead, which does not use the OAUTH protocol.

You can add an online device to FortiManager by using the *Add Device* wizard and *Discover* mode. You type in the IP address of the management port for the FortiGate, and press *Next*. At this stage of the wizard, the following actions occur:

**1.** FortiManager connects to the online FortiGate. **2.** A browser popup window is displayed to let you log in to FortiGate as part of the authorization process:

When FortiManager connects to FortiGate, it retrieves the following settings from FortiOS that define the accessible FQDN or IP address and port for FortiOS:

```
config system global
   set management-ip
   set management-port
```

In FortiOS, you can also view the management IP and management port in the GUI. Go to *Security* *Fabric > Fabric Connectors > Security Fabric Setup*.

FortiManager provides the settings to the browser popup window for connection to FortiGate.

<!-- page 113 -->

If no FortiOS settings are defined, both FortiManager and the browser popup window use the IP address of the management port and the default HTTPS port for connection to FortiGate.

If FortiManager cannot access the management IP and/or default HTTPS port for the FortiGate the wizard fails, and you must specify an accessible management IP on FortiGate before starting the *Add Wizard* again.

In some cases FortiManager can access FortiGate, but the browser popup window cannot. For example, if FortiGate uses NAT, FortiManager can access the internal IP address for FortiGate and establish connection. However the browser popup window cannot access the internal IP address for the FortiGate, and the authentication connection fails. You can workaround this problem by specifying an accessible management IP address and port on FortiOS.

As an alternate to specifying the accessible management IP and port for FortiOS, you can use the legacy login for the *Add Device* wizard with *Discover* mode. If you are adding a FortiGate running FortiOS 6.4.x and earlier, you must use the legacy login. See Adding online devices using Discover mode and legacy login on page 114.

**Topologies that do and do not require management IP address and/or port**

This section includes examples of topologies that don't and do require you to specify an accessible management IP address for FortiOS to enable browser authorization communication:

- Same subnet on page 113

- NAT on page 113

- Non-default port on page 113

**Same subnet**

You are not required to set specify an accessible management IP address for FortiOS when:

- FortiGate is directly connected to FortiManager.

- FortiGate and FortiManager use the same subnet.

- FortiOS is using the default management HTTPS port.

In this scenario, you can use the *Add Device* wizard with the IP address of the management port for the FortiGate, and the browser can access the IP address. Authorization communication proceeds.

**NAT**

When using NAT, the following scenarios require you to specify an accessible management IP address for FortiOS:

- FortiGate is behind NAT with VIP.

- FortiManager and FortiGate are behind NAT in the same network.

In these cases, specify the FortiOS virtual public IP (VIP) as the accessible management IP address. After configuration, FortiManager can retrieve the information to enable authentication communication.

**Non-default port**

The default management HTTPS port for FortiGate is 443. If you are using a custom port, you must specify the custom port used by FortiGate.

For example, when FortiGate uses HTTPS port 8443 instead of 443, you must use the following command on FortiOS to configure the non-default port:

<!-- page 114 -->

```
config system global
   set management-port 8443
```

After configuration, FortiManager can retrieve the information to enable authentication communication.

### Adding online devices using Discover mode and legacy login

For FortiGates running FortiOS 6.4.x and earlier, the *Add device* wizard automatically switches to legacy login.

For FortiGates running FortiOS 7.0.0 and later, you can optionally use the legacy login method. The legacy login method is useful for certain topologies where the browser popup window used by the new authorization method cannot connect to online FortiGate devices.

See also Security Fabric authorization on page 112.

**To use the legacy login:**

**1.** On *Device Manager*, click *Add Device*. The *Add Device* wizard is displayed. **2.** Select *Discover Device*, and then toggle *Use legacy Device Login* to *ON*.

**3.** Set the following options, and click *Next*.

| **IP Address** | Type the IP address of the management port for the device. |
|---|---|
| **User Name** | Type the username for the device. |
| **Password** | Type the password for the device. |

FortiManager connects to FortiGate and authorization proceeds. **4.** Complete the wizard. For details, see Adding online devices using Discover mode on page 102.

<!-- page 115 -->

### Adding offline model devices

The following steps describe how to add a new, offline device by using the *Add Device* wizard and *Add Model* *Device* mode for zero-touch provisioning (ZTP).

To confirm that a device model or firmware version is supported by the FortiManager's current firmware version, run the following CLI command:

```
diagnose dvm supported-platforms list
```

The *Add Model Device* mode is intended for new FortiGate deployments where no pre-existing configuration on the FortiGate must be preserved. The configuration associated with the model device overwrites the configuration of the FortiGate as part of the ZTP process, after FortiManager authorizes the FortiGate and checks the version of the Internet Service database on the FortiGate. See also Model devices on page 53.

You can configure a model device to automatically complete authorization with FortiManager.

When configuring a model device to automatically complete authorization with FortiManager, add the model device to FortiManager by using a pre-shared key. When the device connects to FortiManager, run the `execute central-mgmt register-device` command from the FortiGate console. The device is automatically authorized, and the configuration of the matched model device is applied. For FortiOS 5.4.1 or earlier, you must run the `execute central-mgmt register-device` command.

When adding devices to product-specific ADOMs, you can only add that product type to the ADOM. When adding a non-FortiGate device to the root ADOM, the device will automatically be added to the product-specific ADOM.

### Create a model device

**To add a model device:**

**1.** If ADOMs are enabled, select the ADOM where you want to add the device. **2.** Go to *Device Manager > Device & Groups*.

<!-- page 116 -->

**3.** Click *Add Device*. The *Add Device* wizard displays.

**4.** Click *Add Model Device* and enter the following information:

| **Name** | Type a descriptive name for the device. This name is displayed in the *Device Name* column. Each device must have a unique name; otherwise, the wizard will fail. |
|---|---|
| **Link Device By** | The method by which the model device will be linked to the real device. Model devices can be linked by *Serial Number* or *Pre-Shared Key*. The serial number should be used if it is known. A pre-shared key can be used if the serial number is not known when you add the model device to FortiManager. If using a pre-shared key, the following CLI command needs to be issued from the FortiGate device when it is installed in the field: `execute central-mgmt register-device <fmg-serial-number>` `<preshared-key>` |
| **Serial Number or Pre-** **Shared Key** | Type the device serial number or pre-shared key. This field is mandatory. If using a pre-shared key, each device must have a unique pre-shared key. You can change the pre-shared key after adding the model device. See Editing device information on page 172. |

<!-- page 117 -->

> **Adding a VM device** By default, FortiManager will not recognize the following VM devices: • FortiGate-VM • FortiCarrier-VM • FortiProxy-VM • FortiFirewall-VM • FortiAnalyzer-VM In order to add a VM device to FortiManager, you must first enable management of VM devices. See Enabling management of VM devices on page 128.

> **Adding a VM device** By default, FortiManager will not recognize the following VM devices: • FortiGate-VM • FortiCarrier-VM • FortiProxy-VM • FortiFirewall-VM • FortiAnalyzer-VM In order to add a VM device to FortiManager, you must first enable management of VM devices. See Enabling management of VM devices on page 128.

| **Use Device Blueprint** | Toggle ON to enable the use of device blueprints. When a device blueprint is selected, the following configurations are imported from the blueprint and cannot be specified in the *Add Device* wizard: Enforce Firmware Version, Add to Device Group, Add to Folder, Pre-run CLI Templates, Assign Policy Package, Provisioning Template. See Using device blueprints for model devices on page 120. |
|---|---|
| **Device Model** | Select the device model from the list. If linking by serial number, the serial number must be entered before selecting a device model. |
| **Port Provisioning** | Select the number of ports (1-10) to be provisioned for the FortiGate VM during initialization. This feature uses the `provision_instances_on_vm` script in *Device* *Manager > Provisioning Templates > CLI Templates* to configure the selected number of ports on the device. The script is performed while adding the offline model into the Device Manager. This option is only available for FortiGate-VM device models. |
| **Has Log Disk** | Enable this setting if the FortiManager device being added will include a log disk. |
| **Automatically Link to Real** **Device** | Toggle *ON* to allow the model device to automatically link to the real device. • When enabled, the *Auto-link Status* of the model device will be displayed as *Enabled* in FortiManager's Device Manager. • When disabled, the *Auto-link Status* of the model device will be displayed as *Disabled* in FortiManager's Device Manager. You can edit model devices added to FortiManager to enable or disable the *Automatically Link to Real Device* setting. |
| **Split Switch Ports** | Select to enable splitting virtual switch ports. |

<!-- page 118 -->

|  | This feature uses the `split_hardware_switch_ports_40_80_100` or `split_hardware_switch_ports_60_90` scripts in *Device Manager* *> Provisioning Templates > CLI Templates* to configure splitting virtual switch ports on the selected device. The script is performed while adding the offline model into the Device Manager. This option is only available on select hardware device models including FGT 40F/60F/80E/90E/100E/100F. |
|---|---|
| **Enforce Firmware Version** | Install the selected firmware version on the device. The *Firmware* *Version* shows the firmware that will be upgraded or downgraded on the device. You can select firmware images available on FortiGuard (FortiGuard Images) or the local FortiManager (Local Images). **Multi-step upgrades** By default, device firmware will be upgraded to the enforced version in a single step (for example, 7.4.6 > 7.6.4). Optionally, you can enable multi-step upgrades to allow the FortiGate to upgrade to the target version using multiple steps following the recommended upgrade path (for example, 7.4.6 > 7.6.3 > 7.6.4) with the following CLI commands: `config system global` `set multiple-steps-upgrade-in-autolink enable` `end` |

> **Multi-step upgrades** By default, device firmware will be upgraded to the enforced version in a single step (for example, 7.4.6 > 7.6.4). Optionally, you can enable multi-step upgrades to allow the FortiGate to upgrade to the target version using multiple steps following the recommended upgrade path (for example, 7.4.6 > 7.6.3 > 7.6.4) with the following CLI commands: `config system global` `set multiple-steps-upgrade-in-autolink enable` `end`

| **Firmware Template** | Enable to apply the selected firmware template to the model device. When both *Enforce Firmware Version* and *Firmware Templates* are applied to a model device, the device will first be upgraded to the enforced firmware version during the ZTP process. Once the device is added, the firmware template will be applied to the device and the upgrade will be applied to the firmware template schedule. If the schedule is set to *On Board*, the device will be checked every 10 minutes for firmware mismatch and upgraded according to the template. See Creating firmware templates on page 395. |
|---|---|
| **Let Device Download Image** **from FortiGuard** | When *Enforce Firmware Version* is enabled, you can enable this setting to allow the real FortiGate to download the firmware image directly from FortiGuard after auto-linking to FortiManager. When this option is disabled, the firmware image is first downloaded to FortiManager as a local copy (if not already available) and then distributed from the FortiManager to the FortiGate. |
| **Enforce Device** **Configuration** | Enable to enforce the device configuration. The *Enforce Device Configuration* option allows auto-link to push changes to the FortiGate management interface during ZTP/LTP. When enabled, this option will provision the configuration to the real device, as is. Misconfiguration of the FortiGate management interface may cause the device to not be able to connect to the FortiManager. |
| **Managed by SD-** **WAN Manager** | Enable this setting when onboarding SD-WAN devices, and the device will automatically be added to the SD-WAN Manager. See SD-WAN Devices on page 659. |
| **Add to Device Group** | Select the check box to choose a device group. |
| **Add to Folder** | Select the check box to choose a folder. |
| **Fabric Authorization** **Template** | Enable to add a Fabric Authorization Template to the device blueprint, and then select or create a template from the dropdown menu. See Fabric authorization templates on page 323. |
| **Pre-run CLI Templates** | Select the check box to choose pre-run CLI templates. Pre-run CLI templates are run before provisioning templates. |
| **Assign Policy Package** | Select a policy package from the dropdown to assign a particular policy package to the device. |
| **Provisioning Templates** | Click to display the *Assign Provisioning Templates* dialog box. You can select one or more individual provisioning templates, or you can select a template group. |
| **Certificate Template** | Enable to add a certificate template to the device blueprint, and then select or create a template from the dropdown menu. See Certificate templates on page 358. |
| **Override Profile Value** | Click *Override Profile Value* to display the interface template and override settings. Overrides must be enabled in the interface template before you can override settings. |
| **Metadata Variables** | Edit the metadata variables for the new model device. See ADOM-level metadata variables on page 617. |
| **Copy Device Dashboard** | Select a device to copy custom device dashboards from (optional). For more information about dashboards in the device database, see Device DB - Dashboard on page 221. |

<!-- page 119 -->

**5.** Click *Next*. The device is created in the FortiManager database. **6.** Click *Finish* to exit the wizard. A device added using the *Add Model Device* option has similar dashboard options as a device added using the *Discover* option. As the device is not yet online, some options are not available.

When adding a model device that has been configured with an admin password, you must import the device's existing configuration or set the password in FortiManager before pushing new configuration changes to it for the first time. If the password is not imported or configured in FortiManager, when auto-push occurs, the installation will fail because the admin password in FortiGate devices cannot be unset without knowing the existing password.

<!-- page 120 -->

A configuration file must be associated with the model device to enable FortiManager to automatically install the configuration to the matching device when the device connects to FortiManager and is authorized. FortiManager does not retrieve a configuration file from a real device that matches a model device. Use the *Import Revision* function to associate a configuration file with the model device. See Viewing configuration revision history on page 244.

### FortiManager database update timing

Following the device auto-link process, FortiManager determines if the following databases must be updated when the configuration is pushed to the managed device. Each database is checked individually for updates.

- Internet service database

- IPS database

- Application Signature database

This check is performed based on the following criteria:

- If there is no Internet Service/IPS/Application Signature database used in the Policy Package, there will be no database update performed.

- If the internet Internet Service/IPS/Application Signature database used in the Policy Package is the same version or an older version than the version on the FortiGate, there will be no database update performed.

- If the internet Internet Service/IPS/Application Signature database used in the Policy Package is newer than the database version on the FortiGate, a database update is performed.

### Using device blueprints for model devices

Device blueprints can be used when adding model devices to simplify configuration of certain device settings, including device groups, configuring pre-run templates, policy packages, provisioning templates, and more.

Once a device blueprint has been created, it can be selected when adding a model device or when importing multiple model devices from a CSV file. See Adding offline model devices on page 115.

Devices that are assigned the blueprint are automatically configured with the settings specified by the blueprint when they are added to FortiManager.

As an exmaple, device blueprints can be used to simplify the onboarding of branch devices in an SD-WAN configuration when using SD-WAN Overlay Templates by configuring the default device group to which the devices are added. See SD-WAN overlay orchestration on page 678.

**To create a new device blueprint:**

**1.** Go to *Device Manager*, and select *Device Blueprint* from the *Add Device* dropdown menu. Previously configured blueprints are displayed in the table below and can be edited or deleted. **2.** Click *Create New* to add a new blueprint.

<!-- page 121 -->

**3.** Configure the following information for the blueprint:

| **Name** | Enter a name for the device blueprint. |
|---|---|
| **Device Model** | Select the model type that the device blueprint will be applied to. |
| **Split Switch Ports** | Toggle ON to split switch ports. This option is only shown when an eligible device is selected. |
| **Automatically Link to Real** **Device** | Enable to allow the model device to automatically link to the real device. See Adding offline model devices on page 115. |
| **Enforce Firmware Version** | Enable to choose an enforced firmware version. |
| **Firmware Template** | Enable to add a firmware template to the device blueprint, and then select or create a template from the dropdown menu. When both *Enforce Firmware Version* and *Firmware Templates* are applied to a model device, the device will first be upgraded to the enforced firmware version during the ZTP process. Once the device is added, the firmware template will be applied to the device and the upgrade will be applied to the firmware template schedule. If the schedule is set to *On Board*, the device will be checked every 10 minutes for firmware mismatch and upgraded according to the template. See Creating firmware templates on page 395. |
| **Let Device Download Image** **from FortiGuard** | Enable to allow the device to download the firmware image directly from FortiGuard after auto-linking to FortiManager. See Adding offline model devices on page 115. |
| **Enforce Device Configuration** | Enable to enforce the device configuration. The *Enforce Device Configuration* option allows auto-link to push changes on FortiGate management interface during ZTP/LTP. When enabled, this option will provision the configuration to the real device, as is. Misconfiguration of the FortiGate management interface may cause the device to not be able to connect to the FortiManager. |
| **Add to Device Group** | Enable to add one or more device groups. All devices assigned this device blueprint are added to the selected device group(s). |
| **Add to Folder** | Enable to add the devices to the specified folder in the *Device* *Manager*. |
| **Fabric Authorization Template** | Enable to add a Fabric Authorization Template to the device blueprint, and then select or create a template from the dropdown menu. See Fabric authorization templates on page 323. |
| **Certificate Template** | Enable to add a certificate template to the device blueprint, and then select or create a template from the dropdown menu. See Certificate templates on page 358. |
| **Pre-Run CLI Template** | Enable to add a Pre-run CLI Template to the device blueprint, and then select or create a template from the dropdown menu. See Adding CLI templates on page 370. |
| **Assign Policy Package** | Enable to add a Policy Package to the device blueprint, and then select the Policy Package from the dropdown menu. Devices added with this device blueprint will be automatically assigned the selected Policy Package. See Managing policies on page 445. |
| **Provisioning Template** | Select provisioning templates. You can assign system, IPsec, SD- WAN, static route, BGP, CLI, and IPS templates, or select a template group. See Provisioning Templates on page 319. |
| **HA** | Enable to define an HA cluster. |
| **Monitor Interfaces** | Select the device interfaces to monitor. |
| **Heartbeat Interfaces** | Select the heartbeat interfaces and set their priority. |
| **Password** | Enter the cluster password. |

<!-- page 122 -->

**4.** Click *OK* to save the blueprint. The blueprint can now be selected when adding a model device or importing devices from a CSV file. See Add devices on page 100.

**To edit or delete a device blueprint:**

**1.** Go to *Device Manager*, and select *Device Blueprint* from the *Add Device* dropdown menu. **2.** Select an existing device blueprint from the table. The following actions are available: **a. Edit**: You can edit an existing device blueprint. Changes made to existing blueprints only affect new devices added to FortiManager after the changes have been made; devices previously configured with the blueprint are not affected. **b. Delete**: Delete an existing device blueprint.

### Import model devices from a CSV file

Model devices can be imported using a CSV file. This can be used to import large numbers of model devices into FortiManager.

<!-- page 123 -->

When importing model devices from a CSV file, a device blueprint is used to configure the initial settings. See Using device blueprints for model devices on page 120.

ADOM-level metadata variables for each device can be specified in the CSV file.

**To import model devices from a CSV File:**

**1.** If ADOMs are enabled, select the ADOM to which you want to add the device. **2.** Go to *Device Manager > Device & Groups*. **3.** Click *Add Device*. The *Add Device* dialog is displayed.

**4.** Click *Import Model Devices from CSV File*. **5.** Configure your local CSV file for the devices that you want to import. CSV files must contain the following columns: `Serial Number`, `Device Blueprint`, and `Name`, with the respective data listed in the cells below.

- If you are creating an HA cluster, also include the following columns: `Cluster Id`, `Cluster Name`, `Priority`, and `HA Mode`. HA must also be enabled and configured in the Device Blueprint assigned to the model device.

- Additional columns can be added for each metadata variable that you want to specify. In the following image, the `branch_id` metadata variable has been added to specify this variable for each imported device. See ADOM-level metadata variables on page 617.

<!-- page 124 -->

- You can export an example CSV file from the Device Blueprint table.

**6.** Drag and drop the CSV file into the *Upload* area, or select the CSV file location on your computer. The model devices' serial numbers, names, blueprints, and optional metadata variables are displayed in the table. **7.** (Optional) From the *Copy Device Dashboard* dropdown, select a device to copy custom device dashboards from. For more information about dashboards in the device database, see Device DB - Dashboard on page 221. **8.** Review the device list, and click *Next* to begin importing the devices. Click *Finish* when the import process is complete.

### Supported fields in CSV files

The following fields are supported when importing model devices from a CSV file. Configuration of the model devices can be specified using device blueprints (for example, configuration of assigned Pre-Run CLI Templates and Policy Packages).

| **Column name** | **Requirement** | **Value** |
|---|---|---|
| `Serial Number` `sn` | Required | The serial number of the model device. For example: `FGVM02TM20000000` |
| `Device Blueprint` | Required | The device blueprint for the model device. This blueprint must match the platform of the model device. See Using device blueprints for model devices on page 120. For example: `branch_blueprint` |
| `Name` | Required | The name of the model device. For example: `br3` |
| **Column name** | **Requirement** | **Value** |
| `Cluster Id` | Required for HA devices. | The cluster ID. For example: `100` |
| `Cluster Name` | Required for HA devices. | The cluster name. For example: `FGT60FHA1` |
| `Priority` | Required for HA devices. | The priority of this device in the HA cluster. For example: `200` |
| `HA Mode` | Required for HA devices. | Specify the HA mode as *AP*(active-passive) or *AA* (active-active). For example: `AP` |
| `{Metadata_Variables}` | Optional | Enter the metadata variable name as the column header and the value for the model device in the corresponding cell. For example: • Column name: `branch_id` • Cell value: `3` |

<!-- page 125 -->

### Example: Adding an offline device by serial number

This section describes how to add a FortiGate model device to FortiManager by using the serial number for the FortiGate for zero-touch provisioning (ZTP). You must perform some steps using FortiManager and some steps using FortiOS.

**To add a model device by serial number:**

**1.** If ADOMs are enabled, select the ADOM to which you want to add the device. **2.** Go to *Device Manager > Device & Groups*. **3.** Click *Add Device*. The *Add Device* wizard displays. **4.** Click *Add Model Device* and type a name for the model device. **5.** Beside *Link Device By*, select *Serial Number* and type the serial number for the FortiGate unit. **6.** Set the remaining options, and click *Next*. The device is created in the FortiManager database. **7.** Click *Finish* to exit the wizard. After the device model is added to FortiManager, you can use FortiManager to configure the model device. **8.** In FortiOS GUI, configure the FortiManager IP address. **a.** Go to *Security Fabric > Fabric Connectors*. **b.** Under *Other Fortinet Products*, double-click the FortiManager tile to open it for editing. **c.** In the *IP address* box, type the FortiManager IP address, and click *OK*. FortiManager automatically links the model device to the real device, and installs configurations to the device.

<!-- page 126 -->

### Example: Adding an offline device by pre-shared key

This section describes how to add a FortiGate model by using the pre-shared key for FortiGate for zero-touch provisioning (ZTP). You must perform some steps using FortiManager and some steps using FortiOS.

**To add a model device by pre-shared key:**

**1.** If ADOMs are enabled, select the ADOM to which you want to add the device. **2.** Go to *Device Manager > Device & Groups*. **3.** Click *Add Device*. The *Add Device* wizard displays. **4.** Click *Add Model Device* and type a name for the model device. **5.** Beside *Link Device By*, select *Pre-shared Key*, and type the pre-shared key from FortiGate. **6.** Set the remaining options, and click *Next*. The device is created in the FortiManager database. **7.** Click *Finish* to exit the wizard. After the device model is added to FortiManager, you can use FortiManager to configure the model device. **8.** In FortiOS, configure the FortiManager IP address or FQDN in device central management by using the following command:

```
config system central-management
    set type fortimanager
    set fmg {<ip address> | <FQDN>}
    set serial-number <FMG serial number>
end
```

**9.** In FortiOS, use the following command to link the model device to the real device, and to install configurations to the real device:

```
exe central-mgmt register-device <fmg-serial-number> <pre-shared key>
```

After the command is executed, FortiManager automatically links the model device to the real device, and installs configurations to the device.

### Example: Adding an offline device with a device template

This section describes how to add a FortiGate model device to FortiManager with a device template. You must perform some steps using FortiManager and some steps using FortiOS.

**To add a model device using a provisioning template:**

**1.** Go to *Device Manager > Provisioning Templates > System Templates*, and create a new system template.

Some fields in provisioning templates can use metadata variables to allow the common template to be applied to a wide array of devices using per-device mappings. See ADOM-level metadata variables on page 617

**2.** Go to *Device Manager > Device & Groups > Add Device*. The *Add Device* dialog appears.

<!-- page 127 -->

**3.** Click *Add Model Device*.

**4.** Configure the settings as follows:

| **Name** | Enter a name for the model device. |
|---|---|
| **Link Device By** | Select *Serial Number*. |
| **Serial Number** | Add the serial number of the FortiGate device to be added. |
| **Device Model** | Select the device model from the dropdown list. |
| **Provisioning Template** | Click to display the *Assign Provisioning Templates* dialog box, and then select the template you created in Step 1. |

To continue without overriding the value(s) used by the metadata variables in the template(s), proceed with the next steps. To override variable values in the system template: **a.** Click *Edit Used Metadata Variables*. **b.** Make the required changes by clicking the edit icon in the Mapping Value field for the field to be updated, and click *OK*.

<!-- page 128 -->

**5.** Click *Next*. The device is successfully added.

**6.** On the FortiGate device, configure the FortiManager IP address for central management. **7.** Confirm the FortiGate on the FortiManager to synchronize both the devices. The provisioning template is pushed to the FortiGate device.

### Enabling management of VM devices

By default, VM serial numbers are not recognized when adding devices to FortiManager. This applies to:

- FortiGate-VM

- FortiCarrier-VM

- FortiProxy-VM

- FortiFirewall-VM

- FortiAnalyzer-VM

This measure increases security of the FortiManager system by ensuring that VM devices can only be added to FortiManager when recognition of VM serial numbers has been enabled by an administrator.

If you attempt to add a VM device (for example, a model FortiGate-VM) to FortiManager while the `fgfm-allow-vm` command is disabled, a notice will appear informing you that adding VM devices is currently disabled and present you with an option to enable adding VM devices.

When upgrading from an earlier version of FortiManager that does not enforce this behavior, VM devices already managed by FortiManager will continue to be supported without interruption, but you must enable the `fgfm-allow-vm` command before you can add any additional VM devices.

<!-- page 129 -->

**To add a VM device to FortiManager in the CLI:**

**1.** In the FortiManager CLI, enable recognition of VM serial numbers:

```
config sys global
    set fgfm-allow-vm enable
end
```

**2.** Proceed with adding the VM device through one of the supported methods. See Add devices on page 100.

### Adding a FortiGate HA cluster

You can add an offline FortiGate HA cluster by using the *Add Model Device* method. The process of adding an offline FortiGate HA cluster is similar to adding a model device using FortiGate serial numbers. See Example: Adding an offline device by serial number on page 125. You can add the two FortiGate devices as model devices to be part of the HA cluster.

You can define a device blueprint for an HA cluster and use it to add the model HA cluster. See Using device blueprints for model devices on page 120.

When adding a FortiGate HA cluster, certain configurations and templates set for the model device will be applied to both the primary and secondary devices, including:

- The number of provisioned instances

- Pre-run CLI templates

You can also add an operating FortiGate HA cluster. Adding an operating FortiGate HA cluster to the *Device* *Manager* pane is similar to adding a standalone device. Specify the IP address of the primary device. FortiManager handles a cluster as a single managed device. You cannot use FortiManager to configure high availability (HA) on real FortiGate devices.

If you are using an HA cluster, you can promote a secondary device to a primary device. Go to *Device* *Manager > Device & Groups > Managed FortiGate > [HA_Cluster_Name]*. The *System:Dashboard* pane shows the cluster members under *Cluster Members*. Click *Promote* to promote a secondary device to a primary device.

FortiGate devices in an HA cluster should not use `ha-mgmt-interface` or `standalone-mgmt-vdom` to establish the FGFM connection.

**To add a model FortiGate HA cluster:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups*. **3.** Click *Add Device*. The wizard opens. **4.** Select *Add Model HA Cluster*. **5.** Populate the mandatory fields *Name*, *HA Mode*, *Cluster ID*, *Cluster Name*, and *Serial Number*. **6.** Add the serial number of the secondary device in the *HA Secondary* field, and set the *Priority*.

<!-- page 130 -->

**7.** Click *Edit Variable Mapping* to configure metadata variables used for the HA cluster. Click the expand option next to the variable name to view and configure the mapping value for secondary devices. **8.** Configure the remaining settings as needed, and click *OK*. For more information on optional settings, see Adding offline model devices on page 115. **a.** Optionally, you can enable *Use Device Blueprint* and select or create a *Device Blueprint*. See Using device blueprints for model devices on page 120. **b.** Optionally, enable *Enforce Device Configuration*. The *Enforce Device Configuration* option allows auto-link to push changes on FortiGate management interface during ZTP/LTP. When enabled, this option will provision the configuration to the real device, as is. Misconfiguration of the FortiGate management interface may cause the device to not be able to connect to the FortiManager. **c.** Optionally, you can disable *Automatically Link to Real Device*. When auto-linking is enabled, auto-link will start after all cluster members are connected. You can edit model devices added to FortiManager to enable or disable the *Automatically Link to Real Device* setting. **d.** Optionally, apply a *Fabric Authorization Template* and a *Certificate Template* to the HA cluster. **e.** Optionally, you can choose to enable or disable *Enforce Firmware Version*. You can also enable *Let* *Device Download Image from FortiGuard* to allow the real FortiGate devices to download the firmware image directly from FortiGuard.

Both the FortiGate devices to be added to the HA cluster must be on the same firmware version. If not, the devices will be enforced with the same version as selected in the *Enforce* *Firmware Version* field in the *Add Device* dialog if enabled.

<!-- page 131 -->

The FortiGate device with a higher node priority will be considered as the primary device of the HA cluster.

FortiManager adds both the FortiGate devices as model devices and creates an HA cluster. Based on device node priorities, both the devices will come online and show up in FortiManager one after the other. You can view the status of the HA cluster and information about each of the nodes of the HA cluster in *Device Manager*.

### Viewing the status of the HA cluster

You can view the synchronization status of cluster members in *Device Manager > Device & Groups*, the device database, or while editing cluster member devices.

These views display information about the HA cluster, including the *Synchronization Status* and *Role* of HA members. The *Synchronization Status* is displayed as one of the following:

- *Synchronized*: The FortiGate HA cluster member is in sync.

- *Out of Sync*: The FortiGate HA cluster member is out of sync.

- *Unknown*: The FortiGate HA cluster members is offline.

### Editing HA cluster information

You can edit the HA cluster device information. Use the *Edit Device* screen to modify the HA cluster information by modifying the fields *IP Address*, *Admin User*, *Password*. See Configuring model HA cluster members on page

<!-- page 132 -->

266.

### Adding a Security Fabric group

Before you can add a Security Fabric group to FortiManager, you must create the Security Fabric group in FortiOS.

You must add to FortiManager the root FortiGate for the Security Fabric group. All the devices in the Security Fabric group are automatically added in *Unauthorized Devices* after you add the root FortiGate.

See also Displaying Security Fabric topology on page 178.

**To add a Security Fabric group:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups*. **3.** Add the root FortiGate unit for the Security Fabric group. See Adding online devices using Discover mode on page 102. Alternatively, you can enable *Central Management* in the root FortiGate unit and specify the IP address of the FortiManager. See Authorizing devices on page 146. All devices part of the Security Fabric group are automatically added in *Unauthorized Devices* in the root ADOM. **4.** Select all devices in *Unauthorized Devices* and click *Authorize*. **5.** Select the ADOM to move the devices to, and click *OK*. The entire Security Fabric group with all the devices are added to FortiManager. FortiGate devices are listed under *Managed Devices*.

If the FortiManager is behind NAT, adding the root FortiGate will not add all the members of the Security Fabric Group automatically. If the FortiManager is behind NAT, the only way is to add each member of the Security Fabric group manually.

<!-- page 133 -->

Refresh the Security Fabric root after all the members of the group are added to FortiManager. FortiManager retrieves information about the Security Fabric group via the root FortiGate unit. All units are displayed in a Security Fabric group. The *Security Fabric* icon identifies the group. Within the group, a *** at the end of the device name identifies the root FortiGate in the group.

### Adding FortiGate devices using automatic onboarding

FortiManager supports the automatic onboarding of FortiGate devices (FOS 7.6.5 and later).

The auto-onboarding process allows you to initiate the onboarding process from a new FortiGate. When the process is initiated, FortiManager automatically creates a corresponding model device which auto-links to the real device, and the device is authorized and moved into the specified ADOM. Optionally, the onboarding rule can also assign the device to a device group, enforce a firmware version, install a default configuration, and install a FortiGate-VM license through the Flex VM connector or BYOL VM license pool.

Configuration and use of automatic onboarding follows this process:

**1.** Create REST API Administrators on page 133 **2.** Configure the automatic onboarding rules on page 135 **3.** Initiate automatic onboarding from the FortiGate on page 139

### Create REST API Administrators

A REST API Administrator is required in order to use the auto-onboarding feature with the *Administrator* Type onboarding.

**To create a REST API admin:**

**1.** Create REST API Administrators. **a.** Go to *System Settings > Administrators*, and click *Create New > REST API Admin*. **b.** Enable the *Automatic Register* toggle. **c.** Configure the remaining settings, and click *OK*.

<!-- page 134 -->

**d.** On the next screen, copy the *New API Key* that is displayed.

**To create a FortiManager REST API admin in the CLI:**

```
config system admin user
       edit "api-test"
               set password ENC *****************************
               set trusthost1 10.59.8.0 255.255.255.0
               set profileid "Super_User"
               set policy-package "all_policy_packages"
               set policy-block "all_policy_blocks"
               set user_type api
               set rpc-permit read-write
               set autoreg-user enable
       next
end
```

<!-- page 135 -->
### Configure the automatic onboarding rules

**To enable automatic onboarding:**

**1.** In the root ADOM, go to *Device Manager > Device & Groups*.

Automatic onboarding configuration is only supported in the root ADOM.

**2.** Select the dropdown next to *Add Device*, and select *Auto Onboarding*.

The *Auto Onboarding* menu appears.

<!-- page 136 -->

**3.** Enable *Allow Auto Onboarding*.

A prompt will appear asking you to confirm enabling auto onboarding.

**4.** Click *OK*.

**To create an onboarding rule:**

**1.** In the root ADOM, go to *Device Manager > Device & Groups*. **2.** Select the dropdown next to *Add Device*, and select *Auto Onboarding*. The *Auto Onboarding* menu appears. **3.** Click *Create New* to create a new onboarding rule. **4.** Configure the following settings:

| **Status** | Toggle the status of the auto-onboarding rule ON or OFF. When the status is OFF, automatic onboarding using this rule will not occur. |
|---|---|
| **Matching Criteria** | Configure the following settings that define the automatic onboarding rules. Only devices which match all of the specified matching criteria will be onboarded to the FortiManager. |

| **Type** | Select a onboarding type as *Administrator* or *Pre-Shared Key*. |
|---|---|
| **Administrator** | Select a REST API Administrator to use for administrator-based onboarding. This setting is only displayed when the *Administrator* Type is selected. |
| **Platform** | Select a specific device platform or select *All Platforms*. |
| **Pre-shared Key** | Enter a pre-shared key. This setting is only displayed when the *Pre-shared Key* Type is selected. |

| **Actions** | Configure the following settings that determine the actions that will occur for automatic onboarding. |
|---|---|

| **Device Name** **Prefix** | (Optional) Enter a device prefix name. When a device matches the *Matching Criteria* and is added to the FortiManager through automatic onboarding, it will be given a name using this prefix. For example, if the prefix is `fgt`, the first device added will be `fgt_1`. If this field is left blank, the device name will be the device's serial number. |
|---|---|
| **ADOM** | Choose the ADOM where the device will be moved after being added to FortiManager. This is required before a *Platform* can be selected. |
| **Device Group** | (Optional) Select a device group. Devices added through this automatic onboarding rule will be placed within the specified device group. |
| **Enforce** **Firmware** **Version** | (Optional) Select a firmware version to enforce. When the device is added through automatic-onboarding, it will be automatically upgraded to the selected firmware version. |
| **Install License** | Select one of the following options: *Disable* No license installation will occur. Administrators will need to perform this action manually. *Flex VM* Install licenses on FortiGate-VM devices using a Flex VM connector. When choosing Flex VM, you must also select a Flex VM Connector from the dropdown menu. FortiFlex Connectors can be configured at *Fabric View > External Connectors*. *BYOL License* Install licenses on FortiGate-VM devices using a BYOL license. When using BYOL licenses, you must import the FortiGate VM licenses to FortiManager. You can import licenses by clicking on the *License Pool* tab, and clicking *Import*. |

| *Disable* | No license installation will occur. Administrators will need to perform this action manually. |
|---|---|
| *Flex VM* | Install licenses on FortiGate-VM devices using a Flex VM connector. When choosing Flex VM, you must also select a Flex VM Connector from the dropdown menu. FortiFlex Connectors can be configured at *Fabric View > External Connectors*. |
| *BYOL License* | Install licenses on FortiGate-VM devices using a BYOL license. When using BYOL licenses, you must import the FortiGate VM licenses to FortiManager. You can import licenses by clicking on the *License Pool* tab, and clicking *Import*. |

| **Install** **Configuration** | Select one of the following options: |
|---|---|
> *Disable* No configuration installation will occur. Administrators will need to perform this action manually. *By Device Group* Provisioning templates that are assigned to the device group containing this device will be installed to the device as part of the onboarding process. *Manual* *Configuration* Manually select a *Template Group* and *Policy* *Package* to apply to the onboarded device.
| *Disable* | No configuration installation will occur. Administrators will need to perform this action manually. |
|---|---|
| *By Device Group* | Provisioning templates that are assigned to the device group containing this device will be installed to the device as part of the onboarding process. |
| *Manual* *Configuration* | Manually select a *Template Group* and *Policy* *Package* to apply to the onboarded device. |

| **Description** | (Optional) Provide a description of the onboarding rule. |
|---|---|

<!-- page 137 -->

<!-- page 138 -->

**5.** Click *OK* to save the onboarding rule. You can use the *License Pool* tab in the *Auto Onboarding* menu to view additional information about Flex VM and BYOL licenses, including the license *State* (*Idle*, *Released*, or *Installed*).

<!-- page 139 -->

### Initiate automatic onboarding from the FortiGate

**To initiate automatic onboarding from FortiGate:**

**1.** Trigger the automatic registration process through one of the following methods: **a.** Automatic onboarding using HTTPs (only for FortiGate-VM). **i.** On the FortiGate, initiate onboarding to the FortiManager using the following CLI:

```
execute central-mgmt register-device-by-address <FMG address> <admin api key>
```

**b.** Automatic onboarding using the FGFM tunnel. **i.** On the FortiGate, configure central management settings to use the FortiManager.

```
config system central-management
       set type fortimanager
       set fmg <FMG address>
       set serial-number FMGVMSTM********
end
```

Once successfully registered, the FortiGate will be listed as an unauthorized device on FortiManager.

<!-- page 140 -->

**ii.** Initiate automatic authorization and onboarding from the FortiGate using the following CLI:

```
execute central-mgmt register-device <FMG serial number> <pre-shared key/API key>
```

**2.** Once the automatic onboarding process has started, the following sequence of operations is followed: **a.** A matching onboarding rule is determined on FortiManager based on its sequence in the *Onboarding* *Rule* table. **b.** FortiGate-VM devices that require a license will request the license from FortiManager JSON RPC API using HTTPS (port 443). **c.** If *Install License* is enabled on the onboarding rule, the FortiManager sends the license to FortiGate-VM using the CLI. The FortiGate configures central management settings to use the FortiManager. The license is installed, and the FortiGate-VM is rebooted. The FortiGate-VM device reconnects to the FortiManager, this time with a valid license. **d.** FortiManager creates a model device that corresponds with the FortiGate. The model device is created in the ADOM that is specified in the onboarding rule. **e.** FortiManager auto-links the model device to the real FortiGate. **f.** If *Install Configuration* is enabled in the onboarding rule, the specified configuration is pushed to the FortiGate. **g.** Authorization, licensing (if enabled), and provisioning (if enabled) is completed.

### Adding FortiSOAR devices

You can configure FortiSOAR devices to use the FortiGuard module in FortiManager for license checks by configuring FortiManager as the override FortiGuard server.

When FortiSOAR is configured to use FortiManager as the override FortiGuard server, the unit is displayed in FortiManager on the *Device Manager* pane in the unauthorized devices list. You can authorize the FortiSOAR device to a fabric ADOM, and FortiSOAR can communicate with the FortiGuard module for license updates.

**To add FortiSOAR devices:**

**1.** On each FortiSOAR device, add the FortiManager IP and configured port as the FortiGuard override server. The devices are displayed as unauthorized devices in FortiManager. **2.** In the root ADOM, go to *Device Manager > Device & Groups*, and click the *Unauthorized Devices* tree menu. The content pane displays the unauthorized FortiSOAR devices. **3.** If necessary, select the *Display Hidden Devices* check box to display hidden unauthorized devices. **4.** Select the unauthorized device or devices, then click *Authorize*. The *Authorize Device* dialog box opens. **5.** In the *Add the following device(s) to ADOM* list, select a fabric ADOM, and click *OK*. The device or devices are added to the fabric ADOM and authorized to communicate with FortiGuard.

If FortiSOAR is operating with FortiManager in a closed network without internet access, which is sometimes called an air-gapped network, you must request a license file from Fortinet support, and upload the file to

<!-- page 141 -->

*FortiGuard*. See Requesting account entitlement files on page 1071 and Uploading account entitlement files on page 1074.

### Adding FortiSASE

FortiSASE can be added to FortiManager for central management.

When central management is enabled on FortiSASE, a *FortiManager Key* can be generated. The FortiManager Key is a non-expiring token which can be used when adding FortiSASE to FortiManager, establishing a connection and allowing FortiManager to be used for central management of FortiSASE. When the FortiManager and FortiSASE are under the same FortiCloud account, you do not need to specify this key when adding the FortiSASE device.

When adding a FortiSASE to FortiManager, users can configure which FortiManager objects are synchronized to the FortiSASE. Currently, central management supports only one-way synchronization of configurations from FortiManager to FortiSASE. Therefore, administrators should avoid deleting objects from FortiManager to prevent any conflicts.

Multiple FortiSASE devices can be added to the FortiManager when they are in the same FortiCloud OU or sub OU; they can be added to the same or different ADOMs as needed for management according to your environment.

Each FortiSASE connector added to FortiManager counts as one license towards the total license count. See Understanding license count rules on page 88.

**Supported FortiSASE configurations** Only select FortiSASE configuration settings are supported for central management using FortiManager. For full configuration steps, supported objects, and information about what FortiManager versions are supported for central management of FortiSASE, see the FortiSASE documentation on the Fortinet Documentation Library.

### Prerequisites

In order to add FortiSASE to FortiManager, the following prerequisite steps must be completed:

- The FortiCare account must include a valid FortiSASE entitlement.

- Central management is enabled on the FortiSASE.

- The FortiManager and FortiSASE must be under the same FortiCare account. In MSSP environments with OU/Sub-OU/Sub-Sub-OU hierarchies, FortiSASE devices can be managed by a FortiManager instance located at a higher hierarchical OU level that has its own FortiSASE entitlement. For example, a parent OU that has a FortiManager and FortiSASE entitlement can add and manage additional FortiSASE instances located in child OUs. FortiManager cannot manage FortiSASE instances in different Sub-OUs at the same hierarchical level as the FortiManager's Sub-OU.

<!-- page 142 -->

**MSSP environment example** In the following scenario:

- The SASE devices in *Sub-Sub OU 1* and *Sub-Sub OU 2* can be managed by the FortiManager located in *Sub OU 1* because the FortiManager is located in a parent OU and the associated FortiCare account (A_account@fortinet.com) has its own FortiSASE entitlement.

- The SASE device in *Sub OU 2* can be managed by the FortiManager located in *Sub OU 2* because they share the same FortiCare account (D_account@fortinet.com).

- The SASE device in *Sub OU 3* **cannot** be managed by the FortiManager located in *Sub OU 1* because they do not share the same FortiCare account and *Sub OU 3* is not a child of *Sub* *OU 1*.

### Adding FortiSASE to FortiManager

**To add FortiSASE to FortiManager:**

**1.** Select the ADOM where the FortiSASE device will be added.

**ADOM support**

- FortiSASE cannot be added to version 7.0 ADOMs or the Global Database ADOM.

- FortiSASE cannot be added to ADOMs operating in *Backup* mode. Attempting to do so will present the user with the error message "An unexpected error has occurred".

- Once added, FortiSASE devices cannot be moved to other ADOMs.

**2.** Go to *Device Manager > Device & Groups*. **3.** Click the *Add Device* dropdown option and select *Add FortiSASE Device*.

<!-- page 143 -->

**4.** Configure the FortiSASE settings.

| **Connector Settings** | Configure the FortiSASE connector settings. |
|---|---|

| **Name** | Enter a name for the FortiSASE device. **Use unique names** If you are configuring multiple FortiSASE devices, they must have unique names. If using the same name for multiple FortiSASE devices, even across different ADOMs, adding the FortiSASE device will fail. |
|---|---|

> **Use unique names** If you are configuring multiple FortiSASE devices, they must have unique names. If using the same name for multiple FortiSASE devices, even across different ADOMs, adding the FortiSASE device will fail.

| **Key** | If the FortiManager and FortiSASE are under the same FortiCloud account, this field can be left blank. If they are not, then you can paste the key copied from the FortiSASE portal. This key is generated when central management is enabled on FortiSASE. For more information, see the FortiSASE documentation on the Fortinet Documentation Library. |
|---|---|

| **Advanced** | You can define the supported FortiManager objects to be synchronized to FortiSASE. You can specify advanced settings or leave them as *None* according to your needs. To specify an advanced setting, click *Specify* and *Click to select* to see a list of existing FortiManager objects. Click *+v* or *+* to create new objects from the dialog. |
|---|---|

| **Firewall Address** **and Address** **Group** | Select or create Firewall Address and Firewall Address Groups. |
|---|---|
| **Security Profile** **Group** | Select or create Security Profile Group and Security Profiles (selected types are supported only) |
| **User Group** | Select or create User Groups. |
| **User** | Select or create Users. |
| **Service and** **Service Group** | Select or create Service and Service Groups. |
| **Certificate** | Select or import Certificates. |

<!-- page 144 -->

**5.** Click *OK* to save the FortiSASE device. **6.** In the FortiManager *Device Manager*, you can see the FortiSASE device has been added.

**7.** Use the *Install Wizard* to *Install Device Settings (only)* to push the object configurations to FortiSASE. See Install device settings only on page 203.

**To edit the FortiSASE device:**

**1.** Go to *Device Manager > Device & Groups*. **2.** Double-click the *FortiSASE device* tile, or right-click and select *Edit*. **3.** Configure the settings as required, and click *OK*. **4.** Use the *Install Wizard* to *Install Device Settings (only)* to push any object configuration changes to FortiSASE. See Install device settings only on page 203.

### Installing policy packages to FortiSASE

Once the FortiSASE has been added to FortiManager, you can view the *Policy Package Status* column for the FortiSASE controller in *Device Manager*.

FortiManager automatically retrieves built-in FortiSASE interfaces/zones through the connector. These interfaces/zones and their mappings can be viewed in *Policy & Objects > Normalized Interface*:

- *SASE_ingress_zone*

- *SASE_public_zone*

- *SASE_secure_private_access_zone*

The FortiSASE connector does not require any special configuration to install policy packages to FortiSASE. The objects used in policies are implicitly synced to FortiSASE during the policy package installation.

Firewall policies and proxy policies can be installed from FortiManager to FortiSASE. They are partially supported. See the tables below for requirements when installing to FortiSASE.

<!-- page 145 -->

> **Firewall Policy requirements**

| **Action** | Must be set to *ACCEPT* or *DENY* only. |
|---|---|
| **Type** | Must be set to *Standard*. |
| **Incoming/Outgoing** **Interfaces** | Limited to the following normalized interfaces/zones: • *SASE_ingress_zone* • *SASE_public_zone* • *SASE_secure_private_access_zone* |
| **Supported traffic directions** | • Internet access > SASE_ingress_zone > SASE_public_zone • Private access to hubs > SASE_ingress_zone > SASE_secure_private_ access_zone • Private access from hubs > SASE_secure_private_access_zone > SASE_ ingress_zone |
| **Inspection Mode** | Must be set to *Proxy-based*. |
| **Security Profile** | Status must be enabled, and *Profile Type* set to *Use Security Profile Group*. |

For more information about creating firewall policies, see Create a new firewall policy on page 453.

> **Proxy Policy requirements**

| **Explicit Proxy Type** | Must be set to *Explicit Web*. |
|---|---|
| **Outgoing Interface** | Must be either *SASE_public_zone* or *SASE_secure_private_access_zone*. |
| **Action** | Must be set to *ACCEPT* or *DENY* only. |
| **Service** | Must be explicitly defined. |

For more information about creating proxy policies, see Create a new proxy policy on page 490.

**Interface settings for objects created on FortiManager** Objects created on FortiManager have the option to specify an *Interface*, however, this is not supported by FortiSASE. Objects bound to SASE interfaces or kept as *Any* will be treated as *Any*.

**Enable Proxy and Secure Private Access Network configuration** Proxy policies must be enabled on FortiSASE before attempting any configuration installation from FortiManager. See Proxy policies in the FortiSASE administration guide for more information. Secure Private Access also must be enabled in order to install policies using the "SASE_secure_ private_access_zone" in FortiSASE. See SPA in the FortiSASE administration guide for more information.

### Adding FortiGate CNF devices

FortiManager supports management of FortiGate CNF instances.

<!-- page 146 -->

When creating a new FortiGate CNF instance in the FortiGate CNF console, you must enable *FortiManager Mode* in order to manage the instance in FortiManager. This setting cannot be changed after the instance is created. You can only see the FortiGate connection information if the instance was created with *FortiManager* *Mode* enabled.

**To add a FortiGate CNF instance to FortiManager:**

**1.** In the FortiGate CNF console, in the *Display Primary FortiGate Information* field in the *Edit CNF* form, find the FortiGate connection details. **2.** In FortiManager, go to *Device & Groups > Add Device*. **3.** Click *Discover Device*. **4.** Enter the *IP Address* of the FortiGate CNF instance. **5.** Enable *Use Legacy Device Login* and enter the *User Name* and *Password*, then click *Next*. **6.** Update or enter any required details and click *Next*. **7.** Click *Finish*. The FortiGate CNF instance is added to FortiManager. There may be a short delay before the device is available. **8.** Import the *FG-traffic* policy package from the FortiManager instance into FortiManager. Use this policy package to install policies to the FortiGate CNF instance.

When adding a FortiGate CNF instance, you will only see details of the primary FortiOS node. Other nodes are not displayed in the Members list on FortiManager.

For more information, see the FortiGate CNF Administration Guide.

### Authorizing devices

You can enable central management by using the operating system for supported units. For example, in FortiOS, you can enable central management for the FortiGate unit by adding the IP address of the FortiManager unit. When central management is enabled, the device is displayed on the FortiManager GUI in the root ADOM on the *Device Manager* pane in the *Unauthorized Devices* list.

In FortiManager, you must authorize devices before you can use FortiManager to manage them. FortiManager cannot manage unauthorized devices.

When ADOMs are enabled, you can assign the device to an ADOM. When authorizing multiple devices at one time, they are all added to the same ADOM.

By default, FortiManager expects you to use the default admin account with no password. If the default admin account is no longer usable, or you have changed the password, the device authorization process fails. If the device authorization fails, delete the device from FortiManager, and add the device again by using the *Add Device* wizard, where you can specify the admin login and password.

<!-- page 147 -->

**To authorize devices:**

**1.** In the root ADOM, go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** Click the *Unauthorized Devices* tree menu. The content pane displays the unauthorized devices. **4.** If necessary, select the *Display Hidden Devices* check box to display hidden unauthorized devices. **5.** Select the unauthorized device or devices, then click *Authorize*. The *Authorize Device* dialog displays.

**6.** If ADOMs are enabled, select the ADOM in the *Add the following device(s) to ADOM* list. If ADOMs are disabled, select *root*. The default value is *None*.

If you try to authorize devices having different firmware versions than the selected ADOM version, the system shows a *Version Mismatch Warning* confirmation dialog. If you authorize the devices in spite of the warning, the configuration syntax may not be fully supported in the selected ADOM.

**7.** (Optional) In the *Assign New Device Name* list, type a different name for the device. **8.** (Optional) In the *Assign Policy Package* list, select a policy package. **9.** (Optional) In the *Assign Provisioning Template* list, select a profile. **10.** (Optional) In the *Assign Dashboard Config* list, select a device to copy custom device dashboards from. For more information about dashboards in the device database, see Device DB - Dashboard on page 221. **11.** Click *OK* to authorize the device or devices. The device or devices are authorized, and FortiManager can start managing the device or devices.

### Hiding unauthorized devices

You can hide unauthorized devices from view, and choose when to view hidden devices. You can authorize or delete hidden devices.

**To hide and display unauthorized devices:**

**1.** In the root ADOM, go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** Click the *Unauthorized Devices* tree menu. The content pane displays the unauthorized devices. **4.** Select the unauthorized device or devices, then click *Hide*. The unauthorized devices are hidden from view. You can view hidden devices by selecting the *Display Hidden Devices* check box.

<!-- page 148 -->

### Setting unauthorized device options

Type the following command lines to enable or disable unauthorized devices to be authorized with FortiManager.

```
config system admin setting
    set unreg_dev_opt {add_allow_service | add_no_service | ignore}
end
```

| `unreg_dev_opt` | Set the action to take when an unauthorized device connects to FortiManager. |
|---|---|
| `add_allow_service` | Add unregistered devices and allow service requests. |
| `add_no_service` | Add unregistered devices but deny service requests. |
| `ignore` | Ignores unregistered devices. |

### Importing and exporting device lists

Using the *Import Device List* and *Export Device List* option, you can import or export a large number of devices, device VDOMs, and device groups. The device list is a compressed text file in JSON format.

You can also use the *Export to CSV* option to export a device list to CSV format. However, you cannot use the CSV format to import a device list to FortiManager. You can only import a device list that was exported to JSON format.

Advanced configuration settings such as dynamic interface bindings are not part of import/export device lists. Use the backup/restore function to backup the FortiManager configuration.

Proper logging must be implemented when importing a list. If any add or discovery operations fail, there must be appropriate event logs generated to help you trace what occurred.

**To export a device list to compressed JSON format:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** Select a device group, such as *Managed FortiGate*. **4.** From the *More* menu, select *Import/Export > Export Device List*. The *Choose ADOM* dialog box is displayed.

**5.** Click *Current ADOM* to export the device list from the current ADOM, or click *All ADOM* to export the device list from all ADOMs. A device list in JSON format is exported in a compressed file (`device_list.dat`).

<!-- page 149 -->

**To export a device list to CSV:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** Select a device group, such as *Managed Devices*. **4.** From the *More* menu, select *Import/Export > Export to CSV*. The *Export to CSV* dialog box is displayed.

**5.** (Optional) Change the file name. **6.** Select whether to export all columns or only customized columns. **7.** Select whether to include FortiAP, FortiSwitch, and FortiExtender information. **8.** Click *OK*.

**To export a device list to Excel:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** Select a device group, such as *Managed Devices*. **4.** From the *More* menu, select *Import/Export > Export to Excel*. The *Export to Excel* dialog box is displayed.

**5.** Select whether to include FortiAP, FortiSwitch, and FortiExtender information. **6.** Click *OK*.

**To import a device list:**

**1.** Go to *Device Manager > Device & Groups*. **2.** Select a device group, such as *Managed Devices*.

<!-- page 150 -->

**3.** In the toolbar, select *Table View* from the dropdown menu. **4.** From the *More* menu, select *Import/Export > Import Device List*. **5.** Click *Browse* and locate the compressed device list file (`device_list.dat`) that you exported from FortiManager, or drag and drop the file onto the dialog box. **6.** Click *OK*.

### Configuring the FortiGate management address

Configure the management address setting on a FortiManager that is behind a NAT device so the FortiGate can initiate a connection to the FortiManager using the proper address.

By configuring the management address setting in the CLI, FortiManager knows the public IP and can configure it on the FortiGate.

When a FortiGate is discovered by a FortiManager that is behind a NAT device, the FortiManager does not automatically set the IP Address on the FortiGate. This prevents the FortiGate from pointing to the FortiManager's private IP address and initiating the FortiGate-FortiManager (FGFM) tunnel to the FortiManager.

You can use the CLI to configure the management address when the NAT device in front of the FortiManager has a static 1:1 NAT rule.

**To configure the management address:**

In the FortiManager CLI, enter the following command to define either the management IP address or FQDN.

```
config system admin setting
    set mgmt-addr <string>
    set mgmt-fqdn <string>
```

### Configuring multiple management addresses

Multiple IP addresses or FQDNs can be configured for FortiManager. When multiple addresses are listed, the FortiGate will attempt to establish the FGFM tunnel using the first IP/FQDN listed, and if it is unreachable will try each subsequent IP/FQDN until the tunnel is established. Only one address is ever used to establish the FGFM tunnel at a time.

In FortiManager-HA, when listing multiple management addresses, the first address defines the Primary device and the second address is the Secondary device.

**To configure multiple management addresses:**

**1.** In the FortiManager CLI, enter the following commands.

```
config system admin setting
    set mgmt-fqdn <FQDN/IP 1> <FQDN/IP 2> ...
```

The `set mgmt-fqdn` command can be used with FQDNs and IP addresses.

**2.** FortiManager automatically pushes the configuration to FortiGate, and on the FortiGate you can see both management addresses listed:

<!-- page 151 -->

```
config system central-management
    set type fortimanager
    set fmg <FQDN/IP 1> <FQDN/IP 2> ...
end
```

Alternatively, you can configure these settings directly on FortiGate devices.

### Managing FortiGates with private data encryption

Some FortiGate hardware devices include a Trusted Platform Module (TPM) which can be used to protect your password and key against malicious software and phishing attacks through the use of private data encryption. For more information, see Trusted platform module support in the FortiGate Administration Guide.

FortiManager can centrally manage FortiGates with the private-data-encryption setting enabled, with the following exceptions:

- **Importing objects with the password-type attribute**: When FortiManager imports objects that include a password-type attribute, the administrator will be prompted to specify the password used by the object during the import process. See Importing objects with password-type attributes on page 152.

- **NAT and transparent VDOMs**: Configuration of NAT and transparent VDOMs on the FortiManager are not supported for devices with PDE enabled. Instead, you should configure the NAT and transparent VDOM settings on the FortiGate directly and then perform a retrieve operation on FortiManager.

This applies to FortiGates with private keys that are manually configured in FortiOS 7.6.0 and earlier and private keys that are randomly generated in FortiOS 7.6.1 and later.

**Enabling/disabling private-data-encryption**

FortiManager does not support enabling or disabling the `private-data-encryption` setting on FortiOS. It must be done on the managed FortiGate. See the FortiOS Administration Guide on the Docs Library.

### Best practices for managing PDE-enabled devices

FortiGates that require the protection of private data encryption and need to be managed by FortiManager should follow these procedures on a fresh install.

**1.** On the FortiGate, enable `private-data-encryption`. **2.** On the FortiManager, add the FortiGate to the Device Manager. FortiManager will not be required to provide the key for PDE, as it will not be importing any password related settings. **3.** Make all configuration changes directly on the FortiManager. **4.** Push and install the changes to the FortiGate.

If you require the use of NAT or Transparent VDOMs, you should perform this additional step before the steps above.

**1.** Enable `multi-vdom` mode on the FortiGate. **2.** Add the VDOMs that you will use on the FortiGate.

<!-- page 152 -->

**3.** Follow the above steps to enable `private-data-encryption` and manage the FortiGate from the FortiManager.

If the `private-data-encryption` setting is changed on an FortiGate already being managed by FortiManager, you must manually retrieve device configuration settings again on the FortiManager.

### Adding FortiGates with private-data-encryption to FortiManager 8.0.3

- Administrators are not required to verify the private key of the FortiGate with private-data-encryption when the device is added to FortiManager. This applies to keys that are manually configured in FortiOS 7.6.0 and earlier and keys that are randomly generated in FortiOS 7.6.1 and later.

- When importing the configuration of a managed device, administrators are prompted to provide the password for objects that contain password-type attributes.

### Upgrading from an earlier FortiManager version

- Existing FortiGates with private-data-encryption will continue to be managed as per normal, with the object and VDOM exceptions listed above.

- When reimporting the configuration of a managed device, administrators are prompted to provide the password for objects that contain password-type attributes.

- FortiGates on FortiOS 7.6.1 and later using the randomly generated key that was unsupported in some previous FortiManager versions are supported in FortiManager 8.0.0.

### Importing objects with password-type attributes

FortiManager can import objects which include password-type attributes from managed FortiGate devices with PDE enabled.

- When importing new objects with password-type attributes, the Import Wizard will prompt the administrator to provide the password for each object as part of the import process.

- When importing objects with password-type attributes that already exist in the ADOM, the Import Wizard will show the existing objects and prompt the user to enter a new password or leave the field blank to keep the current FortiGate password.

<!-- page 153 -->

### Importing templates with password-type attributes

FortiManager administrators can import the configuration of managed devices as templates. When the device has PDE enabled, administrators are prompted to provide the password for each object included as part of the import process.

For example, when importing a BGP Template which includes Neighbor and Neighbor-Group configurations from a managed device, the administrator will be prompted to provide the password for these objects during the import procedure.

### Managing FortiGate registration to FortiCare

When FortiGate devices are first added to FortiManager, FortiManager will check the device's FortiCare contract status. FortiGate devices that are unregistered with FortiCare are automatically assigned to the *Unregistered with FortiCare* device group.

<!-- page 154 -->

A FortiManager notification is displayed when there are managed devices that are currently unregistered with FortiCare.

Unregistered devices cannot be selected as *Installation Targets* for policy packages.

**To register FortiGate devices to FortiCare through FortiManager:**

**1.** Go to *Devices Manager > Devices & Groups*, and select the *Unregistered with FortiCare* device group.

**2.** Select one or more devices in the device table, and click *Register* in the toolbar. The Register with FortiCare dialog is displayed.

<!-- page 155 -->

**3.** Enter the registration information, and click *OK*. **4.** Once the registration has been completed successfully, click *Finish*. The now registered devices will be moved into the default *Managed FortiGate* device group.

**To view managed FortiGate's FortiCare registration status in the CLI:**

You can use the `diagnose dvm device list` command in the FortiManager CLI to view the FortiCare registration status of managed FortiGate devices.

- Unregistered devices have the *FC_UNREG* status.

- Registered devices have the *FMG* status.

## Add FortiAnalyzer or FortiAnalyzer BigData

Adding a FortiAnalyzer or FortiAnalyzer BigData device to FortiManager gives FortiManager visibility into the logs on the FortiAnalyzer, providing a Single Pane of Glass on FortiManager. It also enables FortiAnalyzer Features, including:

- *FortiView*

- *Log View*

- *Incidents & Events*

- *Reports*

For information about FortiAnalyzer Features, see FortiAnalyzer features on page 46. See also Viewing policy rules from logs on page 164 and View logs related to a policy rule on page 443.

To add a FortiAnalyzer or FortiAnalyzer BigData to FortiManager, they both must be running the same OS version, at least 5.6 or later. FortiAnalyzer BigData-VM and FortiAnalyzer BigData 4500F device are supported.

<!-- page 156 -->

If FortiAnalyzer Features are enabled, you cannot add a FortiAnalyzer or FortiAnalyzer BigData to FortiManager. See FortiAnalyzer features on page 46. In addition, you cannot add a FortiAnalyzer or FortiAnalyzer BigData to FortiManager when ADOMs are enabled with ADOM mode set to *Advanced*.

As of 7.4.1, there are two methods to add a FortiAnalyzer to FortiManager.

- Adding FortiAnalyzer devices using the wizard on page 157

- Adding FortiAnalyzer devices using a fabric connection on page 161

**ADOMs disabled**

When you add a FortiAnalyzer device to FortiManager with ADOMs disabled, all devices with logging enabled can send logs to the FortiAnalyzer device. You can add only one FortiAnalyzer device to FortiManager, and the FortiAnalyzer device limit must be equal to or greater than the number of devices managed by FortiManager.

When you add additional devices with logging enabled to FortiManager, the managed devices can send logs to the FortiAnalyzer device. The new devices display in the *Device Manager* pane on FortiAnalyzer unit when FortiManager synchronizes with the FortiAnalyzer unit.

**ADOMs enabled**

When you add a FortiAnalyzer device to FortiManager with ADOMs enabled, all devices with logging enabled in the ADOM can send logs to the FortiAnalyzer device. Following are the guidelines for adding a FortiAnalyzer device to FortiManager when ADOMs are enabled:

- FortiAnalyzer devices can be added to each ADOM, and the FortiAnalyzer device limit must be equal to or greater than the number of devices in the ADOM.

- The same FortiAnalyzer device can be added to more than one ADOM.

- The same ADOM name and settings must exist on the FortiAnalyzer device and FortiManager. The wizard synchronizes these settings for you if there is a mismatch.

- The logging devices in the FortiAnalyzer ADOM and FortiManager ADOM must be the same. The wizard synchronizes these settings for you.

- When one FortiAnalyzer is added to more than one ADOM, FortiAnalyzer features and visibility in the ADOM are limited to the logging devices included in the ADOM.

When you add additional devices with logging enabled to an ADOM in FortiManager, the managed devices can send logs to the FortiAnalyzer device in the ADOM. The new devices display in the *Device Manager* pane on the FortiAnalyzer unit when FortiManager synchronizes with the FortiAnalyzer unit.

**Provisioning templates for log settings**

After you add a FortiAnalyzer device to FortiManager, you can use FortiManager to enable logging for all FortiGates in the root ADOM (when ADOMs are disabled) or the ADOM (when ADOMs are enabled) by using the log settings in a system template. See System templates on page 327.

**Log storage and configuration**

Logs are stored on the FortiAnalyzer device, not the FortiManager device. You configure log storage settings on the FortiAnalyzer device; you cannot change log storage settings using FortiManager.

<!-- page 157 -->

**Configuration and data for FortiAnalyzer features**

When FortiManager manages a FortiAnalyzer unit, all configuration and data is kept on the FortiAnalyzer unit to support the following FortiAnalyzer features: *FortiView*, *Log View*, *Incidents & Alerts*, and *Reports*. FortiManager remotely accesses the FortiAnalyzer unit to retrieve requested information for FortiAnalyzer features. For example, if you use the *Reports* pane in FortiManager to create a report, the report is created on the FortiAnalyzer unit and remotely accessed by FortiManager.

### Adding FortiAnalyzer devices using the wizard

If the FortiAnalyzer or FortiAnalyzer BigData device is receiving logs from devices that are not managed by FortiManager, the wizard requires you to add the devices to FortiManager by typing the IP address and login credentials for each device. Ensure that you have the IP addresses and login credentials for each device before you start the wizard.

**Display of Add FortiAnalyzer Option**

The *Add FortiAnalyzer* option is hidden when you cannot add a FortiAnalyzer unit to the FortiManager unit. For example, the *Add FortiAnalyzer* option is hidden if you have already added a FortiAnalyzer unit to the FortiManager unit (when ADOMs are disabled) or to the ADOM (when ADOMs are enabled). You also cannot add a FortiAnalyzer unit when you have enabled FortiAnalyzer features for the FortiManager unit.

**Adding a VM device**

By default, FortiManager will not recognize the following VM devices:

- FortiGate-VM

- FortiCarrier-VM

- FortiProxy-VM

- FortiFirewall-VM

- FortiAnalyzer-VM In order to add a VM device to FortiManager, you must first enable management of VM devices. See Enabling management of VM devices on page 128.

The FortiManager and FortiAnalyzer versions must be the same on both devices.

After completing the wizard, ensure that you enable logging on the devices, so the managed FortiAnalyzer can receive logs from the devices. You can enable logging by using the log settings in a system template. See System templates on page 327.

<!-- page 158 -->

### Add a new FortiAnalyzer or FortiAnalyzer BigData using the wizard

**To add a FortiAnalyzer device using the wizard:**

**1.** Confirm that the FortiAnalyzer device supports the number of devices managed by FortiManager.

- If ADOMs are disabled, ensure that the FortiAnalyzer device limit is equal to or greater than the number of devices managed by FortiManager.

- If ADOMs are enabled, ensure that the FortiAnalyzer device limit is equal to or greater than the number of devices in the ADOM. **2.** On FortiAnalyzer, enable *FortiManager* Administrative Access on the network interface that will be used. **3.** On FortiManager, select the ADOM to which you want to add the device (if ADOMs are enabled). **4.** Go to *Device Manager > Device & Groups*. **5.** Click the *Add Device* dropdown and select *Add FortiAnalyzer*.

The wizard opens.

**6.** Use the *Add New FortiAnalyzer* tab to add new FortiAnalyzer devices to FortiManager. When adding a FortiAnalyzer device that is already being managed on another ADOM in FortiManager, select the *Add Existing FortiAnalyzer* option. See Add an existing FortiAnalyzer using the wizard on page 161. **7.** Toggle *Use legacy device login* to *ON*. The *User Name* and *Password* boxes are displayed.

<!-- page 159 -->

**8.** Type the IP address, user name, and password for the device, then click *Next*. FortiManager probes the IP address on your network to discover FortiAnalyzer device details, including:

- IP address

- Host name

- Serial number

- Device model

- Firmware version (build)

- High Availability status

- Administrator user name

**9.** Configure the following settings if desired, and click *Next*:

| **Name** | Type a unique name for the device. The device name cannot contain spaces or special characters (optional). |
|---|---|

<!-- page 160 -->

| **Description** | Type a description of the device (optional). |
|---|---|

The wizard performs the following tasks:

- Compares the ADOM name and configuration as well as devices between FortiAnalyzer and FortiManager

- Verifies the devices in the *Device Manager* pane for FortiAnalyzer with the devices in the *Device* *Manager* pane for FortiManager If any discrepancies are found, information is displayed in the *Status* column, and you can resolve the discrepancies by clicking the *Synchronize ADOM and Devices* button.

The following table describes the different statuses:

| **Status** | **Description** |
|---|---|
| **FortiManager** **Only** | The device was located in FortiManager, but not FortiAnalyzer. If you proceed with the wizard, the device will be added to FortiAnalyzer too. |
| **FortiAnalyzer** **Only** | The device was located in FortiAnalyzer, but not FortiManager. If you proceed with the wizard, the device will be added to FortiManager too. The login and password for the device is required to complete the wizard. |
| **Sync** | The device was located in both FortiAnalyzer and FortiManager without any differences, and the wizard will synchronize the device between FortiManager and FortiAnalyzer. |
| **Mismatched** | The device was located in both FortiAnalyzer and FortiManager with some differences, and the wizard will synchronize the device settings between FortiManager and FortiAnalyzer to remove the differences. |

If the FortiManager ADOM does not exist on the FortiAnalyzer device, a warning is displayed. You can add the ADOM and devices to FortiAnalyzer by clicking the *Synchronize ADOM and Devices* button. **10.** Click *Synchronize ADOM and Devices* to continue. **a.** If you are synchronizing devices from FortiAnalyzer to FortiManager, type the IP address and login for each device, and click *OK* to synchronize the devices.

<!-- page 161 -->

**b.** After the devices successfully synchronize, click *OK* to continue. The devices, ADOM name, and ADOM version are synchronized between FortiAnalyzer and FortiManager. **11.** Click *Finish* to close the wizard. The FortiAnalyzer device is displayed on the *Device Manager* pane as a *Managed FortiAnalyzer*, and features from the FortiAnalyzer are enabled.

### Add an existing FortiAnalyzer using the wizard

**To add an existing FortiAnalyzer device to a new ADOM:**

**1.** Confirm that the FortiAnalyzer device supports the number of devices managed by FortiManager. **2.** Select the ADOM to which you want to add the device. **3.** Go to *Device Manager > Device & Groups*. **4.** Click the *Add Device* dropdown and select *Add FortiAnalyzer*. The wizard opens. **5.** Click the *Add Existing FortiAnalyzer* tab, and select the existing FortiAnalyzer from the dropdown. **6.** Click *Next*. FortiManager retrieves the device details from the local database.

**7.** Click *Synchronize ADOM and Devices* to continue. The devices, ADOM name, and ADOM version are synchronized between FortiAnalyzer and FortiManager. **8.** Click *Finish* to close the wizard.

### Adding FortiAnalyzer devices using a fabric connection

FortiManager does not recognize VM devices by default. In order to add a FortiAnalyzer-VM to FortiManager, you must first enable recognition of VM devices. See Enabling management of VM devices on page 128.

<!-- page 162 -->

**To add a remote FortiAnalyzer using a fabric connection:**

The following configuration is required in the FortiManager CLI before adding a FortiAnalyzer using a fabric connection:

```
config system csf
    set status enable
    set accept-auth-by-cert enable
end
```

In both the FortiAnalyzer and FortiManager CLI, under `config system interface`, the port's `allowaccess` setting must include `fabric`.

**1.** In the FortiAnalyzer, go to *Incidents & Alerts > Automation > Active Connectors*. **2.** Double-click the *FMG Connector*. The *Edit FortiManager Connector* pane displays. **3.** In the *FortiManager IP/FQDN* field, enter the IP of the FortiManager. **4.** Toggle the *Status* to *Enabled*. **5.** Click *OK* and wait for the connection. **6.** Once the connection status is *Pending Authorization*, click *Authorize*.

**7.** In the authorization page, select the ADOM to add the FortiAnalyzer to and click *Next*.

**8.** After authorizing, the FortiAnalyzer is added to FortiManager under *Device Manager > Device & Groups >* *Managed FortiAnalyzer*.

## Support for FortiAnalyzer HA

You can manage FortiAnalyzer HA via FortiManager. FortiManager retrieves the cluster member list and updates the information whenever it changes, including FortiAnalyzer HA failover or a change in members.

<!-- page 163 -->

**To enable support for FortiAnalyzer HA:**

**1.** Go to *Device Manager* > *Device and Groups*. **2.** Click the down arrow next to *Add Devices*. Select *Add FortiAnalyzer*. The Add FortiAnalyzer dialog opens.

**3.** From the *Add FortiAnalyzer* box, add FortiAnalyzer HA to FortiManager DVM by HA cluster's VIP, and click *Next*. The FortiAnalyzer HA is discovered with its HA status information. Click *Next* to continue.

FortiAnalyzer HA is added successfully. Click *Finish*.

**4.** In the tree menu, select *Managed FortiAnalyzer*. The device status icon is shown as the HA cluster and the SN is shown as the primary SN.

<!-- page 164 -->

FortiManager DVM gets an update after the failover on FortiAnalyzer in 300 seconds. Here, the previous primary "FAZ-VMTM20001379" becomes the secondary and the new primary is "FAZ-VMTM20001378".

You can get the HA status update immediately, select the FortiAnalyzer device and either click *Refresh Device* from the toolbar, or right-click and select *Refresh*.

**To check the DVM device list in the CLI:**

**1.** View the DVM device list once FortiAnalyzer HA is added to FortiManager:

```
diagnose dvm device list
```

It will have correct HA cluster information, including member list and role. **2.** View the DVM device list after the failover on FortiAnalyzer:

```
diagnose dvm device list
```

It will have the updated HA cluster information. The previous primary changes to secondary and vice versa.

### Viewing policy rules from logs

When a FortiAnalyzer is managed by a FortiManager, you can view the logs that the FortiAnalyzer unit receives.

In the *Log View* module, you can also view the policy rules by clicking a policy ID number.

See Add FortiAnalyzer or FortiAnalyzer BigData on page 155.

**To view policy rules:**

**1.** Go to *Log View > Logs > Fortinet Logs*. **2.** Select *Traffic*. **3.** Open the *Column Settings* menu in the table header row, and enable *Policy ID*. **4.** Click the number in the *Policy ID* column. The *View Policy* window is displayed, showing the policy rules. **5.** Click *Return* to close the window.

## Adding a VDOM to a managed FortiGate device

You can add a VDOM to a FortiGate by using the content pane or by using the device database. This topic describes how to use the content pane. For information on using the device database, see Device DB - System Virtual Domain on page 251.

The Multi VDOM mode allows you to create multiple VDOMs as per your license.

The number of VDOMs you can add is dependent on the device model. For more information, see the *Maximum Values Table* in the Fortinet Document Library.

<!-- page 165 -->

**To add a VDOM to a FortiGate device:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, click the group. The devices in the group are displayed in the content pane. **4.** In the content pane, right-click a device and select *Add VDOM*. The *Create New Virtual Domain* window opens.

**5.** Configure the following options, and click *OK*.

| **VDOM Name** | Type a name for the new virtual domain. |
|---|---|
| **Description** | Optionally, enter a description of the VDOM. |
| **Enable** | Select to enable the VDOM. |
| **Central SNAT** | Toggle *ON* to enable, and toggle *OFF* to disable. |
| **Operation Mode** | Select either *NAT* or *Transparent*. |
| **NGFW Mode** | Select either *Profile-based* or *Policy-based*. |
| **VDOM Type** | Select the VDOM type as either *Traffic* or *Admin*. For more information on VDOM types, see the FortiGate / FortiOS Administration Guide. |
| **Interface Members** | Click to select each port one by one. |
| **Management IP Address 1 /** **2** | Type the management IP addresses and network masks for the VDOM. This setting is only available when *Operation Mode* is *Transparent*. |
| **Gateway** | Type the gateway IP address. This setting is only available when *Operation Mode* is *Transparent*. |

<!-- page 166 -->

Kubernetes Service must be enabled on the server side for AWS, Azure, OCI and, GCP for Kubernetes to function for the particular cloud platform. Once the service is enabled, Kubernetes can be configured for the particular cloud platform in FortiManager.

## Device groups

When viewing a device group entry from the *Managed FortiGate* table on *Device Manager > Device & Groups*, the device group entry is displayed in an expanded hierarchical view and the device listings within the group entry are displayed by default.

You can collapse or expand the device group entry in the table. From the toolbar above the table, you can create, edit, and delete device groups.

**Maximum number of device groups**

The maximum number of device groups that can be created is the same as the maximum number of devices/VDOMs supported for your VM license or model. See the FortiManager data sheet on https://www.fortinet.com/ for information about the maximum number of supported devices/VDOMs for your VM license or device.

### Default device groups

When you add devices to FortiManager, devices are displayed in default groups based on the type of device. For example, all FortiGate devices are displayed in the *Managed FortiGate* group. You can create custom device groups.

### Adding custom device groups

You can create a custom device group and add devices to it.

**To add custom device groups:**

**1.** Go to *Device Manager > Device & Groups*. **2.** From the *Device Group* menu, select *Create New Group*. **3.** Enter a name for the group. A group name can contain only numbers (0-9), letters (a-z, A-Z), and limited special characters (- and _). **4.** Optionally, enter a description of the group. **5.** If you are using metadata variables you can click *Edit Variable Mapping* to specify the mapping value for each metadata variable in the ADOM. The mapping value will be applied to all devices in this device group. Devices that have been configured with a per-device value will use that value instead. See ADOM-level metadata variables on page 617. **6.** Add devices to the group as needed. Devices can also be added and removed after the group has been created. **7.** Click *OK* to create the group.

<!-- page 167 -->

FortiManager allows nested device groups. For example, you can create *Device Group A* and add it under *Device Group B*.

### Managing device groups

You can manage device groups from the *Device Manager > Device & Groups* pane. From the *Device Group* menu, select one of the following options:

| **Option** | **Description** |
|---|---|
| Create New | Create a new device group. |
| Edit Group | Edit the selected device group. You cannot edit default device groups. |
| Delete Group | Delete the selected device group. |

You must delete all devices from the group before you can delete the group. You must delete all device groups from an ADOM before you can delete an ADOM.

## Table view

On the *Device Manager > Device & Groups* pane, you can choose *Table View* from the toolbar to monitor devices. The *Table View* displays a list of managed devices in a view that resembles a table.

The table view includes a quick status bar, and you can customize the columns.

This section also includes the following topics:

- Using the quick status bar on page 168

- Viewing managed devices on page 168

- Viewing configuration status on page 170

- Viewing policy package status on page 171

- Editing device information

- Setting values for required meta fields on page 176

- Customizing columns on page 177

- Displaying Security Fabric topology on page 178

- Refreshing a device

- Using device group tree menus on page 179

- Installing VM licenses on managed devices on page 180 Viewing the status of templates in template group on page 181

- 

<!-- page 168 -->

### Using the quick status bar

You can quickly view the status of devices on the *Device Manager* pane by using the quick status bar, which contains the following donut charts:

- *Connectivity*

- *Device Config Status*

- *Policy Package Status*

- *FortiAP Status*

- *FortiSwitch Status*

- *Firmware Status*

- *FortiGuard License Status*

- *Upgrade Status*

- *Devices Managed by FMG Fabric Members*

- *HA Devices Status*

By default, the *Show Charts* toggle is enabled, and the quick status bar is displayed. You can choose which charts appear in the quick status bar by selecting them in the *Show Charts* dropdown. Alternatively, you can hide the quick status bar and all its charts by disabling the *Show Charts* toggle.

Mouse over the charts to see more information in a tooltip. Click a section of a chart to filter the charts and the device table by the selected information. You can apply multiple filters across the charts. Once filtered, a filter icon appears next to the chart title; click the filter icon to remove the filter.

**To view the quick status bar:**

**1.** Go to *Device Manager > Device & Groups*, and select a device group of authorized devices. The quick status bar is displayed above the table view. If it is not visible, enable the *Show Charts* toggle.

**To add or remove widgets from the quick status bar:**

**1.** Go to *Device Manager > Device & Groups*, and select a device group of authorized devices. **2.** Click the *Show Charts* dropdown in the toolbar. **3.** Select the widgets that will be included in the quick status bar, or click *Reset to Default*.

### Viewing managed devices

On the *Device Manager* pane in *Table View*, you can view all managed devices and access detailed status information.

You can customize what columns are displayed in *Table View*. See Customizing columns on page 177.

<!-- page 169 -->

**To view managed devices:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, click the device group name, for example, *Managed Devices*. The devices in the group are displayed in the content pane. The following columns are displayed. You can filter columns that have a Filter icon.

| **Device Name** | The name of the device and its connectivity status. |
|---|---|
| **Managed by SD-** **WAN Manager** | Displays if SD-WAN management is enabled or disabled for the device. See SD-WAN Devices on page 659. |
| **Auto-link Status** | Displays the auto-link status of model devices as either *Enabled* or *Disabled*. You can change the auto-link status by editing the device or by clicking on the status in the column and selecting *Disable Auto-link* or *Enable Auto-link*. |
| **Config Status** | Displays the status of the configuration for the managed device. For details, see Viewing configuration status on page 170. |
| **Host Name** | The host name for the device (available for managed devices). |
| **IP Address** | The IP address of the device. |
| **Platform** | The platform of the device (available for managed devices). |
| **Description** | Description of the device. |
| **HA Status** | The HA status of the device. |
| **Serial Number** | The serial number of the device. |
| **Controller Counter** | The number of each device type controlled by this device, such as FortiAPs and FortiSwitches. |
| **Management Mode** | Management mode of the device. |
| **Firmware Version** | Displays the version of the firmware currently installed on the managed device. If a vulnerability has been identified for the FortiGate firmware, a notification will display below the firmware version. Click the notification to review the details, including the *IR*, *Title*, *Severity*, and *CVE* for the vulnerability. Alternatively, click the notification in the banner to open the *Vulnerable* *Devices* pane where you can create a firmware template to upgrade the affected devices. See Creating firmware templates on page 395. |
| **Upgrade Status** | Displays whether a firmware upgrade is available for the managed device. |
| **Firmware Template** | Displays the name of the assigned firmware template. The firmware template specifies what firmware version should be installed on the device. |
|  | A status icon indicates whether the device is running the firmware version specified in the firmware template. |
| **Policy Package Status** | Displays the status of the policy package for the managed device. For details, see Viewing policy package status on page 171. Click on the policy package name to go to view and manage the package. See Managing policy packages on page 427. |
| **Provisioning Templates** | Displays one of the following: • The name of each assigned provisioning template. • The name of the assigned template group. Hover the mouse over the assigned template or group to display and access an edit option. |
| **FortiGuard License** | Status of the FortiGuard license for the device. |
| **Company/Organization** | The company or organization information. |
| **Contact Email** | Displays the email of a contact for the managed device. |
| **Contact Phone Number** | Displays the phone number of a contact for the managed device. |
| **Address** | Displays the geographical location of the managed device by address. |

<!-- page 170 -->

### Viewing configuration status

On the *Device Manager* pane, you can view the configuration status for managed devices.

For a description of other columns on the *Device Manager* pane, see Viewing managed devices on page 168.

**To view configuration status:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, click the device group name, for example, *Managed Devices*. The devices in the group are displayed in the content pane. The following table identifies the different config statuses.

| **Config Status** | **Icon** | **Description** |
|---|---|---|
| **Synchronized** | Green check | Configurations are synchronized between FortiManager and the managed device. |
| **Modified** | Yellow triangle | Configurations are modified on FortiManager and not synchronized between FortiManager and the managed device. |
| **Auto-update** | Green check | Configurations modified on the managed device are auto synced to FortiManager. |
| **Config Status** | **Icon** | **Description** |
| **Modified (recent auto-** **updated)** | Yellow triangle | Configurations are modified on FortiManager and configurations modified on the managed device are auto synced to FortiManager. |
| **Out of Sync** | Red X | Configurations are modified on the managed device and not synced to FortiManager. |
| **Conflict** | Red X | When one of the following happens: • Install failed • Configurations are modified on both FortiManager and the managed device, and not auto synced to FortiManager. |
| **Unknown** | Gray question mark | When one of the following happens: • Connection goes down • No revision is generated, like added model device |

<!-- page 171 -->

### Resolving a configuration in conflict

A config status in *Conflict* can be resolved by retrieving the configuration from the managed device or by re-installing FortiManager's stored configuration:

**1.** *Using the configuration from the Managed Device* **a.** Go to *Device Manager*, and select the managed device from the *Managed FortiGate* tree menu to enter the device database. **b.** On the *Dashboard > Summary* page, select the revision history icon in the *Configuration and Installation* widget. **c.** Select the revision from the managed device, and click *Retrieve Config*. The FortiManager will retrieve the selected revision from the managed device. See Device DB - configuration management on page 242. **d.** Once the configuration has been retrieved, re-import the policy to synchronize the policy package status between the managed device and FortiManager. See Import Configuration wizard on page 195. **2.** *Using the configuration from FortiManager*: **a.** Go to *Device Manager*, and select the managed device from the devices table. **b.** Select *Install > Install Wizard > Install Device Settings (Only)*. See Install device settings only on page 203. The device settings stored in FortiManager are installed on the managed device.

### Viewing policy package status

On the *Device Manager* pane, you can view the policy package status for managed devices.

For a description of other columns on the *Device Manager* pane, see Viewing managed devices on page 168.

<!-- page 172 -->

**To view policy package status:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, click the device group name, for example, *Managed Devices*. The devices in the group are displayed in the content pane. The following table identifies the different available policy package statuses.

| **Policy Package Status** | **Icon** | **Description** |
|---|---|---|
| **Imported** | Green check | Policies and objects are imported into FortiManager. |
| **Installed** | Green check | Policies and objects have been installed from FortiManager to the managed device. |
| **Modified** | Yellow triangle | Policies or objects are modified on FortiManager. |
| **Out of Sync** | Red X | Policies or objects are modified on the managed device. |
| **Unknown with policy** **package name** | Gray question mark | Configurations of the managed device are retrieved on FortiManager after being imported/installed. For example, when you retrieve a policy package after upgrading FortiOS, the policy package status changes to *Unknown*. |
| **Never Installed** | Yellow triangle | The assigned policy package is not the result of an import for this device, and the package has not been installed since it has been assigned to this device. |

### Editing device information

Use the *Edit Device* page to view and modify device settings. The information and options available on this page vary based on the device type, firmware version, and enabled features. Some settings are displayed only when FortiAnalyzer features are enabled.

For model devices added to FortiManager, additional fields are available before the LTP/ZTP process connects the model device to a real FortiGate.

<!-- page 173 -->

**To edit information for a device or model device:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the tree menu, select the device group. **3.** In the content pane, select the device or model device and click *Edit*, or right-click on the device and select *Edit*. The *Edit Device* pane displays.

**4.** View or modify the device settings, and click *OK*.

> **Device Settings**

| **Name** | Change the name of the device. |
|---|---|
| **Description** | Enter a description of the device. |
| **IP Address** | Change the IP address. |
| **Serial Number** | Displays the serial number of the device. For model devices added with a pre-shared key, this will show the device model. |
| **Firmware Version** | Displays the firmware version of the device. |
| **Admin User** | Change the administrator user name for the device. |

<!-- page 174 -->

> **Device Settings**

|  | If the FortiManager serial number is not specified for central management on FortiGate, the admin user/password specified here is used by FortiManager to login to the FortiGate. This also includes FortiManager geo-HA failover where the FortiGate may only have the primary FortiManager IP configured. This option is only available when editing a model device. Once the real FortiGate is connected, the admin name is no longer stored by the FortiManager. |
|---|---|
| **Password** | Change the administrator user password for the device. This option is only available when editing a model device. Once the real FortiGate is connected, the admin password is no longer stored by the FortiManager. |

> **Configurations**

| **Pre-Shared Key** | Enter the model device’s pre-shared key. |
|---|---|
| **Automatically link to real** **device** | Toggle *ON* to allow the model device to automatically link to the real device. • When enabled, the *Auto-link Status* of the model device will be displayed as *Enabled* in FortiManager's Device Manager. • When disabled, the *Auto-link Status* of the model device will be displayed as *Disabled* in FortiManager's Device Manager. Optionally configure the following additional settings: • **Enforce Device Configuration**: Enable to enforce the device configuration. The *Enforce Device Configuration* option allows auto- link to push changes to the FortiGate management interface during ZTP/LTP. When enabled, this option will provision the configuration to the real device, as is. Misconfiguration of the FortiGate management interface may cause the device to not be able to connect to the FortiManager. • **Retrieve Before Install**: Perform a retrieve operation before installation. |
| **ZTP Factory Reset** | When enabled, a factory reset will be performed on the real device following the firmware upgrade during the LTP/ZTP process. By default, the factory reset is performed using the `execute` `factoryreset-for-centralmanagement` command on FortiOS. This command resets all customized configurations except for central management settings. Optionally, you can create a *ZTP Factory Reset CLI Template* and assign it to the model device to use a specified command to retain additional settings, for example installed licenses and network configurations. See ZTP factory reset CLI template on page 382. |
| **Connected Interface** | Displays the name of the connected interface, if the connection is up. |

<!-- page 175 -->

> **Configurations**

| **Enforce Firmware Version** | Install the selected firmware version on the device. The *Firmware* *Version* shows the firmware that will be upgraded or downgraded on the device. You can select firmware images available on FortiGuard (FortiGuard Images) or the local FortiManager (Local Images). **Multi-step upgrades** By default, device firmware will be upgraded to the enforced version in a single step (for example, 7.4.6 > 7.6.4). Optionally, you can enable multi-step upgrades to allow the FortiGate to upgrade to the target version using multiple steps following the recommended upgrade path (for example, 7.4.6 > 7.6.3 > 7.6.4) with the following CLI commands: `config system global` `set multiple-steps-upgrade-in-autolink enable` `end` |
|---|---|

> **Multi-step upgrades** By default, device firmware will be upgraded to the enforced version in a single step (for example, 7.4.6 > 7.6.4). Optionally, you can enable multi-step upgrades to allow the FortiGate to upgrade to the target version using multiple steps following the recommended upgrade path (for example, 7.4.6 > 7.6.3 > 7.6.4) with the following CLI commands: `config system global` `set multiple-steps-upgrade-in-autolink enable` `end`

| **Allow Device to Download** **Image from FortiGuard** | When *Enforce Firmware Version* is enabled, you can enable this setting to allow the real FortiGate to download the firmware image directly from FortiGuard after auto-linking to FortiManager. When this option is disabled, the firmware image is first downloaded to FortiManager as a local copy (if not already available) and then distributed from the FortiManager to the FortiGate. |
|---|---|
| **Provisioning Templates** | Click to display the *Assign Provisioning Templates* dialog box. You can select one or more individual provisioning templates, or you can select a template group. |
| **Policy Package** | Select a policy package from the dropdown to assign a particular policy package to the device. |

> **HA**

| **HA Mode** | Displays whether the FortiGate unit is operating in stand-alone or high availability mode. |
|---|---|
| **Geographic Coordinate** | Displays the latitude and longitude of the device. Click *Show Map* to view and edit the device location. The default location is `0`,`0`. This field is used to display the location of the device on maps throughout the GUI. See also Google Map integration on page 46. |

<!-- page 176 -->

> **Meta Fields**

| **Meta Fields** | Displays default and custom meta fields for the device. Optional meta fields can be left blank, but required meta fields must be defined. See also Setting values for required meta fields on page 176. |
|---|---|
| **Company/Organization** | Optionally, enter the company or organization information. |
| **Contact Email** | Optionally, enter the contact email. |
| **Contact Phone Number** | Optionally, enter the contact phone number. |
| **Address** | Optionally, enter the address where the device is located. |

### Setting values for required meta fields

When a required meta field is defined for a device object, a column automatically displays on the *Device* *Manager* pane. The column displays the value for each device. When the required meta field lacks a value, an exclamation mark displays, indicating that you must set the value.

See also Meta Fields on page 1242.

**To set values for required meta fields:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** View the columns. In the following example, a column for each of the following required meta fields is displayed: *Address* and *storenumber*. A value of *148* is defined for one device, but no value is defined for the other device.

**4.** Right-click the device that lacks a value, and select *Edit*. The *Edit Device* pane displays. **5.** Under *Meta Fields*, complete the options labeled as *Required*, and click *OK*.

The value displays on the *Device Manager* pane.

<!-- page 177 -->

### Customizing columns

You can choose what columns display on the content pane for the *Device Manager > Device & Groups* pane.

Column settings are not available for all device types. The default columns also vary by device type.

You can filter columns that have a *Filter* icon. Column filters are not available for all columns.

The columns available in the *Column Settings* menu depends on features enabled in FortiManager. When the FortiAnalyzer feature set is disabled, all related settings are hidden in the GUI.

**To customize columns:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** Click the *Configure Table* icon, and select the columns you want to display.

### Apply filters to the Device Manager table

The FortiManager Device Manager includes filters that can be applied to columns in the device table. Multiple filters can be applied simultaneously.

**To apply filters to the Device Manager table:**

**1.** Go to *Device Manager*. **2.** Click the filter icon next to a column header. The *Filter* dialog option is displayed for the selected column.

- Filter options include *Contains*, *Exact Match*, and *Not* which can be applied to a keyword search.

- Filter suggestions are populated with identified values for the selected column below the search bar.

**3.** After the filter has been configured, click *Apply*. The filter icon color changes to indicate that a filter is applied to that column.

You can remove the filter on a column by clicking the filter icon and then clicking *Remove*.

<!-- page 178 -->

### Displaying Security Fabric topology

For Security Fabric devices, you can display the Security Fabric topology.

**To display the Security Fabric topology:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups* **3.** In the toolbar, select *Table View* from the dropdown menu, and click the *Devices Total* tab in the quick status bar. **4.** Right-click a Security Fabric device and select *Fabric Topology*. A pop-up window displays the Security Fabric topology for that device. If you selected *Fabric Topology* by right-clicking a device within the Security Fabric group, the device is highlighted in the topology. If you selected *Fabric Topology* by right-clicking the name of the Security Fabric group, no device is highlighted in the topology.

### Refreshing a device

Refreshing a device refreshes the connection between the selected devices and the FortiManager system. This operation updates the device status and the FortiGate HA cluster member information.

**To refresh a device:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, click the device group name, for example, *Managed Devices*. The devices in the group are displayed in the content pane. **4.** In the content pane, select a device. **5.** Select *More > Refresh Device*. The *Update Device* dialog box opens to show the refresh progress.

<!-- page 179 -->

### Using device group tree menus

In *Table View* when *Display Device/Group tree view in Device Manager* is enabled, the left tree menu displays devices under device groups, and you can right-click devices and access menu options.

By default, device group tree menu is enabled, and devices are displayed in the following groups in the tree menu:

- *Managed FortiGate*

- *Logging Devices*, if FortiAnalyzer Features are enabled

- *Unauthorized Devices*, if any unauthorized devices are present in the root ADOM

If you have created custom device groups, the custom groups and the devices they contain are displayed in the left tree menu too. See Device groups on page 166.

The following table identifies what menu options you can access when you right-click a device in the left tree menu:

| **Device Group** | **Right-Click Menu Options** |
|---|---|
| Managed Devices and custom groups | • Quick Install (Device DB) • Import Policy • Re-install Policy • Policy Package Diff • Edit • Delete • Grouping • Add VDOM • Run Script • Firmware Upgrade |
| Logging Devices | • Edit • Delete |
| Unauthorized Devices | • Authorize • Hide • Delete |

**To use device groups:**

**1.** Enable device groups: **a.** Go to *System Settings > Advanced > Advanced Settings*. **b.** Beside *Display Device/Group tree view in Device Manager*, select *Enable*, and click *Apply*. **2.** Go to *Device Manager > Device & Groups*. **3.** In the toolbar, select *Table View* from the dropdown menu. In the left tree menu, devices are displayed under device groups. **4.** In the left tree menu, right-click a device to access menu options.

<!-- page 180 -->

### Installing VM licenses on managed devices

You can install VM licenses on managed FortiGate and FortiWeb VMs using the FortiManager *Device Manager*, enabling management and replacement of license files without having to directly access the VM.

FortiManager retrieves the license information from a provided license file or FortiFlex configuration, and then provides the license to the managed device. Because the managed device gets the license information directly from FortiManager, this feature can be used to install licenses on VMs that are operating in an air-gapped environment.

The device manager supports VM license installation with two options:

- Installing licenses using a BYOL license file on page 180

- Installing licenses using the FortiFlex connector on page 180

### Installing licenses using a BYOL license file

**To install a FortiGate BYOL VM license file:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, make sure *Table View* is selected. **3.** Select a managed device from the table, and right-click on it to view the context menu. **4.** Select *Install VM License*. The *Install VM License* wizard opens. Select *License File*, and drag-and-drop your license file into the *Upload License File* field. **5.** You can preview the license file selected, and click *OK*.

### Installing licenses using the FortiFlex connector

When you are installing VM licenses using a FortiFlex connector, you must first configure the FortiFlex connector as well as created a *Configuration* and *Flex Entitlement* for the device on FortiFlex. See Creating FortiFlex connectors on page 953 and the FortiFlex documentation.

<!-- page 181 -->

**To install a FortiGate license using the FortiFlex connector:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, make sure *Table View* is selected. **3.** Select a managed device from the table, and right-click on it to view the context menu. **4.** Select *Install VM License*.The *Install VM License* wizard opens. **5.** Select *FortiFlex Connector*, and select the previously configured FortiFlex connector in the dropdown menu. **6.** Select a *FortiFlex Configuration*. Available configurations are pulled automatically from FortiFlex using the selected connector. **7.** Click *OK*.

After a license has been installed onto the device using FortiManager, the device will reboot to complete the installation.

**To install a FortiWeb license using the FortiFlex connector:**

**1.** Configure the FortiManager update service on port 443. For example:

```
config system interface
    edit <port>
        set ip <ip & netmask>
        set serviceaccess fgtupdates webfilter-antispam
        set update-service-ip <ip & netmask>
    next
end
```

**2.** Go to *Device Manager > Device & Groups*. **3.** In the toolbar, make sure *Table View* is selected. **4.** Select a managed device from the table, and right-click on it to view the context menu. **5.** Select *Install VM License*.The *Install VM License* wizard opens. **6.** Select *FortiFlex Connector*, and select the previously configured FortiFlex connector in the dropdown menu. **7.** Select a *FortiFlex Configuration*. Available configurations are pulled automatically from FortiFlex using the selected connector. **8.** Click *OK*.

After a license has been installed onto the device using FortiManager, the device will reboot to complete the installation.

### Viewing the status of templates in template group

The "Modified" status of the Provisioning Templates column provides details about changes to individual templates or group membership.

<!-- page 182 -->

**To view the status of templates within a template group:**

**1.** Go to *Device Manager > Provisioning Templates > Template Groups*, create a template group, and assign it to a device. **2.** Go to *Device Manager > Device & Groups* and view the *Template Group Status* in the *Provisioning* *Templates* column. When there are changes to the template group, the status is shown as *Modified*. **3.** Hover your mouse over the modified status to view a dialog that includes details about changes to the template group. The dialog displays the following information about templates: **a. Added**: This status is applied to each template that was added since the template group was assigned to the device.

**b. Deleted**: This status is applied to each template that was removed from the template group since it was assigned to the device.

<!-- page 183 -->

**c. Modified**: This status is applied to each template in the template group that was modified since it was added to the device.

**4.** The dialog can display a mix of statuses.

## Ring view

To prevent timeout, ensure *Idle Timeout* is greater than the widget's *Refresh Interval*. See Idle timeout on page 1358 and Settings icon on page 186.

On the *Device Manager > Device & Groups* pane, you can choose *Ring View* from the toolbar to monitor devices.

<!-- page 184 -->

The *Ring View* dashboard communicates the configuration status between FortiManager and managed devices.

The center of the *Ring View* dashboard includes a circular chart that automatically rotates to communicate configuration status about managed devices. You can control what information displays by using the following controls at the top of the widget:

| **Playing and** **Paused** | Click to start and pause the automatic rotation of the circle chart. |
|---|---|
| **Zoom in and out** | Use the *Zoom in* and *Zoom out* tools to enlarge and shrink areas of the circle chart. When zoomed in, use the scroll bar to move across the circle chart. |
| **Rotate Options** | Specify whether the chart automatically displays information about *Next Problematic* *Device* or *One by One*. |
| **Search Devices** | Select a device and display its information. |
| **Settings icon** | Change the settings of the widget. Widgets have settings applicable to that widget, such as how many of the top items to display, *Time Period*, *Refresh Interval*, and *Chart* *Type*. |
| **Remove widget** **icon** | Delete the widget from a predefined or custom dashboard. |

The *Ring View* dashboard includes the following information:

| **Overall Device** **Status** | A summary of the status of all devices. The following colors are used to communicate status: • Red indicates action is required now. • Orange indicates action is required soon. • Blue indicates no action is required. Each device is represented by a segment in the circle. Click each segment to display the following information about the selected device in the middle of the circle: |
|---|---|

<!-- page 185 -->

|  | • Host name • IP address • Firmware version Information about the following statuses of the selected device is also displayed on the right: • Connectivity status • Support Contracts • Licenses • Configuration Status and Policy Package Status The colored rings in the circle correspond to the status information on the right. The outer ring in the circle corresponds with the *Connectivity* status. The second most outer ring corresponds to the *Supports Contracts* status, and so on. |
|---|---|
| **Require Action** | The number of devices that require configuration changes. The number is displayed in a red box. |
| **Will Soon Require** **Action** | The number of devices that will require configuration changes in the near future. The number is displayed in an orange box. |
| **Total Number of** **Devices** | The total number of devices displayed on the dashboard. The number is displayed in a blue box. |
| **Connectivity** | Displays the connectivity status for the selected device. Click the *Connectivity* link to display the selected device on the *Device Manager > Device & Groups* pane. |
| **Support Contracts** | Displays the expiration date of the support contracts for the selected device. Click the *Support Contracts* link to display the selected device on the *Device Manager > License* pane. |
| **Licenses** | Displays the expiration date of the licenses for the selected device. Click the *Licenses* link to display the selected device on the *Device Manager > License* pane. |
| **Configuration** **Status** | Displays the configuration status for the selected device. Click the *Configuration* *Status* link to display the selected device on the *Device Manager > Device & Groups* pane. |
| **Policy Package** **Status** | Displays the policy package status for the selected device. Click the *Policy Package* *Status* link to display the selected device on the *Device Manager > Device & Groups* pane. |

### Using the monitors dashboard

FortiView monitors contain widgets that provide network and security information. Use the controls in the dashboard toolbar to work with a dashboard.

| **Add Widget** | Add widgets from the list available. |
|---|---|
| **Edit Layout** | Remove, resize, or move widgets on a predefined dashboard. |
| **Devices** | Select the devices to include in the widget data. |
| **Time Period** | Select a time period from the dropdown menu, or set a custom time period. |
| **Dark Mode** | Enable/disable dark mode. Dark mode shows a black background for the widgets in the dashboard. |
| **Refresh** | Refresh the data in the widgets. |
| **Hide Side-menu or** **Show Side-menu** | Using the main toolbar, you can hide or show the tree menu on the left. In a typical SOC environment, the side menu is hidden and dashboards are displayed in full screen mode. |

<!-- page 186 -->

Use the controls in the widget title bar to work with widgets.

| **Settings icon** | Change the settings of the widget. |
|---|---|

### Customizing the monitors dashboard

You can add any widget to a custom or predefined dashboard. You can also move, resize, or remove widgets. You cannot rename or delete a predefined dashboard. To reset a predefined dashboard to its default settings, open the dashboard and click *Edit Layout > Reset Layout*.

**To create a dashboard:**

**1.** In *FortiView*, click the menu icon for *Custom Views*. Mouse-over *Custom Views* to display the menu icon. **2.** From the shortcut menu, click *Create New*. **3.** Specify the *Name* and whether you want to create a blank dashboard or use a template. If you select *From Template*, specify which predefined dashboard you want to use as a template. **4.** Click *OK*. The new dashboard appears in the tree menu. **5.** Select widgets to include on the dashboard, and click *Save Changes*.

**To add a widget:**

**1.** Select the predefined or custom dashboard where you want to add a widget. **2.** Click *Add Widget* to see a list of available widgets. Select the widget(s) you would like to add. **3.** When you have finished adding widgets, click *Save Changes* to close the *Add Widget* pane.

## Map view

On the *Device Manager > Device & Groups* pane, you can choose *Map View* from the toolbar to monitor devices.

The *Map View* displays the location of managed devices on Google Maps. With *Map View* you view and configure the location of FortiGate devices on the map. You can also manage devices directly from *Map View*.

**To monitor devices from Map View:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Map View* from the dropdown menu. **3.** Map view shows device location on Google Maps, and a combined status in Green, Orange, and Red colors.

<!-- page 187 -->

- Green - Shows devices are healthy. The policy package configuration and device configuration are in sync.

- Orange - Shows a warning status. The device configuration status or policy package configuration status is *Out of Sync*. Or, there is no policy imported or no policy package installed.

- Red - Shows an error status. Copy has failed, installation has failed or device connection is down.

### Positioning devices on the map

On *Map View*, you can position devices on the map to assign an address to each device. You can also filter the view to display only devices with unknown locations to help you position those devices on the map.

**To position devices on the map:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Map View* from the dropdown menu. **3.** On the right pane, click a device on a small map.

<!-- page 188 -->

The *Edit Address* page opens and displays the Geographic Coordinate and Address of each managed device. The device whose map was selected is highlighted by default. **4.** In the *Enter a location* box, type the city name, and select the appropriate result. The device is positioned in the city on the map.

**5.** On the map, drag the device to the desired location in the city. **6.** Select the *Show Unpositioned Devices* to display only devices with an unknown location and position them.

**7.** Click *Close*.

### Viewing device details

On *Map View*, you can view device configuration status and policy package status. You can also right-click a device to display a menu and run various operations.

<!-- page 189 -->

**To view device details:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Map View* from the dropdown menu. **3.** For the device, click *View Details*.

**4.** Right-click the device to display a menu of options and run various operations such as *Quick Install*, *Install* *Wizard*, *Import Policy*, *Re-install Policy*, *Policy Package Diff*, *Edit*, *Refresh Device*, *Add VDOM*, and *Run* *Script*.

### Viewing problematic devices

On *Map View*, you can filter the display to view only devices with problematic statuses.

<!-- page 190 -->

**To view problematic devices:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Map View* from the dropdown menu. **3.** Select the *Show Problematic Devices Only* checkbox. Only problematic devices are displayed on the map, and the right pane identifies problematic devices with *Orange* or *Red* status.

## Folder view

On the *Device Manager > Device & Groups* pane, you can choose *Folder View* from the toolbar to monitor devices. The *Folder View* lets you organize devices within a tree menu. In *Folder View* , you can create, nest, and move folders in the tree menu. You can also move devices between folders.

In *Folder View*, you can also view in one pane each managed FortiGate and all access devices connected to the FortiGate, such as FortiAPs, FortiSwitches, and FortiExtenders. You can view the firmware version installed on each device, and you can assign a firmware template to the FortiGate that also includes firmware for access devices, such as FortiAPs, FortiSwitches, and FortiExtenders.

See also Firmware templates on page 394.

*Folder View* is not available when the ADOM device mode is set to *Advanced*. See ADOM device modes on page 1194.

**To access Folder View:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Folder View* from the dropdown menu

By default, all the devices are placed under *Unassigned Devices* in the tree menu.

<!-- page 191 -->

**3.** From the *Display Options* menu, choose from the following options:

- *Fabric View*: Indents attached devices, such as FortiSwitch and FortiAP devices, under the FortiGate to which they are attached in a Security Fabric.

- *Flat View*: Displays the list of devices in alphabetical order by name.

- *Device Type View*: Displays the list of devices by device type, such as FortiGate, FortiAP, and FortiSwitch. **4.** (Optional) Assign a firmware template. **a.** Right-click a FortiGate, and select *Assign Firmware Template*. The *Assign Firmware Template* dialog box is displayed.

**b.** In the *Devices* list, select one or more devices. **c.** In the *Firmware Template* list, select a firmware template, and click *OK*. A firmware template can include firmware for FortiGate as well as access devices, such as FortiAP, FortiSwitch, and FortiExtender. The firmware template is assigned to the selected devices.

<!-- page 192 -->

### Creating folders

### To create folders:

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Folder View* from the dropdown menu. Folder view is displayed. **3.** Beside the *Search* bar, click *+*.

Alternately, right-click *Unassigned Devices*, and select *Create New Folder*.

The *Create New Folder* dialog box opens.

**4.** In the *Name* box, type a name for the folder, for example, `folder1`, and click *OK*. The new folder is created and visible in the tree menu.

Add FortiGates directly to a folder by selecting devices from the *Available Entries* list in the *Create New Folder* dialog.

### Nesting folders

The new *Folder View* supports nested folders.

<!-- page 193 -->

**To create nested folders:**

**1.** In the tree menu, right-click the folder you intend to nest, and select *Create New Folder*. For instance, right-click the previously created named *folder1*, and select *Create New Folder*. The *Create New Folder* dialog opens. *In Folder* shows that the new folder will be created within *folder1*.

**2.** In the *Create New Folder* dialog, type a name for the folder, for example, `nested-folder`, and click *OK*. The *nested-folder* is created and displayed in the tree menu under the previously created *folder1*. Also, the folder and the FortiGates in the parent folder are displayed in the content pane.

### Moving devices between folders

**To move devices between folders:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Folder View* from the dropdown menu. **3.** In the tree menu, right-click the folder where the FortiGate is to be moved, and select *Edit*. The *Edit Folder* dialog opens.

<!-- page 194 -->

**4.** In the *Edit Folder* dialog, select the FortiGate to be moved from the *Available Entries* list, and click the right arrow to move it into the *Selected Entries* section, then click *OK*.

Alternatively, from the *Device & Groups* pane, select a FortiGate, drag and drop it on the folder to which you want to move it.

At any given time, a FortiGate can only be added to one folder.

### Moving folders

**To move a folder:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Folder View* from the dropdown menu. **3.** In the tree menu, right-click the folder you want to move, here nested-folder, and select *Move*. The *Move Folder* dialog opens.

<!-- page 195 -->

**4.** In the *Move Folder* dialog, under *In Folder*, select the destination folder, here folder2.

Click *OK*. The nested-folder moves, including folders and devices in it.

## Import Configuration wizard

You can use the *Import Configuration* wizard to import policies, objects, AP profiles, and FortiSwitch templates from managed devices to FortiManager.

This section contains the following topics:

- Importing policies and objects from managed devices on page 195

- Importing AP profiles and FortiSwitch templates on page 198

### Importing policies and objects from managed devices

The import policy wizard helps you import policy packages and objects from managed FortiGates as well as specify per-device or per-platform mappings for FortiGate interfaces. Default or per-device mapping must exist or the installation will fail.

**Best practice**

After initially importing policies from the device, make all changes related to policies and objects in *Policy & Objects* on the FortiManager. Making changes directly on the FortiGate device will require reimporting policies to resynchronize the policies and objects.

<!-- page 196 -->

**Supported ADOM versions**

See ADOM versions on page 1209 to determine which ADOM versions can import configurations from which device firmware versions.

**To import policy packages and objects:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, click the device group name. The devices in the group are displayed in the content pane. **4.** Right-click a device, and select *Import Configuration*. The *Import Device* dialog box is displayed. **5.** Select *Import Policy Package*, and click *Next*. The next screen is displayed.

**6.** Specify what policies and objects to import:

| **Policy Package Name** | (Optional) Type a name for the policy package. |
|---|---|
| **Overwrite** | Enable to overwrite the current package if one already exists. |
| **Folder** | (Optional) Select a folder on the dropdown menu. The default storage folder is *root*. |
| **Policy Selection** | Select *Import All* to import all policies. Select *Select Policies to Import* to select which policies and policy groups to import. |
| **Object Selection** | Select *Import only policy dependent objects* to import only policy dependent objects for the device. Select *Import all objects* to import all objects for the selected device. |

<!-- page 197 -->

**7.** Review detected policy blocks. Policy blocks installed on FortiGate devices can be imported to FortiManager. When importing policy blocks from FortiGate, FortiManager will detect the policy block and handle it as follows:

- **Exact match**: If the imported policy sequence exactly matches the sequence of policies from an existing policy block in the ADOM, FortiManager detects it as an exact match and imports the policies under the same existing policy block.

- **Exact match with modified content**: If the policy block policy content is modified on the FortiGate, but the policy sequence remains unchanged, FortiManager still detects it as an exact match and imports the policy block while overriding the existing content in FortiManager.

- **Sequence mismatch**: If the imported policy sequence does not match any existing policy block sequence in FortiManager, the policy block is not imported and a warning is displayed.

- **New policy block sequence detected**: When a device is moved to a new ADOM or added to another FortiManager, if the imported policy block sequence does not exist, FortiManager detects the new policy block sequence and prompts the administrator to enter policy block name before importing it. For more information, see Importing policy block configuration from FortiGate on page 549.

**8.** Specify mapping types for enabled FortiGate interfaces: When importing policies and objects from a device, all enabled interfaces require a mapping.

| **Device Interface** | Displays the enabled interfaces for the device for which you are importing policies. |
|---|---|
| **Mapping Type** | For each enabled device interface, select one of the following options: *Per-Device* or *Per-Platform*. |
| **Normalized Interface** | Displays the name of the normalized interface to which the device interface is mapped. |
| **Add mapping for all unused device interfaces** | Select to automatically create interface maps for unused device interfaces. |

<!-- page 198 -->

**9.** When finished mapping device interfaces, click *Next*. The next page displays any object conflicts between the device and FortiManager. **10.** If object conflicts are detected, choose whether to use the value from FortiGate or FortiManager, and click *Next*. The object page searches for dependencies, and reports any conflicts it detects. If conflicts are detected, you must decide whether to use the FortiGate value or the FortiManager value. If there are conflicts, you can select *View Conflict* to view details of each individual conflict. Duplicates will not be imported. You can click *Download Conflict File* to save a file of the conflicts to your hard drive. **11.** When finished managing object conflicts, click *Next*. A list of objects to be imported is displayed. **12.** Click *Next* to start the import process. When the import process completes, a summary page is displayed. You can click *Download Import Report*, and save the report file to your hard drive. Objects are imported into the common database, and the policies are imported into the selected package. **13.** Click *Finish* to close the wizard.

Importing the FortiClient EMS configuration from FortiGate is not supported. See Creating FortiClient EMS connectors on page 859.

### Importing AP profiles and FortiSwitch templates

You can import AP profiles and FortiSwitch templates using the Import configuration wizard. In order to import AP profile and FortiSwitch templates, central management must be enabled for the chosen ADOM.

**To import AP profiles and FortiSwitch templates:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, click the device group name. The devices in the group are displayed in the content pane. **4.** Right-click a device, and select *Import Configuration*. The *Import Device* dialog box is displayed. **5.** Select *Import AP Profiles or FortiSwitch Templates*, and click *Next*. The next screen is displayed. **6.** Select the access point and FortiSwitch profiles you want to import. In the AP profile list and FortiSwitch template list, you can keep or change the default names.

<!-- page 199 -->

**7.** Click *Next* to begin the import process. On the next page, the import progress bar is displayed along with any errors or warnings resulting from the import process.

**8.** After the import has successfully completed, imported AP profiles and FortiSwitch templates are visible in *AP Manager > WiFi Profiles > AP Profile* and *FortiSwitch Manager > FortiSwitch Templates* respectively.

## Install wizard

- To use the *Install Wizard* to install policy packages and device settings to one or more FortiGate devices, see Installing policy packages and device settings on page 200.

- To use the *Install Wizard* to install device settings only, see Install device settings only on page 203.

- To reinstall a policy package without using the *Install Wizard*, see Reinstall a policy package on page 435.

If auto-push is enabled, policy packages and device settings will be installed to offline devices when they come back online. See Creating ADOMs on page 1200 for information on enabling this feature.

FortiManager 7.4.1 and later supports partial installs using the JSON API.

<!-- page 200 -->

### Installing policy packages and device settings

You can use the *Install Wizard* to install policy packages and device settings to one or more FortiGate devices, including any device-specific settings for the devices associated with that package.

**To use the Install Wizard to install policy packages and device settings:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups*. **3.** In the toolbar, select *Install Wizard* or *Install > Install Wizard*.

<!-- page 201 -->

**4.** Select *Install Policy Package & Device Settings* and specify the policy package and other parameters. Click *Next*.

| **Policy Package** | Select the policy package from the dropdown list. |
|---|---|
| **Comment** | Type an optional comment. |
| **Create ADOM Revision** | Select the checkbox to create an ADOM revision. |

| **Revision Name** | Type the revision name. |
|---|---|
| **Revision Comments** | Type an optional comment. |

| **Schedule Install** | Select the checkbox to schedule the installation. For more information, see Schedule a policy package install (recurring or one- time) on page 437. |
|---|---|

| **One Time Schedule** | Select a date and time for the installation to occur. • **Date**: Click the date field and select a future date for the installation in the calendar pop-up. • **Time**: Select the hour and minute from the dropdown lists. |
|---|---|
| **Recurring Schedule** | Select a recurring schedule so that the Policy Package is installed based on the specified frequency. • **Recurrence**: Select the recurrence frequency as either *Daily*, *Weekly*, or *Monthly*. • **Start Date & Time**: Click the date field and select a future date for the installation in the calendar pop-up. Select the time field and select the hour and minute from the dropdown lists. • **End Date**: (Optional) Select the date for the recurring schedule to end. |

**5.** On the next page, select one or more devices or groups to install, and click *Next*.

- The select devices are validated. Validation includes validating the policy and object, the interface, and installation preparation. Devices with validation errors are skipped for installation. The validation results are displayed. If there are errors in validation, click the link in the error message to see the progress report with the error lines highlighted.

<!-- page 202 -->

- If enabled, a policy consistency check will be performed. Click *View Results* to view the results of the check, or *View Task Details* to view details of the task's status. See Perform a policy consistency check on page 441.

- If the number of policies exceeds a set threshold limit, a warning message will appear. By default, the threshold limit is disabled. It can be configured in the FortiManager CLI using the following command:

```
config system admin setting
       set object-threshold-limit <enable | disable>
       set object-threshold-limit-value <integer>
end
```

For more information, see the FortiManager CLI Reference in the Fortinet Document Library. **6.** (Optional) Click the *Install Preview* button to view a preview of the installation. You can view multiple devices at the same time.

- Click *Download* or *Download All* to download a text file of the installation preview details for the current device or all devices.

- Select a device from the tree menu to preview the installation on the chosen device.

<!-- page 203 -->

**7.** (Optional) Click the *Policy Package Diff* button to view the differences between the current policy and the policy in the device. See also Viewing a policy package diff on page 205.

**8.** When validation is complete, click *Install* or *Schedule Install* (if you selected *Schedule Install*). FortiManager displays the status of the installation and then lists the devices onto which the settings were installed and any errors or warning that occurred during the installation process. **9.** Click *Finish* to close the wizard.

### Install device settings only

You can use the *Install Wizard* to install device settings only to one or more FortiGate devices. The *Install Wizard* includes a preview feature.

<!-- page 204 -->

**To use the Install Wizard to install device settings only:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** In the toolbar, select *Install Wizard* or *Install > Install Wizard*. **3.** Select *Install Device Settings (only)* and if you want, type an install comment. Click *Next*.

**4.** In the *Device Settings* page, select one or more devices to install, and click *Next*. **5.** (Optional) Preview the changes: **a.** Click *Install Preview*. The *Install Preview* window is displayed. You have the option to download a text file of the settings. **b.** Click *Close* to return to the installation wizard. **6.** Click *Install*. FortiManager displays the status of the installation and then lists the devices onto which the settings were installed and any errors or warning that occurred during the installation process. You can click the *View History* and *View Log* buttons for more information. **7.** Click *Finish* to close the wizard.

### Out-of-Sync device

FortiManager is able to detect when the settings were changed on the FortiGate and synchronize back to the related policy and object settings. This allows you to know when the policy package is out-of-sync with what is installed on the FortiGate.

When a change is made to the FortiGate, FortiManager displays an out-of-sync dialog box.

Select the *View Diff* icon to view the changes between the FortiGate and FortiManager.

You can select to accept, revert the modification, or decide later.

<!-- page 205 -->

When accepting remote changes, all local configurations will be replaced by remote configurations. When reverting, the FortiGate will be reset to the latest revision.

You can view details of the retrieve device configuration action in the Task Monitor. See Task Monitor on page 1236.

### Viewing a policy package diff

You can view the difference between the policy package associated with (or last installed on) the device and the policies and policy objects in the device.

The connection to the managed device must be up to view the policy package diff.

**To view a policy package diff in Device Manager:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager> Device & Groups*. **3.** In the toolbar, select *Table View* from the dropdown menu. **4.** In the tree menu, click the device group name. The devices in the group are displayed in the content pane. **5.** Right-click a device and select *Policy Package Diff*. The *Policy Package Diff* window is displayed after data is gathered.

**6.** Beside *Policy*, click the *Details* link to display details about the policy changes. **7.** In the *Category* row, click the *Details* link to display details about the specific policy changes. **8.** Beside *Policy Object*, click the *Details* link to display details about the policy object changes. **9.** Click *Cancel* to close the window.

### Firewall policy reordering on first installation

On the first discovery of a FortiGate unit, the FortiManager system will retrieve the unit's configuration and load it into the Device Manager. After you make configuration changes and install them, you may see that the

<!-- page 206 -->

FortiManager system reorders some of the firewall policies in the FortiGate unit’s configuration file.

This behavior is normal for the following reasons:

- The FortiManager system maintains the order of policies in the actual order you see them and manipulate them in the GUI, whereas the FortiGate unit maintains the policies in a different order (such as order of creation).

- When loading the policy set, the FortiManager system re-organizes the policies according to the logical order as they are shown in the user interface. In other words, FortiManager will group all policies that are organized within interface pairs (internal -> external, port1 -> port3, etc.).

The FortiManager system does not move policies within interface pairs. It will only move the configuration elements so that policies with the same source/destination interface pairs are grouped together.

This behavior would only be seen:

- On the first installation.

- When the unit is first discovered by the FortiManager system. If using the FortiManager system to manage the FortiGate unit from the start, you will not observe the policy reordering behavior.

### Installing the device database

Configuring a FortiGate unit using the device database in FortiManager is very similar to configuring FortiGate units using the FortiOS GUI. You can also save the configuration changes to the configuration repository and install them to other FortiGate units at the same time.

This document does not provide detailed procedures for configuring FortiGate units. See the FortiGate documentation for complete information. The most up-to-date FortiGate documentation is also available in the Fortinet Document Library.

**To install the device database:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, select a device group. **4.** In the content pane, select a device. **5.** From the *Install* dropdown menu, select *Quick Install (Device DB)*. **6.** When the installation configuration is complete, click *Finish*. The configuration changes are saved to the FortiManager device database instead of the FortiManager repository represented by the *Revision History* window.

To view the history of the configuration installation, click the *View History* button in the *History* column to open the *Install History* dialog box. This can be particularly useful if the installation fails.

You can rename and reapply firewall objects after they are created and applied to a firewall policy. When you do so, the FortiManager system will: delete all dependencies, delete the object, recreate a new object with the same value, and recreate the policy to reapply the new object.

<!-- page 207 -->

## Firmware upgrade

On the *Device Manager > Device & Groups* pane, you can view the firmware installed on managed devices, and you can upgrade firmware for managed devices.

This section contains the following topics:

- Viewing installed firmware versions on page 207

- Upgrading firmware on page 207 Upgrading multiple firmware versions on FortiGate on page 211

- 

- Upgrading firmware using images from FortiGuard on page 213

- Viewing the firmware upgrade status on page 214

### Viewing installed firmware versions

You can view the installed firmware version for all managed devices in a group.

**To view installed firmware versions:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, select the device group name, for example, *Managed FortiGate*. Devices in the group are displayed in the content pane. **4.** View information in the *Firmware Version* column.

### Upgrading firmware

From the *Device Manager* pane, you can update firmware for managed devices.

You can choose to set up the firmware upgrade using a Firmware Template or a custom per-device upgrade. See Firmware templates on page 394.

<!-- page 208 -->

When workspace is enabled, you must lock a device (or ADOM) to allow firmware upgrade.

The FortiGate device requires a valid firmware upgrade license. Otherwise a *Firmware Upgrade License Not* *Found* error is displayed.

When *Boot to Alternate Partition After Upgrade* is selected, the inactive partition will be upgraded.

FortiGate devices must have a valid Firmware & General Updates (FMWR) contract in order for firmware updates to be performed through FortiManager. This applies to firmware images from FortiGuard and images that are manually uploaded to FortiManager. When a FortiGate device is added to the FortiManager, a 24 hour grace period is provided in which firmware updates can be applied without a license to allow time for the FMWR contract information to synchronize from FortiCare. FortiManager expects the managed device to be on the same FortiCloud account, or have the device serial number added in FortiGuard's auth list.

**To upgrade firmware for managed devices:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, select the device group name, for example, *Managed FortiGate*. Devices in the group are displayed in the content pane. **4.** Select one or more devices, and select *Firmware Upgrade* from the *More* menu. The *Device Firmware Upgrade* dialog box opens.

<!-- page 209 -->

**5.** Configure the following settings, then click *OK*:

| **Schedule Upgrade** | View scheduled upgrades. This option is only displayed when selecting one device. You can select an entry in the table and click *Cancel* *Schedule* to cancel the scheduled upgrade. |
|---|---|
| **Setup Firmware Upgrade** | Configure the firmware upgrade method using a Firmware Template or a Custom firmware upgrade configuration. |

| **Firmware** **Templates** | Click the *Firmware Templates* dropdown to select an existing firmware template, or click the *Create New* icon to create a new firmware template for use. See Creating firmware templates on page 395 The upgrade will start based on the schedule configured in the template or when the upgrade is manually started. See Upgrading devices now on page 402. |
|---|---|
| **Custom** | Select a firmware version to upgrade to in the *Upgrade To* field. Once a firmware version is selected, the following additional options are displayed: **Boot from** Applies only to FortiGates. |

| **Boot from** | Applies only to FortiGates. |
|---|---|
> **Alternate** **Partition After** **Upgrade** Select to upgrade the inactive partition. Clear to skip the inactive partition during upgrade. Selecting this option causes the device to reboot twice during the upgrade process: first to upgrade the inactive partition, and second to boot back into the active partition. **Let Device** **Download** **Firmware from** **FortiGuard** Select to have the device download the firmware from FortiGuard for the upgrade. Clear to have the device download the firmware from FortiManager. **Upgrade Path** Select one of the following options: • *Skip All Intermediate Steps in Upgrade Path* *If Possible*: Select to skip some builds in an upgrade path. • *Follow The Recommended Upgrade* *Path*: Select to install all builds in an upgrade path. The *Follow The Recommended* *Upgrade Path* feature is not supported when FortiManager is operating in a closed network. Each image in the path must instead be imported to FortiManager and manually pushed to the managed devices in the correct order. You can view the recommended upgrade path at support.fortinet.com. **Only upgrade** **FortiGate** **Clusters with all** **members up** When enabled, if any HA secondary node is down, the firmware upgrade will be skipped for the HA cluster. **Schedule** **Upgrade** Configure a schedule for the firmware upgrade in hours or by specifying a date/time.
| **Alternate** **Partition After** **Upgrade** | Select to upgrade the inactive partition. Clear to skip the inactive partition during upgrade. Selecting this option causes the device to reboot twice during the upgrade process: first to upgrade the inactive partition, and second to boot back into the active partition. |
|---|---|
| **Let Device** **Download** **Firmware from** **FortiGuard** | Select to have the device download the firmware from FortiGuard for the upgrade. Clear to have the device download the firmware from FortiManager. |
| **Upgrade Path** | Select one of the following options: • *Skip All Intermediate Steps in Upgrade Path* *If Possible*: Select to skip some builds in an upgrade path. • *Follow The Recommended Upgrade* *Path*: Select to install all builds in an upgrade path. The *Follow The Recommended* *Upgrade Path* feature is not supported when FortiManager is operating in a closed network. Each image in the path must instead be imported to FortiManager and manually pushed to the managed devices in the correct order. You can view the recommended upgrade path at support.fortinet.com. |

> The *Follow The Recommended* *Upgrade Path* feature is not supported when FortiManager is operating in a closed network. Each image in the path must instead be imported to FortiManager and manually pushed to the managed devices in the correct order. You can view the recommended upgrade path at support.fortinet.com.

| **Only upgrade** **FortiGate** **Clusters with all** **members up** | When enabled, if any HA secondary node is down, the firmware upgrade will be skipped for the HA cluster. |
|---|---|
| **Schedule** **Upgrade** | Configure a schedule for the firmware upgrade in hours or by specifying a date/time. |

| **Firmware Upgrade History** | View the firmware upgrade history for the selected device. This option is only displayed when selecting one device |
|---|---|

<!-- page 210 -->

FortiManager checks the FortiGate disk before upgrading. If the check fails, a message indicates the failure, and the upgrade is not performed.

If the check passes, the upgrade proceeds.

<!-- page 211 -->

FortiOS devices cannot be upgraded to a version that is higher than the FortiManager that is managing them. This rule is applicable only for major and minor versions. For example, FortiManager 6.2.0 cannot upgrade FortiOS devices to 6.4.0 or 7.0.0. When trying to upgrade FortiOS devices to a version higher than FortiManager, the upgrade process cannot be completed and a warning is shown. When upgrading FortiGate devices to a firmware version that is not part of the upgrade path (shown by the green check mark), the warning *The firmware version is not on firmware upgrade path of* *selected devices. Upgrading the image may cause the current syntax to break.* is shown. Click *Upgrade to Recommended X.X.X* which shows the recommended version, or *Continue* to upgrade to the selected version. A warning is also shown when upgrading FortiGate devices to a custom firmware.

### Disable FortiGate disk check on upgrade

The disk on the FortiGate is checked automatically before upgrade. To disable the disk check, run the `set` `check-fgt-disk disable` command from the CLI.

**To disable disk check:**

Disable disk check by using the CLI:

```
config fmupdate fwm-setting
   (fwm-setting)# set check-fgt-disk disable
```

The default setting is `enable`, which will check the FortiGate disk before upgrading FortiOS.

The following diagnose commands are also available for `diagnose fwmanager`:

- `show-dev-disk-check-status`:  Shows whether a device needs a disk check.

- `show-grp-disk-check-status`:  Shows whether device in a group needs a disk check.

In addition, when you log into FortiOS by using the CLI, you will be informed if you need to run a disk scan, for example:

```
$ ssh admin@193.168.70.137
WARNING: File System Check Recommended! Unsafe reboot may have caused inconsistency in disk
      drive.
It is strongly recommended that you check file system consistency before proceeding.
Please run 'execute disk scan 17'
Note: The device will reboot and scan during startup. This may take up to an hour
```

### Upgrading multiple firmware versions on FortiGate

When using FortiManager to upgrade firmware on FortiGate, FortiManager can choose the shortest upgrade path based on the FortiGate upgrade matrix. In a multi-step firmware upgrade, each upgrade is a subtask. You can also enable the option to skip all intermediate steps in an upgrade path when available. See Upgrading firmware on page 207.

You can use the FortiManager GUI to review the shortest upgrade path. You can also use the CLI to view and check the shortest upgrade path for a managed device by using the `diagnose fwmanager` command.

<!-- page 212 -->

In this example, the device (ID 210) is on version 7.2.4 and the administrator wants to upgrade it to version 7.4.3. Using the `diagnose fwmanager` command, they are able to see the upgrade path in the CLI:

```
diagnose fwmanager show-dev-upgrade-path 210 7.4.3
    Enterprise_Second_Floor(210): ->7.2.4-b1396-F ->7.4.1-b2463-F ->7.4.3-b2573-F
```

It is recommended to also check that the upgrade path for FortiGate reported by FortiManager matches the upgrade path reported on the FortiCloud FortiCare portal for FortiGate devices.

**To upgrade multiple firmware versions using the GUI:**

**1.** Configure the firmware upgrade for the device in the Device Manager. See Upgrading firmware on page 207 and Firmware templates on page 394. **2.** When the upgrade begins, each firmware upgrade in the path is listed as a subtask.

When all the subtasks reach a status of 100%, the upgrade completes.

<!-- page 213 -->

**3.** When the upgrade completes, click *Close*.

### Upgrading firmware using images from FortiGuard

FortiManager retrieves firmware for managed devices from FortiGuard, and you can choose to use the images to upgrade firmware on managed devices.

**To upgrade firmware using images retrieved from FortiGuard:**

**1.** Configure the firmware upgrade for the device in the Device Manager. See Upgrading firmware on page 207 and Firmware templates on page 394. **2.** When selecting a version to upgrade to, the *Device Firmware Upgrade* dialog box displays a list of available firmware releases from FortiGuard.

<!-- page 214 -->

**3.** Under *Upgrade Options*, enable *Let Device Download Firmware from FortiGuard*. **4.** Click *OK*. When the upgrade process begins, the upgrading device will download the firmware image directly from FortiGuard.

**5.** Click *Close*.

### Viewing the firmware upgrade status

You can view the status of firmware upgrades from the *Firmware Upgrade Progress* window.

<!-- page 215 -->

The Firmware Upgrade Progress window displays the current upgrade status of all devices in the ADOM. By default, the update interval is set to 10 seconds, and this can be manually changed using the *Edit Update* *Interval* option.

**To view the firmware upgrade status:**

**1.** If you are using ADOMs, select the appropriate ADOM. **2.** Go to *Device Manager*. **3.** Select *More > Upgrade Status* from the toolbar. The Firmware Upgrade Status window appears:

- The table displays the current *Firmware Version*, *Status*, *Progress*, and *Upgrade Path* for each device in the ADOM.

- When an upgrade is in progress, you can select the upgrading device from the table and click *View* *Progress Details*. The progress report displays details about the upgrade tasks being performed, including downloading the image from FortiManager or FortiGuard.

- By default, the table is refreshed every 10 seconds. You can manually refresh the table by clicking *Refresh*, or change the update interval by clicking *Edit Update Interval*.

## Device database (DB)

FortiManager maintains a device database for each managed device, and you can access the device database for each device.

The device database is used to view and monitor information about individual devices. You can also use the device database to configure individual devices.

This section contains the following topics:

- Displaying the device database on page 216

- Choosing feature visibility for devices on page 217

- Using the CLI console for managed devices on page 219

- Viewing and managing LTE modems on page 220

- Preview the JSON request or CLI script for changes in the device database on page 221

<!-- page 216 -->

### Displaying the device database

When the FortiAnalyzer feature set is enabled, the *All FortiGates* device group is replaced with *Managed Devices* and *Logging Devices*. Managed devices include FortiGate devices, which are managed by FortiManager, but do not send logs. Logging devices include FortiGate devices, which are not managed, but do send logs to FortiManager.

**To display the device database:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the toolbar, select *Table View* from the dropdown menu. **3.** In the tree menu, select the device group. The list of devices in the group are displayed. **4.** Take one of the following actions:

- In the left tree menu, click a device.

- In the content pane, double-click a device.

- In the content pane, select a device, and select *Configuration* from the *More* menu. The device database is displayed. By default the *Dashboard > Summary* pane is displayed.

Use the menu to access the following menus:

| **Dashboard** | By default, the device database includes the following dashboards: • *Summary* • *Security Monitors* • *Network Monitors* You can also create and copy custom dashboards. |
|---|---|
| **Network** | View network panes including Interfaces, *DNS*, *IPAM*, *SD-WAN*, and *Static* *Routes*. |
| **VPN** | View VPN panes including *IPsec Phase 1* and *IPsec Phase 2*. |
| **System** | View system panes including *Administrators*, *Admin Profiles*, *Settings*, *SNMP*, and *Replacement Messages*. |
| **Log & Report** | View log and report panes including *Log Settings*. |
| **CLI Configurations** | View CLI configurations. |
| **Feature Visibility** | By default, some of the menu items are hidden. Click *Feature Visibility* to choose what menu items to hide and display. See Choosing feature visibility for devices on page 217. |

<!-- page 217 -->

For information on configuring FortiGate settings, see the *FortiOS Administration Guide*.

### Choosing feature visibility for devices

You can choose what settings to hide and display in the device database, allowing you to hide settings that you don't use and display settings that you do use.

By setting the global feature visibility options, you are specifying what options to hide and display for all device databases, and you can customize individual device databases as needed.

When ADOMs are enabled, the global feature visibility applies to all devices in the ADOM, letting you specify different global feature visibility for each ADOM.

**To specify global feature visibility for all devices in an ADOM:**

**1.** Go to the device database. See Displaying the device database on page 216. The *Dashboard* for the device database is displayed. **2.** In the left pane, click *Feature Visibility*. The *Feature Visibility* dialog box is displayed.

<!-- page 218 -->

**3.** Select *Global Feature Visibility*, and then select the checkboxes for the items you want to display, and clear the checkboxes for the items you want to hide. The selections apply to all devices. When ADOMs are enabled, the selections apply to all devices in the ADOM.

The available options depend on the ADOM version.

Select *Check All* at the bottom of the window to select all content panels. Select *Reset to Default* at the bottom of the window to reset all of the selected panels to the default settings. **4.** Click *OK*.

**To customize feature visibility for a device:**

**1.** Go to the device database. See Displaying the device database on page 216. The *Dashboard* for the device database is displayed. **2.** In the left pane, click *Feature Visibility*. The *Feature Visibility* dialog box is displayed. **3.** Select *Customize*, and then select the checkboxes for the items you want to display on the toolbar, and clear the checkboxes for the items you want to hide from the toolbar. The selections apply only to the device.

<!-- page 219 -->

The available options depend on the device model and settings configured for that model.

**4.** Click *OK*.

### Using the CLI console for managed devices

You can access the CLI console of managed devices.

**To use the CLI console:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** On the *System Information* widget, in the *Operation* line, click *Connect to CLI via SSH*. The *Connect CLI via SSH* dialog box is displayed. **4.** In the *Admin Name* box, type your admin login, and click *OK*. The CLI console for the device is displayed. **5.** At the prompt, type your password, and press *Enter*. You are connected. You can cut (*CTRL+C*) and paste (*CTRL+V*) text from the CLI console. You can also use *CTRL+U* to remove the line you are currently typing before pressing *ENTER*. **6.** Click *Close* to exit.

<!-- page 220 -->

### Viewing and managing LTE modems

Using the device database, you can view the LTE monitor and configure LTE modem CLI configurations for managed FortiGate 3G4G devices.

### Using the LTE Modem widget

The *LTE Modem* widget can be viewed by adding the LTE Modem widget to a device database dashboard. The *LTE Modem* widget includes data about SIM slots, data plan usage, data plan limits, plan overage status, and the plan refresh time.

**To view the LTE monitor in the device dashboard:**

**1.** Go to *Device Manager > Devices & Groups*. **2.** Double click on the 3G4G FortiGate from the device table. **3.** On a *Dashboard* page (For example *Dashboard: Summary*), click *Add Widget*. **4.** Click the add icon next to *LTE Modem*. **5.** The LTE Modem widget is added to the device database dashboard.

### Configuring the LTE modem

Detailed configurations to the LTE modem can be performed using the *lte-modem* CLI configuration window in the device database.

**To manage LTE modem configurations:**

**1.** Go to *Device Manager > Devices & Groups*. **2.** Double click on the 3G4G FortiGate from the device table. **3.** Go to CLI Configurations. The *lte-modem* page is available in the CLI configurations window, and it can be used to show and make

<!-- page 221 -->

detailed LTE modem configurations.

FortiManager also includes an LTE Modem monitor when managing FortiGate 3G4G devices. See LTE modem monitors on page 409

### Preview the JSON request or CLI script for changes in the device database

You can preview and copy the JSON API requests or CLI script for changes made in the device database.

**To preview the JSON request or CLI script for changes in the device database:**

**1.** Go to the device database and edit the device's configuration. **2.** At the bottom of the editor window, click *Preview*. **3.** In the *Preview* page, you can view the JSON API request.

- Click *Show* modified changes only to toggle between viewing the full JSON API request or modified changes only.

- Click *Copy to clipboard* to copy the JSON API request to your clipboard. **4.** Click the *CLI Script*tab to view the CLI script.

- Click *Copy to clipboard* to copy the CLI script to your clipboard.

## Device DB - Dashboard

Each dashboard contains widgets that you can use to monitor information about the device.

<!-- page 222 -->

You can add widgets to dashboards, create custom dashboards, and copy dashboards to other devices as needed.

- Adding widgets to dashboards on page 222

- Adding WAN Optimization Monitor, Cache Monitor, and Peer Monitor widgets to a dashboard example on page 227

- Creating custom system dashboards on page 222

- Copying custom system dashboards on page 223

- Enhanced asset details and identity monitoring on page 230

The *Dashboard* menu provides access to the following default dashboards:

- Summary dashboard on page 224

- Security Monitors dashboard

- Network Monitors dashboard

### Adding widgets to dashboards

**To add a widget to a dashboard:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** Select a dashboard from the Dashboard dropdown menu. **3.** Click *Add Widget*. The *Add Dashboard Widget* pane displays. **4.** Click the add icon next to the widgets you want to add to the dashboard, and click *Close*.

### Creating custom system dashboards

In the device database, the *Dashboard* menu contains several dashboards, and each dashboard contains several widgets. You can create custom dashboards and change the dashboard layout.

**To create custom dashboards:**

**1.** Go to the device database. See Displaying the device database on page 216.

**2.** From the settings icon , select *Create New* .

<!-- page 223 -->

The *Create New Dashboard* pane is displayed. **3.** In the *Dashboard Name* field, type a name, and click *OK*. The dashboard is created. **4.** Click *Add Widget* to select widget(s) for the dashboard, and click *Close*. The widgets are added to the dashboard. **5.** (Optional) Click the settings icon next to the dashboard name to *Rename*, *Remove*, or *Refresh* the dashboard.

You cannot remove the *Summary*, *Resource Usage*, and *Network Monitors* dashboards.

You cannot remove the default dashboards.

### Copying custom system dashboards

In the device database, you can copy custom dashboards to and from other devices/VDOMs. After copying a dashboard to or from another device/VDOM, it can be customized further on each device individually.

When copying dashboards to and from other devices/VDOMs, the target device's/VDOM's current dashboard configurations will be overwritten. You cannot copy a dashboard to or from devices on different ADOMs.

You can also copy custom dashboards from devices when adding a new device using discover mode, model devices, CSV file, or when authorizing a device. For example, see Adding online devices using Discover mode on page 102.

**To copy custom dashboards from another device:**

**1.** Go to the device database to copy the custom dashboard to. See Displaying the device database on page 216.

<!-- page 224 -->

**2.** From the settings icon for the *Dashboard* menu, select *Copy From Another Device*.

The *Copy From Device* pane is displayed. **3.** From the *From Device* dropdown, select a device to copy dashboards from, and click *OK*. A message asks you to confirm the action. **4.** Click *OK*. The dashboards are added to the device/VDOM with the same name and widgets as configured on the device/VDOM they were copied from.

**To copy custom dashboards to other devices:**

**1.** Go to the device database to copy the custom dashboard from. See Displaying the device database on page 216.

**2.** From the settings icon for the *Dashboard* menu, select *Copy To Other Device(s)*. The *Copy To Device* pane is displayed. **3.** From the *To Device* dropdown, select the devices to copy the dashboards to, and click *OK*. A message asks you to confirm the action. **4.** Click *OK*. The custom dashboard is now available on the select device(s)/VDOM(s). The dashboards have the same name and widgets as configured on the device/VDOM they were copied from.

If copying dashboards to and from VDOMs, the GUI will display VDOM instead of Device in the options and dialogs. For example, you will see *Copy From Another VDOM* instead of *Copy From* *Another Device*.

### Summary dashboard

The *Summary* dashboard widgets provide quick access to device information. The following widgets are available:

- System Information

- License Information

- Configuration and Installation

- Summary dashboard (available when the ADOM is in backup mode)

The following table provide a description of these dashboard widgets. Note that not all of the listed options will be available on every device.

<!-- page 225 -->

> **System Information**

| **Host Name** | The host name of the device. |
|---|---|
| **Serial Number** | The device serial number. |
| **IP Address** | The IP address of the device. |
| **Platform Type** | The platform type for the device. |
| **HA Status** | FortiGate HA configuration on FortiManager is read-only. Standalone indicates non-HA mode. Active-Passive, Active-Active indicates the device is operating in a cluster. |
| **System Time** | The device system time and date information. |
| **Uptime** | Displays the duration the device has been up. |
| **Firmware Version** | The device firmware version and build number. |
| **Hardware Status** | The number of CPUs and the amount of RAM for the device. |
| **Operation Mode** | Displays whether the device is in *NAT* or *Central NAT* operation mode. |
| **VDOM** | The status of VDOMs on the device. |
| **Operation** | Select one of the following: • *Connect to CLI via SSH* to connect to the CLI console of the device • *Reboot* to reboot the device • *Shutdown* to shut down the device |

> **License Information**

| **FortiCare Support** | The support contract information and the expiry date. The support contract includes the following: Registration, Hardware, Firmware, and Support Level e.g. Enhanced Support, Comprehensive Support. FortiManager does not retrieve *FortiCare Support* information when the device was added using *Add Model Device*, even when the device is registered to the same FortiCloud account. |
|---|---|

> FortiManager does not retrieve *FortiCare Support* information when the device was added using *Add Model Device*, even when the device is registered to the same FortiCloud account.

| **FortiGuard Services** | The contract version, issue date and service status. FortiGuard Services includes the following: Antivirus, Intrusion protection, Web filtering, Email Filtering, Outbreak Protection, and Industrial Security Service. |
|---|---|
| **VDOM** | The number of virtual domains that the device supports. |

> **Configuration and Installation**

| **Enforce Firmware Version** | The firmware version enforced on the device. The firmware version is enforced when FortiGate is connected to the network. Click the *Edit* icon to select the firmware version. You can also select the firmware version in the *Add Device* screen when adding a model device. For more information, see Adding offline model devices on page 115. |
|---|---|

<!-- page 226 -->

> **Configuration and Installation**

| **System Template** | The system template installed on the device. The system template is installed when FortiGate is connected to the network. Click the *Edit* icon to select the system template. You can also select the system template in the *Add Device* screen when adding a model device. For more information, see Adding offline model devices on page 115. |
|---|---|
| **Policy Package** | The policy package installed on the device. The policy package is installed when FortiGate is connected to the network. Click the *Edit* icon to select the policy package. You can also select the policy package in the *Add Device* screen when adding a model device. For more information, see Adding offline model devices on page 115. |
| **Database Configuration** | Select *View* to display the configuration file of the FortiGate unit. |
| **Total Revisions** | Displays the total number of configuration revisions and the revision history. Select *Revision History* to view device history. Select the revision history icon to open the *Revision Diff* menu. You can view the diff from a previous revision or a specific revision and select the output. |
| **Config Status** | The synchronization status with the FortiManager: • *Synchronized*: The latest revision is confirmed as running on the device. • *Out_of_sync*: The configuration file on the device is not synchronized with the FortiManager system. • *Unknown*: The FortiManager system is unable to detect which revision (in revision history) is currently running on the device. Select *Refresh* to update the Installation Status. |
| **Warning** | Displays any warnings related to configuration and installation status: • *None*: No warning. • *Unknown configuration version running on FortiGate: FortiGate* *configuration has been changed!*: The FortiManager system cannot detect which revision (in *Revision History*) is currently running on the device. • *Unable to detect the FortiGate version*: Connectivity error! • *Aborted*: The FortiManager system cannot access the device. |

> **Installation Tracking**

| **Device Settings** **Status** | • *Modified*: Some configuration on the device has changed since the latest revision in the FortiManager database. Select *Save Now* to install and save the configuration. • *UnModified*: All configuration displayed on the device is saved as the latest revision in the FortiManager database. |
|---|---|
| **Installation** **Preview** | Select the icon to display a set of commands that will be used in an actual device configuration installation in a new window. |
| **Last Installation** | The FortiManager system sent a configuration to the device at the indicated date and time. |

<!-- page 227 -->

> **Configuration and Installation**

| **Scheduled** **Installation** | A new configuration will be installed on the device at the indicated date and time. |
|---|---|

| **Script Status** | Select Configure to view script execution history. |
|---|---|

| **Last Script Run** | Displays the date when the last script was run against the managed device. |
|---|---|
| **Scheduled Script** | Displays the date when the next script is scheduled to run against the managed device. |

The information presented in the System Information, License Information, and Configuration and Installation Status widgets will vary depending on the managed device model.

### Adding WAN Optimization Monitor, Cache Monitor, and Peer Monitor widgets to a dashboard EXAMPLE

WAN Optimization Monitor, Cache Monitor, and Peer Monitor widgets can be added to a dashboard in the device database.

**To add Wan optimization, cache, and peer monitoring widgets to a dashboard:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the tree menu, double click a FortiGate under the Managed FortiGate or other device group to enter the device database. **3.** On your chosen dashboard, for example *Dashboard: Summary* or a custom dashboard, click *Add Widget*. The *Add Dashboard Widget* pane opens. **4.** In the *Add Dashboard Widget* pane, the following *WAN Opt & Cache* widgets can be added to the dashboard by selecting the add (+) icon next to each widget:

| **WAN Opt. Monitor** | The *Wan Opt. Monitor* shows how WAN optimization is reducing the amount of traffic on the WAN for each WAN optimization protocol by showing the amount of WAN and LAN traffic. If WAN optimization is being effective, the amount of WAN traffic should be lower than the amount of LAN traffic. |
|---|---|
| **Cache Monitor** | The *Cache Monitor* shows cache statistics (Hits, Miss, Bypass, and Non- cachable) in a graph. It also shows the protocol where the cache is made, which helps to determine the effectiveness of the cache. |
| **Peer Monitor** | The *Peer Monitor* lists all of the WAN optimization peers that a FortiGate unit can perform WAN optimization with. |

### Adding FortiView widgets to a dashboard EXAMPLE

You can add FortiView widgets to a dashboard in a device's configuration menu.

For more information, see the FortiGate/FortiOS Administration Guide.

<!-- page 228 -->

### FortiView Sessions

The FortiView Sessions widget displays *Top Sessions* by traffic source and can be used to end sessions.

**To add the FortiView Sessions widget to a dashboard:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the tree menu, double click a FortiGate under the Managed FortiGate or other device group to enter the device database. **3.** On your chosen dashboard, for example *Dashboard: Summary* or a custom dashboard, click *Add Widget*. The *Add Dashboard Widget* pane opens. **4.** In the *Add Dashboard Widget* pane, select the add (*+*) icon next to *FortiView Sessions* widget.

### FortiView Sources, applications, destinations, and policies

**To add FortiView sources, applications, destinations, and policies widgets to a dashboard:**

**1.** Go to the *Device Manager > Device & Groups*. **2.** In the tree menu, double click a FortiGate under the Managed FortiGate or other device group to enter the device database. **3.** Click the *Add Widget* button on a dashboard **4.** Add the *FortiView Sources*, *FortiView Applications*, *FortiView Destinations*, and *FortiView Policies* widgets by clicking the add option next to each widget name in the FortiView category. The FortiView widgets are displayed in the dashboard. You can use the FortiView widgets in the following ways:

- Depending on the device, you can choose different log device data sources and time frames from the dropdown menus at the top of each widget.

<!-- page 229 -->

- You can drill down on each row displayed in the widget's table. When you drill down, a new drawer is opened which includes additional information.

- If chart data is available, a line chart for *Bytes Sent* and *Bytes Received* is displayed. You can optionally toggle the chart's visibility by clicking *Show Charts*.

<!-- page 230 -->

- Click the *View Sessions* button in the drill down view to open a new drawer with all the FortiView sessions from the chosen row.

### Enhanced asset details and identity monitoring

Enhanced asset details and identity monitoring is supported in the Device Inventory widget to view assets information, create or ban IP/MAC addresses, disassociated wireless clients, and review vulnerability and risk scores.

<!-- page 231 -->

**To access asset details in the Device Inventory widget:**

**1.** Go to *Device Manager > Device & Groups* and select a device from the tree menu to view its configuration. **2.** In the *Device Inventory* widget, right-click on an asset in the table and select *Asset Details* from the context menu.

The *Device Inventory* widget can be added to a dashboard through the *Add Widget* feature.

The *Asset Details* menu is displayed. This menu includes additional information for enhanced visibility, diagnosis, and analysis, similar to FortiGate.

**3.** From the *Asset Details* menu, you can perform the following actions:

<!-- page 232 -->

**a.** Create MAC addresses.

**b.** Create IP addresses (IPv4 and IPv6)

<!-- page 233 -->

<!-- page 234 -->

**c.** Quarantine devices.

<!-- page 235 -->

**d.** Ban IP addresses.

<!-- page 236 -->

**e.** Create packet capture. This feature requires that the device is connected to a FortiSwitch.

<!-- page 237 -->

**f.** View vulnerabilities detected by *FortiClient* or *IoT/OT*. This feature requires that the device is connected to FortiClient EMS.

<!-- page 238 -->

**g.** Disassociate clients. This feature requires that the device is connected to a FortiAP.

<!-- page 239 -->

**h.** View the risk score. This feature requires that the device is connected to FortiClient and FortiClient EMS. To enable security insights and risk scores:

<!-- page 240 -->

**i.** On FortiAnalyzer, add FortiClient EMS and enable the FortiClient EMS playbooks.

**ii.** On FortiManager, add the FortiGate and FortiAnalyzer.

<!-- page 241 -->

**iii.** Go to the *Asset Details* menu for a device and select *Security Insights* to view security information including the risk score, detected vulnerabilities, and system properties.

<!-- page 242 -->

**iv.** Go to the *Device Manager* and view a device's configuration. The *Risk Score* is displayed for devices in the *Device Inventory* widget.

## Device DB - configuration management

FortiManager maintains a configuration repository to manage device configuration revisions. After modifying device configurations, you can save them to the FortiManager repository and install the modified configurations to individual devices or device groups. You can also retrieve the current configuration of a device or revert a device’s configuration to a previous revision.

This section contains the following topics:

- Checking device configuration status on page 243

- Viewing configuration revision history

- Viewing configuration settings on FortiGate on page 245

- Adding a tag to configuration versions on page 246

<!-- page 243 -->

- Downloading a configuration file on page 246

- Importing a configuration file on page 247

- Comparing different configuration files on page 247

- Reverting to another configuration file on page 248

### Checking device configuration status

In the *Device Manager* pane, when you select a device, you can view that device’s basic information under the *device dashboard*. You can also check if the current configuration file of the device stored in the FortiManager repository is in sync with the one running on the device.

If you make any configuration changes to a device directly, rather than using the FortiManager system, the configuration on the device and the configuration saved in the FortiManager repository will be out of sync. In this case, you can re synchronize with the device by retrieving the configuration from the device and saving it to the FortiManager repository.

You can use the following procedures when checking device configuration status on a FortiGate, FortiCarrier, or FortiSwitch.

**To check the status of a configuration installation on a FortiGate unit:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. The *Configuration and Installation Status* widget shows the following information:

> **Configuration**

| **Config Status** | Displays the synchronization status of the configuration with FortiManager. • *Synchronized*: The latest revision is confirmed as running on the device. • *Out_of_sync*: The configuration file on the device is not synchronized with the FortiManager system. • *Unknown*: The FortiManager system is unable to detect which revision (in revision history) is currently running on the device. • *Auto-update*: The configuration was changed directly on the FortiGate, and the changes were automatically retrieved to the FortiManager's device database. See: Auto-update and auto- retrieve on page 59. Click *Refresh* to update the synchronization status. |
|---|---|
| **Provisioning** **Template** | Displays the name of the selected provisioning templates. Click to add or edit selected provisioning templates. |

> **Revision**

| **Total Revisions** | Displays the total number of configuration revisions and the revision history. |
|---|---|

<!-- page 244 -->

|  | Click *Revision History* to view device history. For details, see Viewing configuration revision history on page 244. Click *Revision Diff* to compare revisions. For details, see Comparing different configuration files on page 247. |
|---|---|
| **Last Installation** | Displays the last installation’s date, time, revision number, and the person who did the installation. |
| **Device** **Configuration DB** | Click *View Full Config* to display the database configuration file of the FortiGate unit. Click *View Diff* to display the *Device Revision Diff* dialog box. |

### Viewing configuration revision history

The revision history repository stores all configuration revisions for a device. You can view the version history, view configuration settings and changes, import files from a local computer, compare different revisions, revert to a previous revision, and download configuration files to a local computer.

**To view the revision history of a FortiGate unit:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** In the *Configuration and Installation* widget, click the *Revision History* icon. In the *Configuration Revision History* dialog box is displayed. The toolbar contains the following buttons:

| **View Config** | View the configuration for the selected revision. |
|---|---|
| **View Install Log** | View the installation log for the selected revision. |
| **Revision Diff** | Show only the changes or differences between two versions of a configuration file. For details, see Comparing different configuration files on page 247. |
| **Retrieve Config** | View the current configuration running on the device. If there are differences between the configuration file on the device and the configuration file in the repository, a new revision is created and assigned a new ID number. |
| **More** | From the More menu, you can select one of the following: • Download Factory Default • Revert • Delete • Rename • Import Revision • Download Revision |

You can also right-click a revision to access the same options. The following columns of information are displayed:

<!-- page 245 -->

| **ID** | The revision number. Double-click an ID to view the configuration file. You can also click *Download* to save the configuration file. |
|---|---|
| **Date & Time** | The time and date when the configuration file was created. |
| **Name** | A name assigned by the user to make it easier to identify specific configuration versions. You can rename configuration versions. |
| **Created by** | The name of the administrator account used to create the configuration file. |
| **Installation** | Display the status of the installation. *N/A* indicates that the revision was not sent to the device. The typical situation is that the changes were part of a later revision that was sent out to the device. For example, you make some changes and commit the changes. Now you have a revision called ID1. Then you make more changes and commit the changes again. Then you have a revision called ID2, which also includes the changes you made in revision ID1. If you install revision ID2, then the status of revision ID1 becomes N/A. |
| **Comments** | Display the comment added to this configuration file when you rename the revision. |

### Auto-update revision merging

By default, revisions retrieved from FortiGate devices using auto-update are merged when multiple auto-updates are retrieved.

You can configure the FortiManager to separate each retrieved auto-update revision using the following CLI commands:

```
config system dm
    (dm)# set autoupdate-merge-revision
        disable
                   Disable auto-update merging.
        enable
                   Enable auto-update merging.
```

### Viewing configuration settings on FortiGate

The revision history repository stores all configuration revisions for a device. You can view the version history, view configuration settings and changes, import files from a local computer, compare different revisions, revert to a previous revision, and download configuration files to a local computer.

**To view the configuration settings on a FortiGate unit:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. **4.** In the *Total Revisions* row, click the *Revision History* button. The *Configuration Revision History* dialog box is displayed. **5.** Select the revision, and click *View Config*. The *View Configuration* pane is displayed.

<!-- page 246 -->

**6.** To download the configuration settings, click *Download*. **7.** Click *Return* when you finish viewing.

### Adding a tag to configuration versions

**To add a tag (name) to a configuration version on a FortiGate unit:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. **4.** In the *Total Revisions* row, click the *Revision History* button. The *Configuration Revision History* dialog box is displayed. **5.** Right-click the revision, and select *Rename*. **6.** Type a name in the *Tag (Name)* field. **7.** Optionally, type information in the *Comments* field. **8.** Click *OK*.

### Downloading a configuration file

You can download a configuration file and a factory default configuration file.

**To download a configuration file:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. **4.** In the *Total Revisions* row, click the *Revision History* button. The *Configuration Revision History* dialog box is displayed. **5.** Select the revision you want to download. **6.** Click *View Config > Download*. The *Download Revision* dialog box is displayed. **7.** Select *Regular Download* or *Encrypted Download*. If you select *Encrypted Download*, type a password. **8.** Click *OK*.

**To download a factory default configuration file:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. **4.** In the *Total Revisions* row, click the *Revision History* button. The *Configuration Revision History* dialog box is displayed. **5.** From the More menu, select *Download Factory Default*.

<!-- page 247 -->

### Importing a configuration file

You can import a configuration file into the FortiManager repository.

You can import a configuration file that is downloaded from the FortiManager repository or from the FortiGate directly. Encrypted configuration files downloaded from FortiGate are not supported.

**To import a configuration file from a local computer:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. **4.** In the *Total Revisions* row, click the *Revision History* button. The *Configuration Revision History* dialog box is displayed. **5.** Right-click a revision and select *Import Revision*. **6.** Click *Browse* and locate the revision file, or drag and drop the file onto the dialog box. **7.** If the file is encrypted, select *File is Encrypted*, and type the password. **8.** Click *OK*.

### Comparing different configuration files

You can compare the changes or differences between two versions of a configuration file by using the *Diff* function.

The *Diff* function behaves differently under certain circumstances.

For example, when a device is first added to the FortiManager system, the FortiManager system gets the configuration file directly from the FortiGate unit and stores it as is. This configuration file is version/ID 1.

If you make changes to the device configuration in *Device Manager* and select *Commit*, the new configuration file is saved as version/ID 2. If you use the *Diff* icon to view the changes/differences between version/ID 1 and version/ID 2, you will be shown more changes than you have made.

This happens because the items in the file version/ID 1 are ordered as they are on the FortiGate unit. Configurations of version/ID 2 are sequenced differently when they are edited and committed in *Device* *Manager*. Therefore, when you compare version/ID 1 and version/ID 2, the *Diff* function sees every item in the configuration file as changed.

If you take version/ID 2, change an item and commit it, the tag is changed to version/ID 3. If you use *Diff* with version/ID 2 and version/ID 3, only the changes that you made are shown. This is because version/ID 2 and version/ID 3 have both been sequenced in the same way in *Device Manager*.

**To compare different configuration files:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. **4.** In the *Total Revisions* row, click the *Revision History* button.

<!-- page 248 -->

The *Configuration Revision History* dialog box is displayed. **5.** Select a revision, and click *Revision Diff* in the toolbar. **6.** In the Compare Database <name> Against section, select another version for the diff. **7.** In the *Diff Output* section, select *Show Full File Diff*, *Show Diff Only*, or *Capture Diff to a Script*. *Show Full File Diff* shows the full configuration file and highlights all configuration differences. *Show Diff Only* shows only configuration differences. *Capture Diff to a Script* downloads the diff to a script. **8.** Click *Apply*. If you selected show diff, the configuration differences are displayed in colored highlights. If you selected capture to a script, the script is saved in your downloads folder.

### Reverting to another configuration file

**To revert to another configuration file:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** Locate the *Configuration and Installation* widget. **4.** In the *Total Revisions* row, click the *Revision History* button. The *Configuration Revision History* dialog box is displayed. **5.** Right-click the revision to which you want to revert, and click *Revert*. The system immediately reverts to the selected revision.

## Device DB - Network Interface

You can view interface information about individual devices in the *Device Manager* tab.

This section also includes information on the following topics:

- Device zones on page 249

- Interface packet capture on page 249

**To view interfaces for a device:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > Interfaces*. The *Interface* pane is displayed. While viewing the interfaces table, you can toggle full screen mode by clicking *Full Screen/Exit Full Screen*.

**To create aggregate interfaces for devices:**

**1.** Go to the device database. **2.** In the device database, go to *Network > Interface*. **3.** Select *Create New > Interface*. **4.** In the *Type* dropdown menu, select *Aggregate*. **5.** Configure the aggregate interface details, and click *OK*.

<!-- page 249 -->

**6.** (Optional) You can leave the *Physical Interface Member* field empty. **7.** After the interface is created, you can deploy the interface to FortiGate.

### Device zones

When creating a device zone, map the zone to a physical interface. You must also map the zone to a normalized interface to use the zone in a policy. See also Normalized interfaces on page 590.

**To create a device zone:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > Interface*. The *Interface* pane is displayed. **3.** Click *Create New > Device Zone*. The *New Device Zone* pane opens.

**4.** Complete the options, and click *OK*. The interface members are physical interfaces. **5.** Create a normalized interface for the zone. See Creating normalized interfaces on page 595.

### Interface packet capture

You can perform packet capture on a managed FortiGate's interface through the device database.

For additional information on performing packet capture on FortiGate interfaces, see Using the packet capture tool in the FortiGate/FortiOS Administration Guide.

<!-- page 250 -->

**To perform a packet capture on managed FortiGate interfaces:**

**1.** In *Device Manager*, select a FortiGate and go to *Network> Interfaces*. **2.** Select an interface, click *More > Packet Capture*.

**3.** You can configure the *Max Number of Packets* and/or *Filters*, and click *OK* to start the packet capture. If *Max Number of Packets* is not specified, the packet capture will stop after the default maximum supported packets is reached to preserve memory. You can view the default maximum for the interface by hovering your mouse over the info icon. This maximum depends on the device model.

**4.** Select *Graph*, *Headers*, or *Packet Data* to view details of the packet.

<!-- page 251 -->

**5.** Optionally, click *Save as PCAP* to save the file in the .pcap format.

## Device DB - System Virtual Domain

Virtual domains (VDOMs) enable you to partition and use your FortiGate unit as if it were multiple units. This section contains the following topics:

- Enabling virtual domains on page 251

- Viewing virtual domains on page 252

- Creating virtual domains on page 253

- Configuring inter-VDOM routing on page 253

- Deleting a virtual domain on page 254

- Editing resource limits on page 254

For more information about VDOMs, see the FortiOS Administration Guide available in the Fortinet Document Library.

### Enabling virtual domains

Before you can create virtual domains, you must enable virtual domains on the device.

**To enable virtual domains:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Dashboard > Summary*. **3.** In the *System Information* widget, click the *Edit VDOM* icon beside *VDOM*. The *Edit VDOM Configuration* dialog box is displayed.

<!-- page 252 -->

**4.** In the *VDOM Mode* box, select *Multi VDOM* or *Split VDOM*, and click *OK*. **5.** Create virtual domains. See Creating virtual domains on page 253.

### Viewing virtual domains

Before you can access the Virtual Domain pane in the device database, you must enable VDOMs for the device.

**To view virtual domains:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *System > Virtual Domain*. The *Virtual Domain* pane is displayed.

The *Virtual Domain* menu may be hidden. See Choosing feature visibility for devices on page 217.

The following toolbar displays at the top of the page:

| **Create New** | Select to create a new virtual domain. |
|---|---|
| **Edit** | Select a VDOM, and click *Edit* to edit the settings. |
| **Delete** | Select a VDOM, and click Delete to remove it. This function applies to all virtual domains except the root. |
| **Resource Limits** | Select a VDOM, and click *Resource Limits* to configure the resource limit profile. |
| **Set Management** | Select a VDOM, and click *Set Management* to define the VDOM as the root VDOM also known as the management VDOM. |

Under the toolbar, the following columns of information are displayed:

| **Name** | The name of the virtual domain and if it is the management VDOM. |
|---|---|
| **NGFW Mode** | Displays the Next Generation Firewall setting for the VDOM of *Profile-* *based* or *Policy-based*. |
| **Operation Mode** | Displays the operation mode for the VDOM. |
| **Status** | Displays the status of the VDOM. |
| **Interfaces** | Displays the interfaces for the VDOM. |

<!-- page 253 -->

### Creating virtual domains

You must enable virtual domains on the device before you can create virtual domains. See Enabling virtual domains on page 251.

**To create virtual domains:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *System > Virtual Domain*.

The *Virtual Domain* tab may be hidden. See Choosing feature visibility for devices on page 217.

**3.** Click *Create New* to create a new VDOM. After the first VDOM is created you can create additional VDOMs by right-clicking on the existing VDOM and selecting *Add VDOM* from the right-click menu. **4.** Complete the options, and click *OK* to create the new VDOM.

### Configuring inter-VDOM routing

By default, for two virtual domains to communicate it must be through externally connected physical interfaces. Inter-VDOM routing creates a link with two ends that act as virtual interfaces, internally connecting the two virtual domains.

Before configuring inter-VDOM routing:

- You must have at least two virtual domains configured.

- The virtual domains must all be in NAT mode.

- Each virtual domain to be linked must have at least one interface or subinterface assigned to it.

**To create a VDOM link:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *System > Interface*.

<!-- page 254 -->

**3.** Click *Create New > VDOM Link*. The *New VDOM Link* pane opens.

**4.** Complete the options, and click *OK* to save your settings.

### Deleting a virtual domain

Prior to deleting a VDOM, all policies must be removed from the VDOM. To do this, apply and install a blank, or empty, policy package to the VDOM (see Create new policy packages on page 428). All objects related to the VDOM must also be removed, such as routes, VPNs, and admin accounts.

**To delete a VDOM:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** Go to *System > Virtual Domain*. **3.** Right-click the VDOM, and select *Delete*. **4.** Click *OK* in the confirmation dialog box to delete the VDOM.

### Editing resource limits

**To edit resource limits:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** Go to *System > Virtual Domain*. **3.** Select the VDOM, and click *Resource Limits* in the toolbar. **4.** Edit the settings, and click *OK* to save the changes.

<!-- page 255 -->

## Device DB - Network SD-WAN

In the device database, you can use the *SD-WAN* pane to configure SD-WAN for a device. When you use the device database to configure SD-WAN, you are using SD-WAN per-device management. For information about SD-WAN central management, see SD-WAN rules on page 705.

In the device database, the *SD-WAN* pane lets you:

- Create SD-WAN zones and interface members

- Create IPsec VPN tunnels by using a wizard

- Create performance SLA

- Create SD-WAN rules

- (Optional) Add BGP Neighbors

- Enable packet duplication

Using SD-WAN per-device management consists of the following steps:

**1.** (Optional) Specify BGP Neighbors that you can select in SD-WAN configurations. See BGP Neighbors on page 261. **2.** Configure SD-WAN settings for each device. See SD-WAN per-device management on page 255. **3.** Install device settings using the *Install Wizard*. See Install device settings only on page 203. **4.** Monitor SD-WAN networks. See SD-WAN Monitor on page 660.

### SD-WAN per-device management

In the device database, use the *SD-WAN* pane to configure SD-WAN directly on each device.

**To configure SD-WAN directly on a device:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. The *SD-WAN* pane opens.

<!-- page 256 -->

**3.** Configure the following options, and click *Apply*:

| **SD-WAN Status** | Select *On* or *Off*. |
|---|---|
| **Interface Members** | Zones and interface members can be added, edited, and removed. See SD-WAN zones and interface members on page 256. |
| **Create VPN** | See IPsec VPN Wizard on page 258. |
| **Performance SLA** | See Performance SLA on page 260. |
| **SD-WAN Rules** | See SD-WAN rules on page 260. |
| **Neighbor** | See BGP Neighbors on page 261. |
| **Duplication** | See Duplication on page 262. |
| **Advanced Options** | Expand *Advanced Options* to view and set the options. Hover the mouse over each advanced option to view a description of the option. |

The SD-WAN settings are saved. **4.** Install the device settings to the device.

### SD-WAN zones and interface members

For each device, you can create SD-WAN zones and interface members. You can select SD-WAN zones as source and destination interfaces in firewall policies. You cannot select interface members of SD-WAN zones in firewall policies.

The default SD-WAN zone is named `virtual-wan-link`.

<!-- page 257 -->

**To create an SD-WAN zone:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. The *SD-WAN* pane opens. **3.** In the *Interface Members* section, click *Create New > SD-WAN Zone*. The *Create New SD-WAN Zone* dialog box is displayed.

**4.** In the *Name* box, type a name for the zone. **5.** Click the *Interface Members* box. The list of interfaces is displayed.

**6.** Select the interfaces to be members of the zone, and click *OK*. **7.** (Optional) Expand the *Advanced Options*, and set them. Hover the mouse over each advanced option to view a description of the option. **8.** Click *OK* to finish creating the zone. **9.** Click *Apply* to save the SD-WAN settings.

**To create an SD-WAN interface member:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. The *SD-WAN* pane opens.

<!-- page 258 -->

**3.** In the *Interface Members* section, click *Create New > SD-WAN Member*. The *Create New SD-WAN Interface Member* dialog box is displayed.

**4.** Set the options, and click *OK*. The interface is added to the zone. **5.** Click *Apply* to save the SD-WAN settings.

### IPsec VPN Wizard

For each device, the SD-WAN pane includes access to an IPsec VPN Wizard. You can use the wizard to create IPsec VPN tunnels and automatically generate interface members for the tunnel.

**To configure the IPsec VPN in SD-WAN:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. The *SD-WAN* pane opens.

<!-- page 259 -->

**3.** In the *Interface Members* section, click *Create VPN*.

The *Create IPsec VPN for SD-WAN* dialog box is displayed.

**4.** Configure the following settings, and click *OK* to generate IPsec VPNs:

| **Name** | Specify a name for the VPN. |
|---|---|
| **Remote Device** | Select *IP Address* or *Dynamic DNS*. |
| **IP Address** | Specify the IP address if *IP Address* is selected for *Remote Device*. |
| **FQDN** | Specify the FQDN if *Dynamic DNS* is selected for *Remote Device*. |
| **Outgoing Interface** | Select the outgoing interface. |
| **Authentication Method** | Select *Pre-shared key* or *Signature*. |
| **Certificate Name** | Select the certificate (if *Signature* was selected as the *Authentication Method*) |
| **Peer Certificate CA** | Select the Peer Certificate CA (if *Signature* was selected as the *Authentication Method*) |
| **Pre-shared Key** | Select the pre-shared key (if *Pre-shared key* was selected as the *Authentication Method*) |

<!-- page 260 -->

The auto-generated VPN interface is automatically added to the list of SD-WAN interface members. **5.** Edit the VPN in *Interface Members* to configure *Gateway IP*, *Estimated Upstream Bandwidth (Kbps)*, and *Estimated Downstream Bandwidth (Kbps)*. **6.** Click *Apply* to save the SD-WAN settings.

### Performance SLA

**To create a new performance SLA:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. The *SD-WAN* pane opens. **3.** In the *Performance SLA* section, click *Create New*. The *Create Performance SLA* dialog-box opens

**4.** Configure the options, and click *OK* to create the performance SLA. **5.** Click *Apply* to save the SD-WAN settings.

### SD-WAN rules

Configure SD-WAN rules for WAN links by specifying the required network parameters.

<!-- page 261 -->

**To create a new SD-WAN rule:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. The *SD-WAN* pane opens. **3.** In the *SD-WAN Rules* section, click *Create New*. The *Create New SD-WAN Rule* dialog-box opens.

**4.** Configure the options, and click *OK* to create the new SD-WAN rule.

Starting in FortiManager 7.2.0, you can configure application categories as a destination. The application category field uses the default internet service database (ISDB) categories received from FortiGuard. For more information about the options, see SD-WAN rules on page 711.

**5.** Click *Apply* to save the SD-WAN settings.

### BGP Neighbors

When configuring SD-WAN per-device, you can add Border Gateway Protocol (BGP) neighbors.

You must create BGP neighbors for FortiGate devices before you can add them to the SD-WAN network. See Device DB - Network BGP on page 263.

<!-- page 262 -->

**To add BGP neighbors:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. The *SD-WAN* pane opens. **3.** In the *Neighbor* section, click *Create New*. The *Create New Neighbor* dialog box is displayed.

**4.** Set the options, and click *OK*. The neighbor is created. **5.** Click *Apply*. The SD-WAN settings are saved.

### Duplication

You can configure packet duplication for the SD-WAN network.

**To configure packet duplication:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > SD-WAN*. **3.** On the *SD-WAN* pane for the device, go to the *Duplication* section, and click *Create New*. The *Create New SD-WAN Duplication* pane opens.

<!-- page 263 -->

**4.** Configure the options, and click *OK*. **5.** Click *Apply* to save the SD-WAN settings.

## Device DB - Network BGP

You can create Border Gateway Protocol (BGP) neighbors for FortiGates.

If BGP is hidden, see Choosing feature visibility for devices on page 217.

**To create BGP neighbors:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** In the device database, go to *Network > BGP*. The *BGP* pane is displayed.

## Device DB - CLI Configurations

In the device database, you can access the *CLI Configurations* menu to configure device settings that are normally configured via the CLI on the device. You can also use it to access settings that are not available in the FortiManager GUI.

<!-- page 264 -->

**To access the CLI Configurations menu:**

**1.** Go to the device database. See Displaying the device database on page 216. **2.** Display *CLI Configurations* in the menu: **a.** Click *Display Options*. The *Display Options* dialog box is displayed. **b.** Select *Customize*. **c.** Select the *CLI Configurations* checkbox, and click *OK*. The *CLI Configurations* menu is displayed. **3.** Click *CLI Configurations*.

The options available in the menu will vary from device to device, depending on what feature set the device supports. The options will also vary depending on the device firmware version.

## Device maintenance

This section includes the following procedures:

- Deleting a device on page 264

- Replacing a managed device on page 265

### Deleting a device

Devices can be deleted in Device Manager. Deleting a device does not delete other management elements associated with it:

- If the device is a member of a group, the group will remain without the device in it (Device groups on page 166).

- If a template is assigned to the device, the template will remain with no device assignment (Provisioning Templates on page 319).

- If the device is an installation target for a policy package, the package will remain with that device removed from the installation targets (Policy package installation targets on page 439).

- If there is a policy in a policy package that only installs on the device that is deleted, the policy will remain but will not be installed on any devices (see Installing policies to specific devices on page 523).

- If there are VDOMs in other ADOMs, they will be deleted with the device (ADOM device modes on page 1194).

**To delete a device:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager > Device & Groups*. **3.** In the toolbar, select *Table View* from the dropdown menu. **4.** In the content pane, select a device and then click *Delete* in the toolbar, or right click on a device and select *Delete*. **5.** Click *OK* in the confirmation dialog box to delete the device.

<!-- page 265 -->

### Replacing a managed device

The serial number is verified before each management connection. If you replace a device, you must manually change the serial number in the FortiManager system. You can only replace a device using another serial number of the same model.

You can only reinstall a device that has a *Retrieve* button under the *Revision History* tab.

### Swapping devices from the GUI

**To swap a FortiGate device (standalone or HA cluster member):**

**1.** Go to *Device & Groups > Managed FortiGate*. **2.** Select a managed FortiGate device from the table, and click *More > Swap Device*. The Swap Device menu is displayed.

When selecting a FortiGate cluster, all cluster members are displayed in the *Swap Device* menu.

**3.** Enter the FortiGate's *New Serial Number*, and specify the *Admin Name* and *Admin Password*, and click *OK*. The serial number used must be of the same model as the device being replaced. **4.** On the FortiGate *Central Management Settings* page, enter the FortiManager IP and click *OK*. **5.** On FortiManager, the device serial number and configuration is pushed to the new device.

**HA cluster members**

When replacing a managed FortiGate cluster member's license on FortiOS, the device is added as a new cluster member on FortiManager. The cluster member with the old license is still listed in the *Device Manager* on FortiManager. Once you have confirmed that the cluster member with the updated license has been added to FortiManager, you can manually delete the downed cluster member with the old license from the device dashboard's HA widget.

### View all managed devices from the CLI

To view all devices that are managed by your FortiManager, use the following command:

```
diagnose dvm device list
```

The output lists the number of managed devices, device type, OID, device serial number, VDOMs, HA status, IP address, device name, and the ADOM to which the device belongs.

### Swapping devices from the CLI

If the device serial number was entered incorrectly using the *Add Model Device* wizard, you can replace the serial number from the CLI only. Use the command:

```
execute device replace sn <device name> <serial number>
```

<!-- page 266 -->
This command is also useful when performing an RMA replacement.

## Managing FortiGate HA clusters

This topic includes the following information for managing devices using HA.

- Configuring model HA cluster members on page 266

- Configuring HA settings on real FortiGate devices on page 267

- FortiManager supports FortiGate auto-scale clusters on page 268

- How FortiGate VDOM exceptions interact with FortiManager on page 270

- Firmware upgrades prevented for FortiGate HA clusters in MVC mode on page 271

For information on adding offline model FortiGate HA clusters, see Adding a FortiGate HA cluster on page 129.

When FortiManager is managing a FortiGate HA cluster configured on Azure or AWS, you cannot use FortiManager to push device-level changes to the FortiGates, such as changes for the following commands: `system ha`, `system interface`, `system sdn-connector nic`, and `system sdn-connector` `route-table`. As a workaround, you can make the change on each FortiGate.

### Configuring model HA cluster members

The *HA Status* widget in the in the system dashboard allows you to configure model HA cluster members. After the model HA device is created, its HA configuration can be modified.

You cannot use FortiManager to configure high availability (HA) on real FortiGate devices. See Configuring HA settings on real FortiGate devices on page 267.

**To configure a model HA cluster member:**

**1.** Go to *Device Manager > Device & Groups > Managed FortiGate*. **2.** In the content pane, select the HA Cluster, and click *Edit*. The *System:Dashboard* is displayed.

<!-- page 267 -->

**3.** In the *HA Status* widget, under *Cluster Members*, select a cluster device, and click *Edit*. The *Edit HA* *Member <cluster_name>* dialog is displayed. **4.** Configure the cluster settings.

| **Host Name** | Sets the hostname for each member in the cluster. |
|---|---|
| **Priority (0-512)** | Sets the priority for the cluster member. The cluster member with a higher number will be considered as the primary device of the HA cluster. |
| **Management Interface** **Reservation** | Enables a dedicated interface for individual cluster member management. |
| **Session Pickup** | Exposes the session-pick option from the GUI. |
| **Session Pickup** **Connectionless** | Exposes the connectionless sessions from the primary FortiGate. |
| **Heartbeat Interface** | Sets the heartbeat *Interface* and *Priority*. |
| **Monitor Interface** | Sets the monitor interface. |

**5.** *Click OK.*

### Configuring HA settings on real FortiGate devices

You cannot use FortiManager to configure high availability (HA) settings on real FortiGate devices. As a result, the *HA Status* widget in the device database for real devices is read-only.

FortiManager learns about HA settings from managed FortiGate devices, but does not manage that part of the FortiGate configuration. To configure HA settings on real FortiGate devices, you can directly modify the FortiGate devices and then import the configuration to FortiManager. See Import Configuration wizard on page 195.

When HA settings are modified using CLI templates or scripts, the changes will be reflected in the CLI Configurations of the device database but will not be pushed to the real FortiGate when an install is performed. This includes the Priority setting which may cause the HA to failover if changed.

<!-- page 268 -->

### FortiManager supports FortiGate auto-scale clusters

FortiManager supports the public cloud functionality to scale-in or scale-out the number of FortiGate-VMs on-demand using auto-scaling. When an auto-scale event is triggered, the public cloud platform will launch a new FortiGate-VM and it will appear automatically on FortiManager as an authorized device in the *Device Manager*. When a scale-in event occurs, the device will automatically removed from FortiManager.

FortiManager cannot be used to manage the upgrade of Virtual Machine Scale Set (VMSS) FortiGates in Azure.

### Example of how FortiManager manages auto-scale clusters

As an example, an administrator creates an auto-scale cluster on the public cloud with two FortiGate-VMs which includes a rule to trigger a scale-out event when the CPU or network utilization exceeds 70% capacity. The scale-out event increases the number of FortiGate-VMs in the cluster to three so that the additional traffic can be managed.

In the event of a scale-out, the newly added FortiGate device syncs with the Primary FortiGate in the cluster and fetches the FortiManager configuration. Once the deployment and sync is complete on the new FortiGate, the device is authorized and added to the existing cluster on the FortiManager.

A separate rule specifies that when the CPU or network utilization is less than 10%, a scale-in event occurs to reduce the number of FortiGate-VMs back to two. When the scale-in event occurs, the third FortiGate device is automatically removed from FortiManager.

These changes are reflected on the FortiManager without any manual intervention required.

The amount of time required for FortiManager to add or remove FortiGate devices to or from the cluster depends upon the time it takes to deploy or terminate the FortiGate-VM on the cloud, and for the FortiGate clusters to resync.

**To manage FortiGate auto-scale clusters on FortiManager:**

**1.** Add the auto-scale cluster to FortiManager:

- Add the FortiGate auto-scale cluster to FortiManager for the first time using the IP address of the Primary FortiGate. Once the configuration between the cluster members are in sync, the remaining devices are added to the FortiManager automatically.

- Alternatively, you can configure the FortiManager Fabric Connector on the Primary FortiGate to add the cluster to FortiManager.

- You can check the *Serial Number*, *Hostname*, *HA Status* and elastic IP of the FortiGate cluster devices in the *Device Manager*.

<!-- page 269 -->

- Administrators can check the HA mode (i.e. auto-scale) along with cluster members, roles, and the elastic IP in the device database.

**2.** When a scale-out event occurs where the number of FortiGate devices in the cluster increases, once the newly added FortiGate becomes a part of the cluster and syncs its configuration with the cluster's Primary device, it is added to FortiManager. On FortiManager, the device is automatically authorized and added to the existing cluster without manual intervention.

**3.** When a scale-in event occurs where the number of FortiGate devices in the cluster decreases, once the FortiGate is removed from the cluster on the cloud and the FGFM expires on the FortiManager, the FortiGate device will be removed from the cluster on FortiManager.

**4.** During any scale-in event, if the Primary FortiGate is removed from the cluster on the cloud, then FortiManager will be able to detect the change and will reflect the state of the new Primary and Secondary devices in the Device Manager. In the example image below the Primary FortiGate failed and there was an auto-scale event to replace it. The new Primary FortiGate is displayed on FortiManager.

<!-- page 270 -->

### How FortiGate VDOM exceptions interact with FortiManager

In a typical FortiGate HA configuration, when a setting on the Primary FortiGate changes, those changes are automatically synchronized to the Secondary device.

In order to manually prevent certain settings from synchronizing between the Primary and Secondary devices in the HA cluster, administrators can configure VDOM exceptions. When a FortiGate's configuration is updated during failover, settings specified as VDOM exceptions are not changed. FortiManager administrators can still make changes to VDOM exception objects directly through the device database on FortiManager.

FortiManager treats VDOM exceptions as read-only in the ADOM database. When FortiManager adds the HA cluster, VDOM exception objects will only be added to firewall policies if the FortiGate has the object created locally, otherwise the object is not created.

VDOM exceptions can be required when FortiGate HA cluster members are not in the same physical location, subnets, or availability zones in a cloud environment. For example, you need to prevent management interfaces that have unique VIPs from being synchronized between cluster devices.

See the FortiGate Administration Guide for a list of settings and resources that can be exempted from synchronization in an HA cluster.

### Example: VDOM exception for VIP objects

In the following example, an administrator wants to centrally manage a FortiGate Active-Passive HA cluster (FortiGate-A and FortiGate-B) with unique VIP objects hosted on AWS using FortiManager.

**VDOM exception example:**

**1.** FortiGate-A and FortiGate-B are each configured with unique VIP objects. **2.** The administrator configures a VDOM exception for the VIP objects on FortiGate-A. For example, the administrator sets the following command:

```
config vdom exception
    edit 1
        set object firewall.vip
```

The VDOM exception only needs to be configured on the device that will be Primary in the cluster. The Secondary device will automatically synchronize the VDOM exception settings when the HA cluster is formed. **3.** The administrator forms an HA cluster where FortiGate-A is the Primary and FortiGate-B is the Secondary.

- VIP objects configured on the FortiGate devices are not synchronized between the Primary and Secondary because of the VDOM exception.

- See the FortiGate/FortiOS Administrator Guide for more information on forming HA clusters. **4.** The FortiGate cluster is added to FortiManager for central management.

- FortiManager retrieves the configuration of the FortiGate cluster, and the cluster is displayed as *Synchronized*.

- The VDOM exception objects (VIP objects in this example) are not synchronized between the cluster devices. FortiManager imports the configuration from the current Primary (FortiGate-A), and stores the excepted config as "nonsync" config.

<!-- page 271 -->

You can view the nonsync config with the FortiManager command: `exec fmpolicy print-device-nonsync-config`

- See Adding a FortiGate HA cluster on page 129 for more information on adding an FortiGate HA cluster to FortiManager. **5.** After failover occurs, FortiGate-B becomes the new Primary.

- Because of the "nonsync" feature, FortiManager has information for both devices. When pushing any configuration changes to the new Primary (Fortigate-B), FortiManager will apply the HA cluster configuration with FortiGate-B nonsync configuration added.

**Additional Resources**

- FortiOS AWS Administration Guide

- FortiOS Azure/Azure Stack Administration Guide

- FortiGate Administration Guide

- FortiGate CLI Reference

### Firmware upgrades prevented for FortiGate HA clusters in MVC mode

FortiManager detects FortiGate HA clusters operating in multi-version cluster (MVC) mode, provides a warning, and prevents the cluster firmware from being upgraded.

For more information on MVC mode, see the FortiGate Administration Guide.

### Example

**1.** Configure the FortiGate HA cluster with MVC mode: **a.** On the first FortiGate, configure HA settings in *System > HA*.

<!-- page 272 -->

**b.** In the FortiGate CLI, set `upgrade-mode` to `local-only`.

**c.** Repeat the steps above on the second FortiGate. **d.** Go to *System > HA* and verify that the HA is formed and synchronized. **2.** Attempt to upgrade the FortiGate cluster from FortiManager. **a.** Go to *Device Manager > Device & Groups > Managed FortiGate > Dashboard: Summary*, and verify that the cluster is in *Local Only HA Upgrade Mode*.

**b.** Go to *Device Manager > Device & Groups > Managed FortiGate*, select the device and click *More* *> Firmware Upgrade* and try to perform a direct upgrade of the firmware. A warning message is displayed denying the firmware upgrade of the MVC enabled HA cluster.

<!-- page 273 -->

**c.** Go to *Device Manager > Firmware Templates*, and try to assign the device to a firmware template. A warning message is displayed stating that firmware upgrades for MVC-enabled HA clusters is not allowed.

### FortiManager supports FortiGate clusters with vSN

FortiManager supports FortiGate HA cluster contracts with virtual serial numbers (vSN). FortiManager can get the vSN contract from FDS server and provide update services to the cluster.

The FortiManager `diagnose dvm device list` command supports showing the FortiGate cluster vSN.

<!-- page 274 -->

**To view the vSN for a FortiGate cluster in the FortiManager CLI:**

**1.** Enter the `diagnose dvm device list` command in the FortiManager CLI:

```
diagnose dvm device list
    fmgfaz-managed
                    1932
                           FG40FITK******85 a-p
                                                   10.59.67.114
                                                                   FortiGate-40F-3G4G
                                                                                       7-4
6.00741 (regular)
                   7.0 MR2 (4911)
                                   N/A
        |- STATUS: dev-db: not modified; conf: in sync; cond: OK; dm: autoupdated; conn: up
    HA cluster member: FG40FITK******85 (primary); conn: up; conf: in sync; logical-sn:
FG40FIHA******07
    HA cluster member: FG40FITK******86 (secondary 1); conn: up; conf: in sync
        |- vdom:[3]root flags:1 adom:7-4 pkg:[imported]FortiGate-40F-3G4G
```

## Retrieving account level entitlements for FortiGate

Managed FortiGate devices can retrieve their account level entitlements from FortiCloud directly through the FortiManager. This allows features controlled by account level entitlements, for example FortiSandbox Cloud sandboxing, to be enabled without requiring the FortiGate to connect to the internet. This feature requires that FortiManager has an internet connection.

See also:

- Validating VM license entitlements for devices using FortiManager as FDS on page 1086.

- Requesting account entitlement files on page 1071

### Example - FortiSandbox Cloud entitlements

For example, when FortiGate has an entitlement for FortiSandbox Cloud, the FortiGate can retrieve that entitlement information directly from FortiManager and then allow the FortiSandbox Cloud settings to be enabled in the Sandbox Fabric Connector.

**To retrieve FortiGate's FortiSandbox Cloud entitlement through FortiManager:**

**1.** Verify that the FortiGate has an entitlement for FortiSandbox Cloud on FortiCloud.

**2.** Configure the FortiGate to use FortiManager for update services.

```
config system central-management
    config server-list
        edit 1
            set server-type update rating
            set server-address {ipv4-address}
        next
    end
    set include-default-servers disable
end
```

<!-- page 275 -->
The FortiGate retrieves the account level contract from FortiManager. **3.** Enable the *FortiSandbox Cloud* option in the *Sandbox Fabric Connector*.

## Remotely access a managed FortiGate

You can remotely connect to managed FortiGate devices through the FortiManager Device Manager.

**To remotely access to the FOS GUI:**

**1.** Go to *System Settings > Admin Profiles* and enable the *Remote GUI Access* option for an Admin Profile. *Remote GUI Access* is enabled for the *Super_User* profile by default. The setting is disabled for newly created profiles but can be manually enabled. **2.** Log in as a user with Remote GUI Access permission. **3.** Go to *Device Manager > Device & Groups*, right-click on a managed FortiGate, and the *Remote Access* option appears in the context menu. **4.** Click *Remote Access*. You are redirected to the FortiGate's login page using the following URL: `<FMG IP>:<8082>`. **5.** Enter your FortiGate login credentials to access the FortiGate.

**To change the port used for remote access:**

**1.** Go to *System Settings > Settings*. **2.** Change the port number in the *Access Remote GUI via Port* setting. The default port used is `8082`. **3.** Click *Apply*.

<!-- page 276 -->

When configuring the port used for remote access, FortiManager reserved ports cannot be used. See the FortiManager Ports document for more information.
