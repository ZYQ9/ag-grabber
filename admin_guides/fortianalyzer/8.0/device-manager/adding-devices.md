---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Adding devices"
pages: [101, 108]
---

# Adding devices

<!-- page 101 -->

You must add and authorize devices and VDOMs to FortiAnalyzer to enable the device or VDOM to send logs to FortiAnalyzer. Authorized devices are also known as devices that have been promoted to the DVM table.

You must configure devices to send logs to FortiAnalyzer. For example, after you add and authorize a FortiGate device with FortiAnalyzer, you must also configure the FortiGate device to send logs to FortiAnalyzer. In the FortiGate GUI, go to *Log & Report > Log Settings*, and enable *Send Logs to* *FortiAnalyzer/FortiManager*.

## Adding devices using the wizard

This section describes how to add model devices and VDOMs to the FortiAnalyzer using zero-touch provisioning (ZTP).

When using the *Add Device* wizard, model devices added to the FortiAnalyzer unit using a serial number are authorized and are ready to begin sending logs. When a FortiGate model is configured using a pre-shared key, you must also configure the key on the device itself before it will be authorized on FortiAnalyzer.

**To add devices using the wizard:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager* and click *Add Device*. The Add Device wizard opens. You can add devices by serial number or pre-shared key.

<!-- page 102 -->

**3.** Configure the following settings:

| **Name** | Type a name for the device. |
|---|---|
| **Link Device By** | Select *Serial Number* or *Pre-shared Key.* Depending on your selection, the device model will automatically link to a real device by serial number or configured pre-shared key. |

| **Serial Number** | Enter the device's serial number. |
|---|---|
| **Pre-shared Key** | Enter a pre-shared key for the device. If using a pre-shared key, each device must have a unique pre-shared key Only FortiGate devices can be added to FortiAnalyzer using a pre-shared key. You must also configure this pre-shared key on the corresponding FortiGate device. See Configuring a pre-shared key on FortiGate on page 103 |

| **Device Model** | Select the model of the device from the dropdown. |
|---|---|
| **Description** | Type a description of the device (optional). |
| **Allow Access to** **FortiAnalyzer REST API** | Enable to allow the authorized FortiGate device to consume the FortiAnalyzer's REST API. |
| **Allow Access to FortiGate** **REST API** | This toggle is read-only. This setting indicates if the device allows FortiAnalyzer to access its JSON APIs configured on the device side. This setting must be configured on the FortiGate. |
| **Forward Logs to SIEM** **Collector** | Enable to forward logs from the device to the SIEM Collector registered and embedded in the FortiAnalyzer. For more information about the FortiAnalyzer-based SIEM Collector, see SIEM Collector on page 536. |

**4.** Click *Next*. The device is added to the ADOM and, if successful, is ready to begin sending logs to the FortiAnalyzer unit. **5.** Click *Finish* to finish adding the device and close the wizard.

<!-- page 103 -->

### Configuring a pre-shared key on FortiGate

When configuring a FortiGate model device on FortiAnalyzer using a pre-shared key, the pre-shared key must also be configured on FortiGate using the following CLI commands. This can be done after the FortiGate has been configured to send logs to FortiAnalyzer in *Log & Report > Log Settings*.

**To configure a pre-shared key on FortiGate:**

**1.** In the FortiGate CLI, enter the following commands.

```
config log fortianalyzer setting
   set preshared-key <pre-shared key>
```

## Authorizing devices

You can configure supported devices to send logs to the FortiAnalyzer device. These devices are displayed in the root ADOM as unauthorized devices. You can quickly view unauthorized devices by clicking *Unauthorized* *Devices* in the quick status bar. You must authorize the devices before FortiAnalyzer can start receiving logs from the devices.

When ADOMs are enabled, you can assign the device to an ADOM. When authorizing multiple devices at one time, they are all added to the same ADOM.

By default, FortiAnalyzer expects you to use the default admin account with no password. If the default admin account is no longer usable, or you have changed the password, the device authorization process fails. If the device authorization fails, delete the device from FortiAnalyzer, and add the device again by using the *Add Device* wizard, where you can specify the admin login and password.

When you delete a device or VDOM from the FortiAnalyzer unit, its raw log files are also deleted. SQL database logs are not deleted.

**To authorize devices:**

**1.** In the root ADOM, go to *Device Manager* and click *Unauthorized Devices* in the quick status bar. The content pane displays the unauthorized devices. **2.** If necessary, select the *Display Hidden Devices* check box to display hidden unauthorized devices. **3.** Select the unauthorized device or devices, then click *Authorize*. The *Authorize Device* dialog displays. **4.** If ADOMs are enabled, select the ADOM in the *Add the following device(s) to ADOM* list. If ADOMs are disabled, select *root*. The default value is *None*.

If you try to authorize devices having different firmware versions than the selected ADOM version, the system shows a *Version Mismatch Warning* confirmation dialog. If you authorize the devices in spite of the warning, the configuration syntax may not be fully supported in the selected ADOM.

**5.** Click *OK* to authorize the device or devices.

<!-- page 104 -->

The device or devices are authorized, and FortiAnalyzer can start receiving logs from the device or devices.

## Hiding unauthorized devices

You can hide unauthorized devices from view, and choose when to view hidden devices. You can authorize or delete hidden devices.

**To hide and display unauthorized devices:**

**1.** In the root ADOM, go to *Device Manager* and click *Unauthorized Devices* in the quick status bar. The content pane displays the unauthorized devices. **2.** Select the unauthorized device or devices, then click *Hide*. The unauthorized devices are hidden from view. You can view hidden devices by selecting the *Display Hidden Devices* check box.

## Adding an HA cluster

You can use a HA cluster to synchronize logs and data securely among multiple FortiGate devices.

An HA cluster can have a maximum of four devices: one primary device with up to three backup devices. All the devices in the cluster must be of the same FortiGate series and must be visible on the network.

You can use auto-grouping in FortiAnalyzer to group devices in a cluster based on the group name specified in FortiGate's HA cluster configuration. For auto-grouping to work properly, each FortiGate cluster requires a unique group name. If a unique group name is not used, auto-grouping should be disabled.

```
FAZ # config system global
   (global)# set ha-member-auto-grouping disable
```

FortiAnalyzer supports FortiGate HA cluster contracts with virtual serial numbers (vSN). To confirm the vSN in the FortiAnalyzer CLI, use the following command: `diagnose dvm device list`. The command output will include the "`logical-sn`" of the FortiGate HA cluster.

### Custom certificates for FortiGate HA clusters

By default, FortiAnalyzer enforces certificate-based authentication for OFTP connections and validates the device's certificate by checking the Common Name (CN) field and Subject Alternative Name (SAN) field. If the CN field matches the device's serial number (SN), the connection is accepted. The predefined local certificate in the FortiGate includes the SN, so this connection can be properly established in most regular scenarios, including for FortiGate HA clusters.

If you are using a custom certificate for the FortiGate HA cluster, however, the SAN field in the certificate must include all SNs of the FortiGates in the cluster. The custom certificate is replicated from the primary to the secondaries. In a failover scenario, the CN of the custom certificate may no longer match the active device's SN. To account for this, FortiAnalyzer also checks the SAN field in the certificate. If the SAN field contains all SNs of

<!-- page 105 -->

the FortiGates in the cluster, then the authentication can pass regardless of which member is active after a failover.

Note that if you are using a custom certificate for a standalone FortiGate, you can include the SN in the CN field. Alternatively, you can enable `legacy-auth-mode` to fall back to username/password authentication when the certificate CN does not match the SN. For more information, see the FortiAnalyzer CLI Reference.

### Creating the FortiGate HA cluster in FortiAnalyzer

**To create the FortiGate HA cluster:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Add the devices to the *Device Manager*. **3.** Choose a primary device, and click *Edit*. **4.** In the *Edit Device* pane, enable *HA Cluster*. **5.** In the *Action* column, click the *Add* icon. **6.** In the *Add Existing Device* column, enable the toggle to select an existing device from the dropdown.

Alternatively, you can disable the toggle and enter the Serial Number of the device.

Adding the devices before you create the HA is recommended.

**7.** Add more devices to the HA cluster as necessary, and click *OK*. The maximum is three backup devices.

To view the HA in the *Device Manager*, click *Column Settings > HA Status*.

## Adding a FortiGate using Security Fabric authorization

The following steps describe how to add and authorize a FortiGate device on FortiAnalyzer through the FortiAnalyzer Fabric connector configuration on FortiOS.

<!-- page 106 -->

FortiAnalyzer authentication through the FortiGate Fabric connector configuration is available when both FortiAnalyzer and FortiGate devices are on 7.0.1 or higher.

**To authorize a FortiGate on FortiAnalyzer using Fabric authorization:**

**1.** In FortiAnalyzer, go to *System Settings > Settings* and configure the *Fabric Authorization* address and port.

**2.** On the FortiGate, go to *Security Fabric > Fabric Connectors*, and double-click the *Logging & Analytics* card. **3.** Select the *Settings* tab, and then select the *FortiAnalyzer* tab. **4.** Configure the details of your FortiAnalyzer, including the IP address, and click *OK*. The FortiAnalyzer *Connection status* is *Unauthorized*.

**5.** Click *Authorize*. The Fortinet Security Fabric authorization dialog displays.

<!-- page 107 -->

**6.** Enter your FortiAnalyzer administrator credentials, and click *Login*.

**7.** Select *Approve* to allow FortiAnalyzer to authorize the FortiGate, and click *OK*.

If the authorization is successful, you will see a message confirming that the FortiGate is authorized by FortiAnalyzer.

**8.** Log in to FortiAnalyzer, and go to *Device Manager*. The FortiGate is included in the list of authorized devices.

<!-- page 108 -->
