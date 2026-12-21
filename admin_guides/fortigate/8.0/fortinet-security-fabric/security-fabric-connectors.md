---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Security Fabric connectors"
pages: [4847, 4977]
---

# Security Fabric connectors

<!-- page 4847 -->

This section contains information about how to configure the following devices as part of the Fortinet Security Fabric:

- Configuring the root FortiGate and downstream FortiGates

- Configuring logging and analytics on page 4858

- Configuring FortiAnalyzer on page 4859

- Configuring cloud logging on page 4861

- Configuring FortiClient EMS on page 4870

- Synchronizing FortiClient ZTNA tags on page 4892

- Configuring LAN edge devices on page 4895

- Configuring central management on page 4897

- Configuring sandboxing on page 4904

- Connecting to FortiTelemetry agents on page 4930

- Connecting to FortiData on page 4939

- Configuring supported connectors on page 4946

- Configuring FortiNDR on page 4960

- Configuring FortiDeceptor on page 4955

- Configuring FortiMail on page 4956

- Configuring FortiMonitor on page 4957

<!-- page 4848 -->

- Configuring FortiNAC on page 4958

- Configuring FortiTester on page 4960

- Configuring FortiVoice on page 4962

- Configuring FortiWeb on page 4963

- Allowing FortiDLP Agent communication through the FortiGate on page 4965

- Authorizing Security Fabric devices by certificate on page 4965

### System requirements

To set up the Security Fabric, the devices that you want to include must meet the Product Integration and Support requirements in the FortiOS Release Notes.

Some features of the Security Fabric are only available in certain firmware versions and models. Not all FortiGate models can run the FortiGuard Surface Attack Security Rating Service if they are the root FortiGate in a Security Fabric. For more information, see the Special Notices in the FortiOS Release Notes.

### Prerequisites

- If devices are not already installed in your network, complete basic installation and configuration tasks by following the instructions in the device documentation.

- FortiGate devices must be operating in NAT mode.

## Configuring the root FortiGate and downstream FortiGates

The following procedures include configuration steps for a typical Security Fabric implementation, where the edge FortiGate is the root FortiGate with other FortiGates that are downstream from the root FortiGate.

For information about the recommended number of downstream FortiGates, see the *FortiOS Best Practices*.

As part of improvements to reducing memory usage, FortiGate models with 2 GB RAM can authorize up to five devices when serving as a Fabric root. The affected models are the FortiGate 40F, 50G, and 60F series devices and their variants.

See also Authorizing Security Fabric devices by certificate on page 4965.

### Prerequisite

- The FortiGates must be operating in NAT mode.

### Configuring the root FortiGate

The edge FortiGate is typically configured as the root FortiGate, as this allows you to view the full topology of the Security Fabric from the top down. The following steps describe how to add the FortiGate to serve as the

<!-- page 4849 -->

root device.

**To configure the root FortiGate:**

**1.** On the root FortiGate, go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** Set the *Security Fabric role* to *Serve as Fabric Root*. **3.** Enter a *Fabric name*. **4.** Ensure *Allow other Security Fabric devices to join* is enabled. **5.** Select the interfaces that will be listening for device join requests. Enabling an interface here has the same effect as going to *Network > Interfaces*, editing an interface, and enabling *Security Fabric Connection* under *Administrative Access*.

**6.** Optionally, enable *Allow downstream device REST API access* to allow access to the REST API of the root FortiGate for API requests coming from downstream Security Fabric devices. This option must be enabled to use certain supported devices (such as FortiDeceptor, FortiMonitor, and FortiNAC) and the Fabric event trigger. **7.** Click *OK*.

### Using the root FortiGate with disk to store historic user and device information

This backend implementation allows the root FortiGate in a Security Fabric to store historic user and device information in a database on its disk. This will allow administrators to visualize users and devices over a period of time.

The daemon, user_info_history, stores this data on the disk. The information source for the historical data will be the user_info daemon, which would be recorded on the disk when user_info notifies user_info_history that a user has logged out or the device is no longer connected.

<!-- page 4850 -->

### Adding downstream devices

Downstream device serial numbers can be pre-authorized from the root FortiGate, or allowed to join by request. New authorization requests include the device serial number, IP address, and HA members. HA members can include up to four serial numbers and is used to ensure that, in the event of a fail over, the secondary FortiGate is still authorized. A downstream device's certificate can also be used to authorize the device by uploading the certificate to the root FortiGate.

When joining a Security Fabric, downstream FortiGates must now also approve the upstream FortiGate. This is in addition to the existing requirement for the Security Fabric root FortiGate to authorize downstream FortiGates. Administrators can use the GUI or CLI to authorize FortiGates by approving a pending connection after reviewing the displayed certificate and serial number. After authorization, the serial numbers are saved in the `cn` field in the `trusted-list` on both the root FortiGate and the downstream FortiGate.

The *LAN Edge Devices* card on the *Fabric Connectors* page displays a summary about the FortiGates, FortiAPs, FortiSwitches, and FortiExtenders in the Fabric. Information about the device type, number of devices, and number of unregistered and unauthorized devices is displayed. If there are devices that do not have a green checkmark in the *Status* column, hover over the status message to view the tooltip with required action. In this example, there is a downstream FortiGate that require authorization. The tooltip includes a link to the *System* *> Firmware & Registration* page to authorize the FortiGates.

The *Supported Connectors* card displays the icons of different Fortinet devices that support full Security Fabric integration. See Configuring supported connectors on page 4946 for more information about configuring supported Fabric connectors.

### Pre-authorizing the downstream FortiGate

When a downstream Fortinet device's serial number or certificate is added to the trusted list on the root FortiGate, the device can join the Security Fabric as soon as it connects. After the new device is authorized,

<!-- page 4851 -->

connected FortiAP and FortiSwitch devices are automatically included in the topology, where they can be authorized with one click.

The interface that connects to the downstream FortiGate must have *Security Fabric Connection* enabled.

**To pre-authorize a FortiGate:**

**1.** On the root FortiGate, go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** In the *Device authorization* field and click *Edit*. The *Device Authorization* pane opens. **3.** Click *Create New* to add a new device for pre-authorization. **4.** Enter the device name in the *Name* field. **5.** Select the *Authorization type*, either *Serial Number* or *Certificate*.

**6.** If *Certificate* is selected, click *Browse* to upload the downstream device's certificate from the management computer. **7.** Set the *Action* to *Accept*. **8.** Click *OK* and add more devices as required. **9.** Click *OK*.

**To configure a downstream FortiGate to connect to an upstream FortiGate:**

**1.** Configure the downstream FortiGate: **a.** On the downstream FortiGate, go to *Security Fabric > Fabric Connectors* and double-click the *Security* *Fabric Setup* card. **b.** Set the *Security Fabric role* to *Join Existing Fabric*. **c.** Enter the IP address of the root FortiGate in the *Upstream FortiGate IP/FQDN* field.

<!-- page 4852 -->

**d.** Click *OK*. **e.** On the downstream FortiGate, review the upstream FortiGate’s pending authorization request and approve it after verifying the displayed certificate and serial number. By default, the downstream FortiGate uses `authorization-request-type` set to `serial`, which uses the default factory certificate and serial numbers to establish the certificate chain between the root and downstream FortiGates. Both FortiGates must verify each other to establish the Security Fabric connection. **2.** On the root FortiGate, go to *Security Fabric > Physical Topology* and verify that the downstream FortiGate that you added appears in the Security Fabric topology.

### Authorizing a downstream FortiGate

When you log in to an unauthorized downstream FortiGate, the log in prompt includes the option to authorize the device on the root FortiGate.

**To authorize a downstream FortiGate:**

**1.** Log in to the unauthorized, downstream device.

**2.** In the *Fabric Setup* step, click *Review Authorization on Root FortiGate*. A pop-up window opens to a log in screen for the root FortiGate.

<!-- page 4853 -->

**3.** Enter the log in credentials for the root FortiGate, then click *Login*. A list of pending authorizations is shown.

**4.** Select *Allow* and then click *OK* to authorize the downstream FortiGate. You can also select *Deny* to reject the authorization, or *Later* to postpone the decision to the next time that you log in. When authorization is allowed, the pop-up window closes, and the log in prompt shows that the downstream FortiGate has been authorized.

**5.** Click *Done* to log in to the downstream FortiGate.

### Authorizing a downstream FortiGate with serial certificate chain

In this example, a root FortiGate and a downstream FortiGate are configured as a Security Fabric. The downstream FortiGate joins with `authorization-request-type` set to `serial`, which uses the default factory certificate and serial numbers to establish the certificate chain. Both the root and downstream FortiGates must verify each other before the Security Fabric connection is established.

**To authorize a downstream FortiGate with serial certificate chain:**

**1.** On the downstream FortiGate, verify the certificate chain for the upstream (root) FortiGate and accept it:

```
# diagnose sys csf authorization pending-list
Type
                Serial
                                        IP Address
                                                               HA-Members
        Appliance
                        Path
----------------------------------------------------------------------------------------------
------------------------------------------
Upstream
                FGVMSLTM25095882
                                        172.18.64.3:41467
                        FGVMSLTM25095882
Certificate(0):
        Subject:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN
= FGVMSLTM25095882, emailAddress = support@fortinet.com
        Issuer:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate
Authority, CN = fortinet-subca2001, emailAddress = support@fortinet.com
        Valid from:
                     2025-08-20 22:31:56
                                          GMT
        Valid to:
                     2056-05-26 20:48:33
                                          GMT
# diagnose sys csf authorization accept FGVMSLTM25095882
Action saved in system.csf.trusted-list
```

<!-- page 4854 -->
**2.** On the root FortiGate, verify the certificate chain for the downstream FortiGate and accept it:

```
# diagnose sys csf authorization pending-list
Type
                Serial
                                        IP Address
                                                               HA-Members
        Appliance
                        Path
----------------------------------------------------------------------------------------------
------------------------------------------
Downstream
                FGVMSLTM25096331
                                        172.18.64.3:41489
                                                               FGVMSLTM25096332
        fortigate
                        FGVMSLTM25095882:FGVMSLTM25096331
Certificate(0):
        Subject:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN
= FGVMSLTM25096331, emailAddress = support@fortinet.com
        Issuer:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate
Authority, CN = fortinet-subca2001, emailAddress = support@fortinet.com
        Valid from:
                     2025-09-22 22:42:04
                                          GMT
        Valid to:
                     2056-05-26 20:48:33
                                          GMT
# diagnose sys csf authorization accept FGVMSLTM25096331
Action saved in system.csf.trusted-list
```

**3.** On the downstream FortiGate, confirm that the upstream connection status is authorized:

```
# diagnose sys csf upstream
Upstream Information:
Serial Number:FGVMSLTM25095882
IP:10.6.30.146
Connecting interface:port1
Connection status:Authorized
```

After authorization, the serial numbers are saved in the `cn` field in the `trusted-list` on both FortiGates. On the downstream FortiGate, the trusted list entry for the upstream shows the `role` set to `upstream`:

```
# show system csf
config system csf
    set status enable
    set upstream "10.6.30.146"
    set authorization-request-type serial
    set downstream-access enable
    set downstream-accprofile "prof_admin"
    config trusted-list
        edit "upstream"
            set role upstream
            set index 1024
            set cn "FGVMSLTM25095882" "FGVMSLTM25095884"
        next
    end
end
```

<!-- page 4855 -->
### Triggering authorization from the GUI

A downstream device can be authorized in the root FortiGate's GUI by using the *Firmware & Registration* page (see Authorizing devices on page 4239 for more information).

**To authorize a downstream FortiGate from the Firmware & Registration page:**

**1.** Go to *System > Firmware & Registration*. **2.** Select the unauthorized device and click *Authorization > Authorize*.

A notification appears in the top-right corner once the device is authorized. **3.** Refresh the page. The FortiGate's status is now *Online*.

The downstream FortiGate must also approve the upstream (root) FortiGate to complete the connection. On the downstream FortiGate, review the pending authorization request for the upstream FortiGate, verify the displayed certificate and serial number, then approve it. The authorization request for the upstream FortiGate appears in the pending list on the downstream FortiGate, where you can accept or deny it after verifying the certificate chain.

### Registering the downstream devices to FortiCloud

In this example, a downstream FortiGate has just been authorized, but it is not registered to a FortiCloud account. A device can be registered on the root FortiGate to a FortiCloud account.

**To register the downstream FortiGate from the root:**

**1.** Log in to the root FortiGate and go to *System > Firmware & Registration* **2.** Select an unregistered device and click *Register*. The *Device Registration* pane opens.

<!-- page 4856 -->

**3.** Enter the required information (password, country/region, reseller, and end-user type).

**4.** Click *Submit*. The *Registration Summary* pane opens. **5.** Click *Close*.

You can use IPAM to automatically assign subnets to downstream FortiGates to prevent duplicate IP addresses from overlapping within the same Security Fabric. See IPAM on page 580.

### Deauthorizing a device

A device can be deauthorized to remove it from the Security Fabric in the root FortiGate's GUI by using the *Firmware & Registration* page (see Authorizing devices on page 4239 for more information).

**To deauthorize a device from the Firmware & Registration page:**

**1.** Go to *System > Firmware & Registration*. **2.** Select the authorized device and click *Authorization > Deauthorize*.

<!-- page 4857 -->

A notification appears in the top-right corner once the device is deauthorized. **3.** Refresh the page. The FortiGate is moved to the bottom of the list, and it's status is *Unauthorized*.

After a device is deauthorized, the serial number is saved in a trusted list that can be viewed in the CLI using the `show system csf` command. For example, this result shows a deauthorized FortiSwitch:

```
show system csf
    config system csf
        set status enable
        set group-name "Office-Security-Fabric"
        set group-password ************
        config trusted-list
            edit "FGT6HD391800000"
        next
            edit "S248DF3X1700000"
                set action deny
            next
        end
    end
```

### CLI commands

Use the following commands to view, accept, and deny authorization requests, to view upstream and downstream devices, and to list or test Fabric devices:

| **Command** | **Description** |
|---|---|
| `diagnose sys csf` `authorization pending-` `list` | View pending authorization requests on the root FortiGate (downstream requests) and on the downstream FortiGate (upstream request). |
| `diagnose sys csf` `authorization accept` `<serial number> [name]` | Authorize a device to join the Security Fabric. |
| `diagnose sys csf` `authorization deny` `<serial number> [name]` | Deny a device from joining the Security Fabric. |
| `diagnose sys csf downstream` | Show connected downstream FortiGates. |
| `diagnose sys csf downstream-` `devices <device type>` | Show downstream fabric devices. |
| `diagnose sys csf upstream` | Show connected upstream devices. |
| `diagnose sys csf fabric-` `device list` | List all known Fabric devices. |
| `diagnose sys csf global` | Show a summary of all connected members in Security Fabric. |

<!-- page 4858 -->

### Desynchronizing settings

By default, the settings for FortiAnalyzer logging, central management, sandbox inspection, and FortiClient EMS are synchronized between all FortiGates in the Security Fabric.

**To disable automatic synchronization:**

```
config system csf
    set configuration-sync local
end
```

## Configuring logging and analytics

FortiAnalyzer or Cloud Logging is a required component for the Security Fabric. Either FortiAnalyzer, FortiAnalyzer Cloud, or FortiGate Cloud can be used to meet this requirement. These settings are configured on the *Logging & Analytics* card on the *Security Fabric > Fabric Connectors* page. If there are multiple services enrolled on the FortiGate, the preference is: FortiAnalyzer Cloud logging, FortiAnalyzer logging, then FortiGate Cloud logging.

The following topics provide more information about configuring the logging and analytics connector:

- Configuring FortiAnalyzer on page 4859

- Configuring cloud logging on page 4861

### Logs Sent daily chart for remote logging sources

The *Logs Sent* widget displays a chart for a select remote logging source (FortiAnalyzer, FortiGate Cloud, and FortiAnalyzer Cloud). Once configured, the same data is available on the *FortiAnalyzer* and *Cloud Logging* tabs of the *Logging & Analytics* card.

**To add the Logs Sent widget:**

**1.** Go to *Dashboard > Status* and click *Add Widget*. **2.** Search for *Logs Sent* and click to add the widget to the dashboard. **3.** Select a *Logging Source* (*FortiAnalyzer*, *FortiAnalyzer Cloud*, or *FortiGate Cloud*). *FortiAnalyzer Cloud* is used in this example. **4.** Click *OK* and click *Close*. The *FortiAnalyzer Logs Sent Daily* widget is displayed in the dashboard.

<!-- page 4859 -->

**To view the chart on the Logging & Analytics card:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. The *Logging Settings* pane is displayed. **2.** Go to the *FortiAnalyzer* or *Cloud Logging* tabs to view the *Remote Logs Sent Daily* chart. *FortiAnalyzer* *Cloud* is used in this example.

**3.** Click *OK* to close the pane.

### Configuring FortiAnalyzer

FortiAnalyzer allows the Security Fabric to show historical data for the Security Fabric topology and logs for the entire Security Fabric. For more information about using FortiAnalyzer, see the FortiAnalyzer Administration Guide.

**To authorize a FortiAnalyzer in the Security Fabric:**

**1.** In FortiAnalyzer, configure the authorization address and port: **a.** Go to *System Settings > Settings*. **b.** In the *Fabric Authorization* section, enter an *Authorization Address* and *Authorization Port*. This is used to access the FortiAnalyzer login screen.

**c.** Click *Apply*. **2.** In FortiOS, go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **3.** On the *FortiAnalyzer* tab, set the *Status* to *Enabled*. **4.** Enter the FortiAnalyzer IP in the *Server* field. **5.** Optionally, configure the remaining log settings:

<!-- page 4860 -->

| *Upload option* | Select the frequency of log uploads to the remote device: • *Real Time*: logs are sent to the remote device in real time. • *Every Minute*: logs are sent to the remote device once every minute. This option is unavailable if the Security Fabric connection is configured. • *Every 5 Minutes*: logs are sent to the remote device once every five minutes. This is the default option. This option is unavailable if the Security Fabric connection is configured. • `store-and-upload`: store logs to a local disk before uploading to FortiAnalyzer or FortiManager at a scheduled time. This option is only available in the CLI. |
|---|---|
| *Allow access to FortiGate* *REST API* | Define access to FortiGate REST API: • *Enable*: the REST API accesses the FortiGate topology and shares data and results. • *Disable*: the REST API does not share data and results. |
| *Verify FortiAnalyzer* *certificate* | Define the FortiAnalyzer certificate verification process: • *Enable*: the FortiGate will verify the FortiAnalyzer serial number against the FortiAnalyzer certificate. When verified, the serial number is stored in the FortiGate configuration. • *Disable*: the FortiGate will not verify the FortiAnalyzer certificate against the serial number. |

**6.** Click *OK*. The FortiAnalyzer *Connection status* is *Unauthorized* and a pane might open to verify the FortiAnalyzer's serial number.

**7.** Click *Accept*. **8.** Double-click the *Logging & Analytics* card again. **9.** Click OK in the confirmation popup to open a window to authorize the FortiGate on the FortiAnalyzer. A login screen opens in a new browser window. **10.** Enter the username and password, then click *Login*.

<!-- page 4861 -->

The authorization dialog opens. **11.** Select *Approve* in the row for the FortiGate, and then click *OK* to authorize the FortiGate.

**12.** In FortiOS, *Connection status* is now *Authorized* on the *Logging Settings* pane.

FortiGates with a FortiAnalyzer Cloud license can send all logs to FortiAnalyzer Cloud.

### Configuring cloud logging

There are two options available in the *Cloud Logging* tab of the *Logging & Analytics* connector card: *FortiGate* *Cloud* and *FortiAnalyzer Cloud*. If there are multiple services enrolled on the FortiGate, the preference is: FortiAnalyzer Cloud logging, FortiAnalyzer logging, then FortiGate Cloud logging.

This topic covers the following cloud logging aspects:

<!-- page 4862 -->

- Configuring FortiGate Cloud

- Registration and activation

- Enabling logging to FortiGate Cloud

- Logging into the FortiGate Cloud portal

- Configuring a Security Fabric with FortiGate Cloud logging

- Cloud sandboxing

- Configuring FortiAnalyzer Cloud

### Configuring FortiGate Cloud

FortiGate Cloud is a hosted security management and log retention service for FortiGate devices. It provides centralized reporting, traffic analysis, configuration management, and log retention without the need for additional hardware or software.

FortiGate Cloud offers a wide range of features:

- **Simplified central management** FortiGate Cloud provides a central GUI to manage individual or aggregated FortiGate and FortiWiFi devices. Adding a device to the FortiGate Cloud management subscription is straightforward. FortiGate Cloud has detailed traffic and application visibility across the whole network.

- **Hosted log retention with large default storage allocated** Log retention is an integral part of any security and compliance program, but administering a separate storage system is onerous. FortiGate Cloud takes care of this automatically and stores the valuable log information in the cloud. Different types of logs can be stored, including Traffic, System Events, Web, Applications, and Security Events.

- **Monitoring and alerting in real time** Network availability is critical to a good end-user experience. FortiGate Cloud enables you to monitor your FortiGate network in real time with different alerting mechanisms to pinpoint potential issues. Alerting mechanisms can be delivered via email.

- **Customized or pre-configured reporting and analysis tools** Reporting and analysis are your eyes and ears into your network’s health and security. Pre-configured reports are available, as well as custom reports that can be tailored to your specific reporting and compliance requirements. The reports can be emailed as PDFs, and can cover different time periods.

- **Maintain important configuration information uniformly** The correct configuration of the devices within your network is essential for maintaining optimum performance and security posture. In addition, maintaining the correct firmware (operating system) level allows you to take advantage of the latest features.

- **Service security** All communication (including log information) between the devices and the cloud is encrypted. Redundant data centers are always used to give the service high availability. Operational security measures have been put in place to make sure your data is secure — only you can view or retrieve it.

For more information, refer to the FortiGate Cloud documentation.

<!-- page 4863 -->

When you run a function in FortiGate Cloud that applies to FortiGates, such as running a script, FortiGate Cloud may not pass the actual username of the user who performed the action to FortiOS:

- For remotely accessing a FortiGate from FortiGate Cloud, if the FortiGate Cloud administrator has enabled *Cloud Access Anonymous Mode*, FortiGate Cloud passes the username of the FortiGate Cloud user who performed the action as a randomized *@fortigatecloud.com* email address, such as *4aa567e55bc8@fortigatecloud.com*, to FortiOS. If the FortiGate Cloud admin has disabled *Cloud Access Anonymous Mode*, FortiGate Cloud passes the actual username of the FortiGate Cloud user who performed the action to FortiOS.

- For other management features that a user can perform from FortiGate Cloud, such as running a script, FortiGate Cloud passes the username of the FortiGate Cloud user who performed the action as *FortiGateCloud* to FortiOS. Consequently, when viewing logs on the affected FortiGate, you may see *4aa567e55bc8@fortigatecloud.com* or *FortiGateCloud* as a username. For managed security service provider customers, this provides enhanced security by preventing subusers from seeing the primary account email address in the FortiGate logs.

For FortiGates managed by FortiGate Cloud, automatic firmware patch may be enabled depending on the FortiGate Cloud version and portal in use. See the Administration Guide for the applicable FortiGate Cloud version and portal:

- Standard Portal Administration Guide

- 25.1.a Portal (Beta) Administration Guide

- Premium Portal Administration Guide

**Registration and activation**

Before you can activate a FortiGate Cloud account, you must register your device first.

FortiGate Cloud accounts can be registered manually through the FortiGate Cloud website, https://www.forticloud.com, or you can easily register and activate your account directly from your FortiGate.

**To activate your FortiGate Cloud account:**

**1.** On your device, go to *Dashboard > Status*. **2.** In the *FortiGate Cloud* widget, click the *Not Activated > Activate* button in the *Status* field. **3.** A pane will open asking you to register your FortiGate Cloud account. Click *Create Account*, enter your information, view and accept the terms and conditions, and then click *OK*. **4.** A second dialogue window opens, asking you to enter your information to confirm your account. This sends a confirmation email to your registered email. The dashboard widget then updates to show that confirmation is required. **5.** Open your email, and follow the confirmation link it contains. A FortiGate Cloud page will open, stating that your account has been confirmed. The *Activation Pending* message on the dashboard will change to state the type of account you have, and will provide a link to the FortiGate Cloud portal.

<!-- page 4864 -->

**Enabling logging to FortiGate Cloud**

**To enable logging to FortiGate Cloud:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **2.** On the *Cloud Logging* tab, set *Type* to *FortiGate Cloud*. **3.** Select an upload option:

- *Real Time*: logs are sent to the cloud device in real time.

- *Every Minute*: logs are sent to the cloud device once every minute.

- *Every 5 Minutes*: logs are sent to the cloud device once every five minutes (default).

If the Security Fabric connection is configured, only the *Real Time* option is available.

**4.** Click *OK*.

**Logging into the FortiGate Cloud portal**

Once logging has been configured and you have registered your account, you can log into the FortiGate Cloud portal and begin viewing your logging results. There are two methods to reach the FortiGate Cloud portal:

- If you have direct network access to the FortiGate: **a.** Go to *Dashboard > Status*. **b.** In the *FortiGate Cloud* widget, in the *Status* field, click *Activated > Launch Portal*, or, in the *Licenses* widget, click *Support > Login to My Account*.

- If you do not have access to the FortiGate’s interface, visit the FortiGate Cloud website (https://www.forticloud.com) and log in remotely, using your email and password. It will ask you to confirm the FortiGate Cloud account you are connecting to and then you will be granted access.

**Configuring a Security Fabric with FortiGate Cloud logging**

A Security Fabric can be created on the root device using FortiGate Cloud for cloud logging. When the FortiCloud account enforcement is enabled (by default), members joining the Fabric must be registered to the same FortiCloud account. Devices that are not activated with FortiCloud are also allowed.

For example, the root FortiGate (FGT_10_101F) is configured with FortiGate Cloud logging. In the Security Fabric settings, the *FortiCloud account enforcement* option is enabled by default. The downstream FortiGate, FGT-F-VM, with the same FortiCloud account ID is able to join the Fabric.

**To configure a Security Fabric with FortiCloud logging in the GUI:**

**1.** Configure the Security Fabric settings on the root FortiGate (see Configuring the root FortiGate and downstream FortiGates on page 4848). The *FortiCloud account enforcement* setting is enabled by default.

<!-- page 4865 -->

**2.** Configure FortiCloud logging on the root FortiGate: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **b.** On the *Cloud Logging* tab, set *Type* to *FortiGate Cloud*.

**c.** Click *OK*. **3.** Configure the FGT-F-VM to join the Security Fabric: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** Set *Security Fabric role* to *Join Existing Fabric*. **c.** Click *OK*. The FortiGate is authorized and successfully joins the Security Fabric. **4.** Check the FortiCloud logging settings: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **b.** Go to the *Cloud Logging* tab. The settings are automatically retrieved from the root FortiGate and the *Account* is the same.

<!-- page 4866 -->

**To configure a Security Fabric with FortiCloud logging in the CLI:**

```
config log fortiguard setting
    set status enable
    set upload-option realtime
end
```

The FortiCloud account enforcement setting is enabled by default in the Security Fabric settings:

```
show system csf
    config system csf
        set status enable
        set group-name "CSF_101"
        set forticloud-account-enforcement enable
    end
```

**Cloud sandboxing**

FortiGate Cloud can be used for automated sample tracking, or sandboxing, for files from a FortiGate. This allows suspicious files to be sent to be inspected without risking network security. If the file exhibits risky behavior, or is found to contain a virus, a new virus signature is created and added to the FortiGuard antivirus signature database.

See Configuring sandboxing on page 4904 for instructions to configure FortiGate Cloud Sandbox. Sandboxing results are shown on the *Sandbox* tab in the FortiGate Cloud portal.

### Configuring FortiAnalyzer Cloud

FortiAnalyzer Cloud differs from FortiAnalyzer in the following ways:

- You cannot enable FortiAnalyzer Cloud in `vdom override-setting` when global FortiAnalyzer Cloud is disabled.

- You must use the CLI to retrieve and display logs sent to FortiAnalyzer Cloud. The FortiOS GUI is not supported.

<!-- page 4867 -->

- You cannot enable FortiAnalyzer Cloud and FortiGate Cloud at the same time.

For more information, see Licensing in the FortiAnalyzer Cloud Deployment Guide.

In the *Security Fabric > Fabric Connectors > Logging & Analytics* card settings, *FortiAnalyzer Cloud* is grayed out when you do not have a FortiAnalyzer Cloud entitlement. When you have a FortiAnalyzer Cloud entitlement, *FortiAnalyzer Cloud* is available and you can authenticate by the certificate.

In FortiAnalyzer Cloud, you can view logs from FortiOS in the *Event > All Types* page.

**To configure FortiAnalyzer Cloud logging in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **2.** Select the *Cloud Logging* tab and set the *Type* to *FortiAnalyzer Cloud*. **3.** Optionally, configure the remaining log settings:

| *Upload option* | Select the frequency of log uploads to the remote device: • *Real Time*: logs are sent to the remote device in real time. • *Every Minute*: logs are sent to the remote device once every minute. This option is unavailable if the Security Fabric connection is configured. • *Every 5 Minutes*: logs are sent to the remote device once every five minutes. This is the default option. This option is unavailable if the Security Fabric connection is configured. |
|---|---|
| *Allow access to FortiGate* *REST API* | Define access to FortiGate REST API: • *Enable*: the REST API accesses the FortiGate topology and shares data and results. • *Disable*: the REST API does not share data and results. |
| *Verify FortiAnalyzer Cloud* *certificate* | Define the FortiAnalyzer Cloud certificate verification process: • *Enable*: the FortiGate will verify the FortiAnalyzer Cloud serial number against the FortiAnalyzer certificate. When verified, the serial number is stored in the FortiGate configuration. • *Disable*: the FortiGate will not verify the FortiAnalyzer Cloud certificate against the serial number. |

**4.** Click *OK*. A prompt appears to verify the FortiAnalyzer Cloud serial number.

<!-- page 4868 -->

**5.** Click *Accept*. **6.** The verified FortiAnalyzer Cloud certificate appears in the settings.

**To enable FortiAnalyzer Cloud logging in the CLI:**

**1.** Configure the FortiAnalyzer Cloud settings:

```
config log fortianalyzer-cloud setting
    set status enable
    set ips-archive disable
    set certificate-verification enable
    set serial "FAZVCLTM19000000"
    set access-config enable
    set enc-algorithm high
    set ssl-min-proto-version default
    set conn-timeout 10
    set monitor-keepalive-period 5
    set monitor-failure-retry-period 5
    set upload-option realtime
end
```

**2.** Configure the FortiAnalyzer Cloud filters:

```
config log fortianalyzer-cloud filter
    set severity information
    set forward-traffic disable
    set local-traffic disable
    set multicast-traffic disable
    set sniffer-traffic disable
    set anomaly disable
    set voip disable
    set dlp-archive disable
end
```

<!-- page 4869 -->
**To disable FortiAnalyzer Cloud logging for a specific VDOM in the CLI:**

**1.** Enable override FortiAnalyzer in the general log settings:

```
config log setting
    set faz-override enable
end
```

**2.** Disable the override FortiAnalyzer Cloud setting:

```
config log fortianalyzer-cloud override-setting
    set status disable
end
```

**To set FortiAnalyzer Cloud logging to filter for a specific VDOM in the CLI:**

**1.** Enable override FortiAnalyzer in the general log settings:

```
config log setting
    set faz-override enable
end
```

**2.** Enable the override FortiAnalyzer Cloud setting:

```
config log fortianalyzer-cloud override-setting
    set status enable
end
```

**3.** Configure the override filters for FortiAnalyzer Cloud:

```
config log fortianalyzer-cloud override-filter
    set severity information
    set forward-traffic disable
    set local-traffic disable
    set multicast-traffic disable
    set sniffer-traffic disable
    set anomaly disable
    set voip disable
    set dlp-archive disable
end
```

**To display FortiAnalyzer Cloud logs in the CLI:**

```
# ​execute log filter device fortianalyzer-cloud
# execute log filter category event
# execute log display​
```

**Sample log**

```
date=2019-05-01 time=17:57:45 idseq=60796052214644736 bid=100926 dvid=1027 itime="2019-05-01
17:57:48" euid=3 epid=3 dsteuid=0 dstepid=3 logver=602000890 logid=0100032002 type="event"
subtype="system" level="alert" srcip=10.6.30.254 dstip=10.6.30.9 action="login" msg="Administrator
ddd login failed from https(10.6.30.254) because of invalid user name" logdesc="Admin login
failed" sn="0" user="ddd" ui="https(10.6.30.254)" status="failed" reason="name_invalid"
method="https" eventtime=1556758666274548325 devid="FG5H1E5818900000" vd="root" dtime="2019-05-01
17:57:45" itime_t=1556758668 devname="FortiGate-501E"
date=2019-05-01 time=17:57:21 idseq=60796052214644736 bid=100926 dvid=1027 itime="2019-05-01
17:57:23" euid=3 epid=3 dsteuid=0 dstepid=3 logver=602000890 logid=0100044546 type="event"
subtype="system" level="information" action="Edit" msg="Edit log.fortianalyzer-cloud.filter "
logdesc="Attribute configured" user="admin" ui="ssh(10.6.30.254)" cfgtid=164757536
cfgpath="log.fortianalyzer-cloud.filter" cfgattr="severity[information->critical]"
eventtime=1556758642413367644 devid="FG5H1E5818900000" vd="root" dtime="2019-05-01 17:57:21"
itime_t=1556758643 devname="FortiGate-501E"
```

<!-- page 4870 -->
## Configuring FortiClient EMS

The FortiGate Security Fabric root device can link to FortiClient Endpoint Management System (EMS) and FortiClient EMS Cloud (a cloud-based EMS solution) for endpoint connectors and automation. Multiple EMS servers can be added to the Security Fabric, including FortiClient EMS Cloud server. EMS settings are synchronized between all Fabric members.

FortiGates with FortiCare Premium or FortiCare Elite have 3 free seats to FortiClient EMS Cloud. See FortiCloud Subscriptions for details.

To enable cloud-based EMS services, the FortiGate must be registered to FortiCloud with an appropriate user account. The following examples presume that the EMS certificate has already been configured.

**To add an on-premise FortiClient EMS server to the Security Fabric in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **2.** Enable an EMS, and set *Type* to *FortiClient EMS*. **3.** Enter a name and IP address or FQDN. When connecting to a multitenancy-enabled EMS, Fabric connectors must use an FQDN to connect to EMS, where the FQDN hostname matches a site name in EMS (including "Default"). The following are examples of FQDNs to provide when configuring the connector to connect to the default site and to a site named SiteA, respectively: default.ems.yourcompany.com, sitea.ems.yourcompany.com. See Multitenancy. **4.** Optionally, enable *EMS External Feed*. See Malware external feed from EMS on page 2585 for more information about using this setting in an AV profile. **5.** Click *OK*. A window appears to verify the EMS server certificate:

<!-- page 4871 -->

**6.** Click *Accept*. The *Connection status* is now *Connected*:

**7.** If the device is not authorized, log in to the FortiClient EMS to authorize the FortiGate under *Administration* *> Fabric Devices*. In FortiClient 7.2.5 and above, approvals are performed under *Fabric & Connectors > Fabric Devices*.

**To add a FortiClient EMS Cloud server to the Security Fabric in the GUI:**

FortiClient EMS Cloud can only be configured when the FortiGate is registered to FortiCloud and the EMS Cloud entitlement is verified. If the FortiCloud account does not pass the FortiClient EMS Cloud entitlement check, the option is not selectable in the FortiClient EMS connector settings.

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **2.** Set the *Type* to *FortiClient EMS Cloud*. **3.** Enter a name. **4.** Click *OK*. A window appears to verify the EMS server certificate. **5.** Click *Accept*. The *Connection status* is now *Connected*.

<!-- page 4872 -->

**To test connectivity with the EMS server:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **2.** In the *Connection status* section, click *Refresh*.

**To add an on-premise FortiClient EMS server to the Security Fabric in the CLI:**

```
config endpoint-control fctems
    edit {1 | 2 | 3 | 4 | 5}
        set status {enable | disable}
        set name <string>
        set server <ip_address>
        set certificate <string>
        set https-port <integer>
        set source-ip <ip_address>
    next
end
```

The `https-port` is the EMS HTTPS access port number, and the `source-ip` is the REST API call source IP address.

**To add a FortiClient EMS Cloud server to the Security Fabric in the CLI:**

```
config endpoint-control fctems
    edit {1 | 2 | 3 | 4 | 5}
        set status {enable | disable}
        set name <string>
        set fortinetone-cloud-authentication enable
        set certificate <string>
    next
end
```

**To verify the EMS Cloud entitlement in the CLI:**

```
# diagnose test update info
```

**To verify an EMS certificate in the CLI:**

```
# execute fctems verify ems137
        Subject:
                     C = CA, ST = bc, L = burnaby, O = devqa, OU = top3, CN =
sys169.qa.fortinet.cm, emailAddress = xxxx@xxxxxxxx.xxx
        Issuer:
                     CN = 155-sub1.fortinet.com
        Valid from:
                     2017-12-05 00:37:57
                                          GMT
        Valid to:
                     2027-12-02 18:08:13
                                          GMT
        Fingerprint: D3:7A:1B:84:CC:B7:5C:F0:A5:73:3D:BB:ED:21:F2:E0
        Root CA:
                     No
        Version:
                     3
        Serial Num:
                01:86:a2
        Extensions:
                Name:
                          X509v3 Basic Constraints
                Critical: yes
                Content:
                CA:FALSE
                Name:
                          X509v3 Subject Key Identifier
                Critical: no
                Content:
                35:B0:E2:62:AF:9A:7A:E6:A6:8E:AD:CB:A4:CF:4D:7A:DE:27:39:A4
                Name:
                          X509v3 Authority Key Identifier
                Critical: no
                Content:
                keyid:66:54:0F:78:78:91:F2:E4:08:BB:80:2C:F6:BC:01:8E:3F:47:43:B1
DirName:/C=CA/ST=bc/L=burnaby/O=devqa/OU=top3/CN=fac155.fortinet.com/emailAddress=xyguo@fortinet.c
om
serial:01:86:A4
                Name:
                          X509v3 Subject Alternative Name
                Critical: no
                Content:
                DNS:sys169.qa.fortinet.cm
                Name:
                          X509v3 Key Usage
                Critical: no
                Content:
                Digital Signature, Non Repudiation, Key Encipherment, Data Encipherment, Key
Agreement, Certificate Sign, CRL Sign, Encipher Only, Decipher Only
                Name:
                          X509v3 Extended Key Usage
                Critical: no
                Content:
                TLS Web Server Authentication, TLS Web Client Authentication
EMS configuration needs user to confirm server certificate.
Do you wish to add the above certificate to trusted remote certificates? (y/n)y
```

<!-- page 4873 -->
### FortiClient multi-tenancy

Multi-tenancy gives administrators the flexibility to deploy a single FortiGate with access to multiple FortiClient EMS servers, or a single FortiClient EMS with multiple tenants. The FortiGate can support up to seven EMS servers in a single VDOM. When multi-VDOM is enabled on the FortiGate, each VDOM can override the global EMS configurations to connect to their own EMS servers.

<!-- page 4874 -->

The override feature requires FortiClient EMS 7.2.1 and later, and FortiGate running FOS 7.4.0 or later. To use override with FortiClient EMS Cloud, a FortiGate must be running FOS 7.4.4 or later. To connect to a FortiClient Cloud instance registered under a FortiCloud sub-OU in the GUI, a FortiGate must be running FOS 7.6.1 or later.

This functionality can be applied to MSSP (managed security service provider) configurations, and each VDOM has its own *FortiClient EMS* card for the EMS server or instance.

The following reference table provides a high-level view of single versus multi-tenancy scenarios, depending on the status of the FortiGate (whether VDOM is enabled or disabled) and FortiClient EMS:

| **FortiGate** | **Single FortiClient EMS** **instance** | **Multiple FortiClient** **EMS instances** | **Single FortiClient EMS** **instance with multi-** **tenancy** |
|---|---|---|---|
| **No VDOM** | Single tenant | Multi-tenancy without override | Multi-tenancy without override |
| **VDOM** | Global FortiClient EMS multi-tenancy | Multi-tenancy with override | Multi-tenancy with override |

These scenarios can further be demonstrated as follows:

- No VDOM:

- VDOM:

<!-- page 4875 -->

### Basic configurations

In a single VDOM configuration, you can configure multiple EMS servers.

**To configure FortiClient EMS servers in a single VDOM set up:**

**1.** Go to *Security Fabric > Fabric Connectors*. **2.** Double-click on the *FortiClient EMS* card to edit. **3.** For each EMS server, click *Enabled*, and fill in the configurations for that EMS server. **4.** Click *OK* to save the settings.

In a multi-VDOM configuration, first configure the global EMS configurations, then configure override on each VDOM. If a VDOM does not enable override, it will inherit the global configurations.

**To configure FortiClient EMS servers in a multi-VDOM set up:**

**1.** In the Global VDOM, go to *Security Fabric > Fabric Connectors*. **2.** Double-click on the *FortiClient EMS* card to edit. **3.** For each EMS server, click *Enabled*, and fill in the configurations for that EMS server. **4.** Click *OK* to save the settings. **5.** Enter a VDOM. **6.** From the CLI, edit the following settings:

```
config endpoint-control settings
    set override enable
end
```

**7.** Back in the GUI, go to *Security Fabric > Fabric Connectors*. **8.** Configure each EMS server as needed. **9.** Click *OK* to save.

### Advanced configurations

FortiGate supports connecting to a FortiClient Cloud instance registered under a sub-OU in FortiCloud. Furthermore, a FortiGate can override FortiClient Cloud access key setting on a per-VDOM basis. With these enhancements, a FortiGate can support FortiClient Cloud in multi-tenancy scenarios.

This feature includes the following scope and limitations:

- The FortiGate will perform an entitlement check on the registered FortiCloud Account to verify a FortiClient Cloud entitlement exists on the root FortiCloud account. If the FortiGate has no FortiClient Cloud entitlement, you cannot select the FortiClient EMS Cloud type or input an access key.

- Using the FortiClient Cloud access key, a FortiGate can connect to a FortiClient Cloud instance belonging to a sub-OU in the same FortiCloud account or a different FortiCloud account.

- Within the same VDOM, the FortiGate can have an EMS connector connecting to multiple FortiClient Cloud instances.

<!-- page 4876 -->

The FortiClient Cloud access key can be implemented in the `cloud-authentication-access-key` parameter in the CLI.

```
config endpoint-control fctems-override
    edit 1
        set status enable
        set name <name>
        set fortinetone-cloud-authentication enable
        set cloud-authentication-access-key <key>
    next
end
```

### Examples

**Example 1: Enabling override on the root VDOM using the CLI**

**To enable override on the root VDOM in the CLI:**

**1.** Enable override on the required VDOMs:

```
config endpoint-control settings
    set override enable
end
```

**2.** Configure the EMS server on the desired VDOM:

```
(root) config endpoint-control fctems-override
    edit 1
        set status enable
        set name "ems140_root"
        set server "172.16.200.140"
        set serial-number "FCTEMS8821******"
        set tenant-id "00000000000000000000000000000000"
        set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
common-tags-api tenant-id single-vdom-connector
    next
    edit 2
        set name "ems133_root"
        set server "172.16.200.133"
    next
end
```

**Example 2: Connecting to different FortiClient Cloud instances**

In this example, a FortiGate will connect to different FortiClient Cloud instances between the Global EMS connector, root and vdom1.

**To connect to different FortiClient Cloud instances in the CLI:**

**1.** Obtain the access by from FortiClient Cloud by going to *FortiCloud > FortiClient Cloud*. **2.** Click *Access Key* and switch to the *FortiGate Access Key* tab.

<!-- page 4877 -->

**3.** Click *Create New Key* to generate a new key.

**4.** Repeat this for another FortiClient Cloud instance to be applied to vdom1. **5.** On the FortiGate with multi-VDOM enabled, configure the Global EMS connector:

```
config global
    config endpoint-control fctems
        edit 2
            set status enable
            set name "Cloud_EMS_Global"
            set fortinetone-cloud-authentication enable
            set serial-number "FCTEMSXXXXXXXXXX"
            set tenant-id "00000000000000000000000000000000"
        next
    end
end
```

**6.** Switch to and configure the root VDOM:

```
config vdom
    edit root
        config endpoint-control settings
            set override enable
        end
        config endpoint-control fctems-override
            edit 1
                set status enable
                set name "cloud_ems_root"
                set fortinetone-cloud-authentication enable
                set cloud-authentication-access-key "XXXXXXXXXXXXXXXXXXXX"
                set serial-number "FCTEMSXXXXXXXXXX"
                set tenant-id "00000000000000000000000000000000"
            next
        end
    next
end
```

**7.** Repeat the same steps for vdom1:

```
config vdom
    edit vdom1
        config endpoint-control settings
            set override enable
        end
        config endpoint-control fctems-override
            edit 1
                set status enable
                set name "cloud_vdom1"
                set fortinetone-cloud-authentication enable
                set cloud-authentication-access-key "XXXXXXXXXXXXXXXXXXXX"
                set serial-number "FCTEMSXXXXXXXXXX"
                set tenant-id "00000000000000000000000000000000"
            next
        end
    next
end
```

<!-- page 4878 -->
**8.** From the CLI, run the following commands to troubleshoot.

```
# diagnose endpoint filter show-large-data yes
# diagnose debug application fcnacd -1
# diagnose debug enable
```

A successful connection will look like the following:

```
…
[ec_ez_worker_base_prep_resolver:382] Outgoing interface index 0 for 1 (cloud_vdom1).
[ec_ez_worker_prep_data_url:190] Full URL: https://sf.00000-XXXXXXXXXXXXXXXXXXXX.fortinet-
ca2.fortinet.com/api/v1/system/serial_number
[ec_ez_worker_base_prep_ssl:429] verify peer method: 3, current ssl_cb: (nil), new ssl_cb:
0x55c1163571b0
[ec_ems_context_submit_work:642] Call submitted successfully.
    obj-id: 0, desc: REST API to get EMS Serial Number., entry: api/v1/system/serial_number.
[__match_server_cert_key:462] verify_peer_method: 3
```

**To connect to different FortiClient Cloud instances in the GUI:**

**1.** Obtain the access by from FortiClient Cloud by going to *FortiCloud > FortiClient Cloud*. **2.** Click *Access Key* and switch to the *FortiGate Access Key* tab. **3.** Click *Create New Key* to generate a new key.

**4.** Repeat this for another FortiClient Cloud instance to be applied to vdom1.

<!-- page 4879 -->

**5.** On the FortiGate with multi-vdom enabled, go to *Global*. **a.** Go to *Security Fabric > Fabric Connectors*. **b.** Edit the *FortiClient EMS* connector. **c.** Set *Status* to *Enabled*. **d.** Set *Type* to *FortiClient EMS Cloud*. **e.** Set *Name* to *Cloud_EMS_Global*. **f.** Set *Connect via* to *FortiCloud Account*. **g.** Click *OK* to save. Verify the certificate when prompted and continue saving the settings.

**6.** Switch to the root vdom. **a.** Go to *Security Fabric > Fabric Connectors*. **b.** Edit the *FortiClient EMS* connector. **c.** Set *Status* to *Enabled*. **d.** Set *Type* to *FortiClient EMS Cloud*. **e.** Set *Name* to *cloud_ems_root*. **f.** Set *Access key* to the key retrieved from FortiClient Cloud. **g.** Click *OK* to save.

<!-- page 4880 -->

**7.** Repeat the same steps above for vdom1.

### FortiClient EMS capabilities

FortiClient EMS supports many capabilities that are integrated with the FortiGate though the EMS connector. New versions of FortiClient EMS may support new capabilities. The FortiGate can detect and synchronize the capabilities from each EMS server as it establishes the EMS connection.

Use the `config endpoint-control fctems` command on FortiGate to enable the following capabilities:

| **Capability** | **Description** |
|---|---|
| fabric-auth | Allow this FortiGate to load the authentication page provided by EMS to authenticate itself with EMS. |
| silent-approval | Allow silent approval of non-root or FortiGate HA clusters on EMS in the Security Fabric. |
| **Capability** | **Description** |
|  | For an example, see Using EMS silent approval in the Security Fabric on page 4881. |
| websocket | Enable/disable websockets for this FortiGate. Override behavior using websocket-override. |
| websocket-malware | Allow this FortiGate to request malware hash notifications over websocket. |
| push-ca-certs | Enable/disable syncing deep inspection certificates with EMS. For an example, see Allowing deep inspection certificates to be synchronized to EMS and distributed to FortiClient on page 4882. |
| common-tags-api | Can receive tag information from New Common Tags API from EMS. |
| tenant-id | Allow this FortiGate to retrieve Tenant-ID from EMS. |
| client-avatars | Allow this FortiGate to retrieve avatars from EMS by fingerprint. |
| single-vdom-connector | Allow this FortiGate to create a VDOM connector to EMS. |
| fgt-sysinfo-api | Allow this FortiGate to send additional info to EMS. |
| ztna-server-info | Allow this FortiGate to send VDOM's ZTNA server information to EMS. |
| used-tags | Allow this FortiGate to send used-tag information to EMS through the FortiOS REST API. Requires FortiClient EMS 7.4.4 or later. With the `used-tags` capability set, FortiGate uses the REST API (`fabric/tag_list`) to: • Send the updated used-tag list to EMS when a tag is added, updated, or removed from FortiGate • Send an empty used-tag list to EMS when a VDOM is added or deleted on FortiGate • Send all used tags from all VDOMs on FortiGate • Send all used tags to EMS after a connection between FortiGate and EMS is restored after being down. |

<!-- page 4881 -->

### Using EMS silent approval in the Security Fabric

FortiClient EMS with Fabric authorization and silent approval capabilities can approve the root FortiGate in a Security Fabric once, and then silently approve remaining downstream FortiGates in the Fabric. Similarly in an HA scenario, an approval only needs to be made once to the HA primary unit. The remaining cluster members are approved silently.

**To use EMS silent approval:**

**1.** Configure the EMS entry on the root FortiGate or HA primary:

```
config endpoint-control fctems
    edit 1
        set status enable
        set name "ems139"
        set fortinetone-cloud-authentication disable
        set server "172.16.200.139"
        set https-port 443
        set source-ip 0.0.0.0
        set pull-sysinfo enable
        set pull-vulnerabilities enable
        set pull-tags enable
        set pull-malware-hash enable
        unset capabilities
        set call-timeout 30
        set websocket-override disable
    next
end
```

<!-- page 4882 -->
When the entry is created, the capabilities are unset by default. **2.** Authenticate the FortiGate with EMS:

```
# execute fctems verify ems_139
...
```

The FortiGate will enable the Fabric authorization and silent approval based on the EMS supported capabilities.

```
config endpoint-control fctems
    edit 1
        set server "172.18.62.12"
        set capabilities fabric-auth silent-approval websocket
    next
end
```

**3.** Configure a downstream device in the Security Fabric (see Configuring the root FortiGate and downstream FortiGates on page 4848 for more details). The downstream device will be silently approved. **4.** Configure a secondary device in an HA system (see HA active-passive cluster setup on page 4596 and HA active-active cluster setup on page 4598 for more details). The secondary device will be silently approved.

### Allowing deep inspection certificates to be synchronized to EMS and distributed to FortiClient

On FortiClient EMS versions that support `push CA certs` capability, the FortiGate will push CA certificates used in SSL deep inspection (see Deep inspection on page 3071 for more details) to the EMS server. On the EMS server, the CA certificates can be selected in the managed endpoint profiles so they can be installed on managed endpoints. FortiClient EMS 7.0.1 and later is required to use this feature.

**To configure deep inspection certificate synchronization to EMS:**

**1.** Configure the EMS Fabric connector:

```
config endpoint-control fctems
    edit 2
        set status enable
        set name "ems138"
        set fortinetone-cloud-authentication disable
        set server "172.16.200.138"
        set https-port 443
        set source-ip 0.0.0.0
        set pull-sysinfo enable
        set pull-vulnerabilities enable
        set pull-tags enable
        set pull-malware-hash enable
        set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
        set call-timeout 30
        set websocket-override disable
    next
end
```

<!-- page 4883 -->
**2.** Apply the certificate to an SSL/SSH profile for deep inspection:

```
config firewall ssl-ssh-profile
    edit "deep-inspection"
        set comment "Read-only deep inspection profile."
        config https
            set ports 443
            set status deep-inspection
        end
        ...
        set server-cert-mode re-sign
        set caname "Fortinet_CA_SSL"
        set untrusted-caname "Fortinet_CA_Untrusted"
    next
end
```

The default deep inspection profile, CA certificate, and untrusted CA certificates are used in this example. **3.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "deep-inspection"
        set srcintf "port14"
        set dstintf "port13"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set av-profile "default"
        set nat enable
    next
end
```

**4.** In EMS, verify that the CA certificate was pushed to EMS:

<!-- page 4884 -->

**a.** Go to *Endpoint Policy & Components > CA Certificates*.

**b.** Verify the certificate table to see that the EMS server received the CA certification from the different FortiGates. **5.** Select the CA certificate in the endpoint profile: **a.** Go to *Endpoint Profiles > System Settings* and edit a profile. The default profile is used in this example. **b.** In the *Other* section, enable *Install CA Certificate on Client* and select the *Fortinet_CA_SSL* certificate for the desired endpoint.

**c.** Click *Save*.

After the FortiClient endpoint is registered, it receives the CA certificate. When the FortiClient endpoint tries to access the internet through the FortiGate with the firewall policy that has deep inspection, no warning message is displayed. The server certificate is trusted with the installed CA certificate to complete the certificate chain.

**Verification**

Before configuring deep inspection certificate synchronization, a warning message is displayed when a FortiClient endpoint accesses the internet through the FortiGate with the firewall policy that has deep inspection. The FortiClient certificate store does not have the FortiGate's CA that is used in the deep inspection SSL/SSH profile.

For example, accessing https://www.facebook.com in Chrome shows a warning. In the address bar, clicking *Not* *secure > Certificate* opens the *Certificate* dialog, which indicates that *Windows does not have enough* *information to verify the certificate.*

<!-- page 4885 -->

After the EMS profile is pushed to FortiClient endpoint, the expected FortiGate's certificate is shown in its certificate store.

**To verify the deep inspection certificate synchronization:**

**1.** In Chrome, go to *Settings > Privacy and security* and open *Manage certificates*. **2.** Click the *Trusted Root Certification Authorities* tab. The FortiGate's certificate appears in the list.

**3.** On the FortiClient endpoint using Chrome, go to https://www.facebook.com. The website is displayed. **4.** In the address bar, click the padlock, then click *Certificate*. The dialog displays the valid certificate information.

<!-- page 4886 -->

**Diagnostics**

Use the `diagnose endpoint fctems json deep-inspect-cert-sync` command in FortiOS to verify the certificate information. In the following example, there are multiple VDOMs with FortiGates in HA mode.

**To verify the primary FortiGate:**

```
FGT_EC_Primary (global) # diagnose endpoint fctems json deep-inspect-cert-sync
JSON:
"""
{
  "fortigates":[
    "FG2K5E39169*****",
    "FG2K5E39169*****"
  ],
  "vdoms":[
    {
      "vdom":"root",
      "certs":[
        {
          "name":"Fortinet_CA_SSL",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID5jCCAs6g...Sfu+Q8zE8Crmt6L1X\/bv+q\\n-----END
CERTIFICATE-----\\n"
        },
        {
          "name":"Fortinet_CA_Untrusted",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID8DCCAtig...3zBbfzP+nVUpC\\nZDPRZA==\\n-----END
CERTIFICATE-----"
        }
      ]
    },
    {
      "vdom":"vdom1",
      "certs":[
        {
          "name":"Fortinet_CA_SSL",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID5jCCAs6g...Sfu+Q8zE8Crmt6L1X\/bv+q\\n-----END
CERTIFICATE-----\\n"
        },
        {
          "name":"Fortinet_CA_Untrusted",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID8DCCAtig...3zBbfzP+nVUpC\\nZDPRZA==\\n-----END
CERTIFICATE-----"
        }
      ]
    }
  ]
}
"""
```

<!-- page 4887 -->
**To verify the secondary FortiGate:**

```
FGT_EC_Secondary(global) # diagnose endpoint fctems json deep-inspect-cert-sync
JSON:
"""
{
  "fortigates":[
    "FG2K5E39169*****",
    "FG2K5E39169*****"
  ],
  "vdoms":[
    {
      "vdom":"root",
      "certs":[
        {
          "name":"Fortinet_CA_SSL",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID5jCCAs6g...Sfu+Q8zE8Crmt6L1X\/bv+q\\n-----END
CERTIFICATE-----\\n"
        },
        {
          "name":"Fortinet_CA_Untrusted",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID8DCCAtig...3zBbfzP+nVUpC\\nZDPRZA==\\n-----END
CERTIFICATE-----"
        }
      ]
    },
    {
      "vdom":"vdom1",
      "certs":[
        {
          "name":"Fortinet_CA_SSL",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID5jCCAs6g...Sfu+Q8zE8Crmt6L1X\/bv+q\\n-----END
CERTIFICATE-----\\n"
        },
        {
          "name":"Fortinet_CA_Untrusted",
          "cert":"-----BEGIN CERTIFICATE-----\\nMIID8DCCAtig...3zBbfzP+nVUpC\\nZDPRZA==\\n-----END
CERTIFICATE-----"
        }
      ]
    }
  ]
}
"""
```

<!-- page 4888 -->
### Allowing FortiClient EMS connectors to trust EMS server certificate renewals based on the CN field

When a FortiGate establishes a Fabric connection with FortiClient EMS, the FortiGate must trust the CA that signed the server certificate. Upon the approval of the EMS certificate, the FortiGate saves the CN field and will trust future certificates that are signed by the same CA and have the same CN field. This allows EMS servers to update their certificates at regular intervals without requiring re-authorization on the FortiGate side, as long as the CN field matches. This prevents interruptions to the EMS Fabric connection when a certificate is updated. Previously, upon the user's approval of the certificate, the certificate fingerprint was saved on the FortiGate, and this required the FortiGate to re-authorize the EMS connection each time the server certificate is updated.

```
config endpoint-control fctems
    edit <id>
        set trust-ca-cn {enable | disable}
    next
end
```

This feature is supported for EMS on-premise and cloud connections, and is the default setting. To authorize based on the certificate fingerprint, disable the `trust-ca-cn` setting. If the setting is changed back to be enabled at a later time, the user will have to re-approve the EMS certificate.

**To configure the EMS Fabric connector to trust EMS server certificate renewals based on the CN field:**

```
config endpoint-control fctems
    edit 1
        set status enable
        set name "ems133"
        set dirty-reason none
        set fortinetone-cloud-authentication disable
        set server "172.18.62.35"
        set https-port 443
        set serial-number "FCTEMS8822000000"
        set tenant-id "00000000000000000000000000000000"
        set source-ip 0.0.0.0
        set pull-sysinfo enable
        set pull-vulnerabilities enable
        set pull-tags enable
        set pull-malware-hash enable
        set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
common-tags-api tenant-id
        set call-timeout 30
        set out-of-sync-threshold 180
        set websocket-override disable
        set interface-select-method auto
        set trust-ca-cn enable
    next
end
```

<!-- page 4889 -->
**To verify the configuration:**

**1.** Download the FortiGate configuration file. **2.** Verify the `ca-cn-info` entry, which lists the trusted CA certificate information. In this example, ems133 connector has `trust-ca-cn` enabled and ems138 connector has `trust-ca-cn` disabled. For ems138, the `ca-cn-info` entry does not appear, and there is a `certificate-fingerprint` field instead:

```
config endpoint-control fctems
    edit 1
        set status enable
        set name "ems133"
        set server "172.18.62.35"
        set serial-number "FCTEMS8822000000"
        set tenant-id "00000000000000000000000000000000"
        set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
common-tags-api tenant-id
        set ca-cn-info "C = CA, ST = BC, L = VANCOUVER, O = FTNT, OU = ReleaseQA, CN =
Release_QA, emailAddress = ********@fortinet.comRelease_QA"
    next
    edit 2
        set status enable
        set name "ems138"
        set server "172.18.62.18"
        set serial-number "FCTEMS8821000000"
        set tenant-id "00000000000000000000000000000000"
        set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
common-tags-api tenant-id
        set certificate-fingerprint
"18:51:76:67:EB:4C:31:A1:51:3F:74:F7:8E:1D:47:5C:18:0F:FE:45:DF:52:91:52:37:0B:27:E7:F1:85:5B:
01:8C:7D:FB:2D:C7:D2:CC:FE:4A:E3:0E:A9:2A:1C:27:4D:D2:A6:C5:87:B8:97:98:57:75:10:15:28:EF:A2:2
3:7C"
        set trust-ca-cn disable
    next
    ...
end
```

**3.** Run diagnostics to view the certificate information:

```
# diagnose test application fcnacd 96
ems_id 1, certificate authority and common name: C = CA, ST = BC, L = VANCOUVER, O = FTNT, OU
= ReleaseQA, CN = Release_QA, emailAddress = ********@fortinet.comRelease_QA
ems_id 1, fingerprint_
sha512:
ems_id 2, certificate authority and common
name:
ems_id 2, fingerprint_sha512:
18:51:76:67:EB:4C:31:A1:51:3F:74:F7:8E:1D:47:5C:18:0F:FE:45:DF:52:91:52:37:0B:27:E7:F1:85:5B:0
1:8C:7D:FB:2D:C7:D2:CC:FE:4A:E3:0E:A9:2A:1C:27:4D:D2:A6:C5:87:B8:97:98:57:75:10:15:28:EF:A2:23
:7C
```

<!-- page 4890 -->
### FortiClient troubleshooting

### Certificate not trusted

When configuring a new connection to an EMS server, the certificate might not be trusted.

When you click *Authorize*, a warning displays: *The server certificate cannot be authenticated with installed CA* *certificates. Please install its CA certificates on this FortiGate*.

In the CLI, an error message displays when you try to verify the certificate:

```
# execute fctems verify Win2K16-EMS
certificate not configured/verified: 2
Could not verify server certificate based on current certificate authorities.
Error 1--92-60-0 in get SN call: EMS Certificate is not signed by a known CA.
```

The default FortiClient EMS certificate that is used for the SDN connection is signed by the CA certificate that is saved on the Windows server when FortiClient EMS is first installed. You can manually export and install it on the FortiGate.

**To manually export and install the certificate on to the FortiGate:**

**1.** Export the EMS certificate on the server that EMS is installed on: **a.** On the Windows server that EMS is installed on, go to *Settings > Manage computer certificates*. **b.** In the certificate management module, go to *Trusted Root Certification Authorities > Certificates*. **c.** Right click on the certificate issued by FortiClient Enterprise Management Server and select *All Tasks >* *Export*. **d.** The *Certificate Export Wizard* opens. Click *Next*. **e.** Select *Base-64 encoded X.509*, then click *Next*.

<!-- page 4891 -->

**f.** Enter a file name for the certificate and click *Browse* to select the folder where it will be located, then click *Next*. **g.** Review the settings, then click *Finish*. The certificate is downloaded to the specified folder. **2.** On the FortiGate, import the certificate: **a.** Go to *System > Certificate*. By default, the *Certificate* option is not visible, see Feature visibility on page 4435 for information. **b.** Click *Import > CA Certificate*. **c.** Set *Type* to *File*, and click *Upload* to import the certificate from the management computer. **d.** Click *OK*. The imported certificate is shown in the *Remote CA Certificate* section of the certificate table. **3.** Try to authorize the certificate on the FortiGate: **a.** Go to *Security Fabric > Fabric Connectors* and edit the FortiClient EMS connector. The connection status should now say that the certificate is not authorized. **b.** Click *Authorize*. The following warning is shown:

The warning can also be seen in the CLI:

```
# execute fctems verify Win2K16-EMS
failure in certificate configuration/verification: -4
Could not verify EMS. Error 1--94-0-401 in get SN call: Authentication denied.
```

**4.** Authorize the FortiGate on EMS: **a.** Log in to the EMS server console and go to *Administration > Fabric Devices*. **b.** Select the serial number of the FortiGate device, then click *Authorize*. **5.** Try to authorize the certificate on the FortiGate again: **a.** On the FortiGate, go to *Security Fabric > Fabric Connectors* and edit the *FortiClient EMS* card. **b.** Click *Refresh*. **c.** When presented with the EMS server certificate, click *Accept* to accept the certificate. Your connection should now be successful and authorized. **d.** Click *OK*.

<!-- page 4892 -->

## Synchronizing FortiClient ZTNA tags

ZTNA tags (formerly FortiClient EMS tags in FortiOS 6.4 and earlier) are tags synchronized from FortiClient EMS as dynamic address objects on the FortiGate. FortiClient EMS uses zero-trust tagging rules to automatically tag managed endpoints based on various attributes detected by the FortiClient. When the FortiGate establishes a connection with the FortiClient EMS server through the EMS Fabric connector, it pulls zero-trust tags containing device IP and MAC addresses and converts them to read-only dynamic address objects. It also establishes a persistent WebSocket connection to monitor for changes in zero-trust tags, which keeps the device information current. These ZTNA tags can then be used in ZTNA rules, firewall rules, and NAC policies to perform security posture checks. ZTNA tags are displayed in the *Device Inventory* widget, *FortiClient* widget, and *Asset Identity* *Center* page.

By enabling ZTNA EMS tag checking in a firewall policy, you can include EMS tag information in the traffic log. When primary and secondary ZTNA EMS tag checking is enabled using address groups, the *Primary* *EMS tag* and *Secondary EMS tag* fields will be included in the GUI traffic logs. Likewise, the `emstag` and `emstag2` fields will be included in the CLI traffic logs.

When using WebSocket, EMS pushes notifications to the corresponding FortiGate when there are updates to tags or other monitored attributes. The FortiGate then fetches the updated information using the REST API over TCP/8013. When WebSocket is not used (due to an override or unsupported EMS version), updates are triggered on demand from the FortiGate side over the REST API.

If the WebSocket capability is detected, the capabilities setting will automatically display the WebSocket option. You can use the `diagnose test application fcnacd 2` command to view the status of the WebSocket connection.

In the following example, the FortiGate connects to and retrieves ZTNA tags from a FortiClient EMS configured with tagging rules. It is assumed that zero-trust tags and rules are already created on the FortiClient EMS. For more information, see the Zero Trust Tags section of the EMS Administration Guide.

**To verify zero-trust tags in FortiClient EMS:**

**1.** Go to *Zero Trust Tags > Zero Trust Tagging Rules* to view the tags.

**2.** Go to *Zero Trust Tags > Zero Trust Tag Monitor* to view the registered users who match the defined tag.

<!-- page 4893 -->

**To configure the EMS Fabric connector to synchronize ZTNA tags in the GUI:**

**1.** Configure the EMS Fabric connector: **a.** On the root FortiGate, go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **b.** Set the *Status* to *Enabled* for one of the EMS servers. **c.** Enable *Synchronize firewall addresses*.

**d.** Configure the other settings as needed and validate the certificate. **e.** Click *OK*. **2.** Enable ZTNA: **a.** Go to *System > Feature Visibility* and enable *Zero Trust Network Access*. **b.** Click *Apply*. **3.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Tags* tab. You will see the ZTNA IP and ZTNA MAC tags synchronized from the FortiClient EMS.

<!-- page 4894 -->

**To configure the EMS Fabric connector to synchronize ZTNA tags in the CLI:**

**1.** Configure the EMS Fabric connector on the root FortiGate:

```
config endpoint-control fctems
    edit 1
        set status enable
        set name "WIN10-EMS"
        set server "192.168.20.10"
        set https-port 443
        set pull-sysinfo enable
        set pull-vulnerabilities enable
        set pull-tags enable
        set pull-malware-hash enable
        set capabilities fabric-auth silent-approval websocket
    next
end
```

**2.** Verify which IPs the dynamic firewall address resolves to:

```
# diagnose firewall dynamic list
List all dynamic addresses:
FCTEMS0000100000_all_registered_clients: ID(51)
        ADDR(172.17.194.209)
        ADDR(10.10.10.20)
…
FCTEMS0000100000_Low: ID(78)
        ADDR(172.17.194.209)
        ADDR(10.10.10.20)
…
FCTEMS0000100000_Malicious-File-Detected: ID(190)
        ADDR(172.17.194.209)
        ADDR(10.10.10.20)
…
```

<!-- page 4895 -->
When running the FortiGate in multi-VDOM mode, by default, EMS is configured in the global VDOM. All ZTNA tags synchronized with the globally configured EMS are shared by all VDOMs. FortiOS 7.4 and later supports configuring EMS on a per-VDOM basis. See Configuring FortiClient EMS and FortiClient EMS Cloud on a per-VDOM basis for more information.

## Configuring LAN edge devices

The *LAN Edge Devices* connector card displays a summary about the FortiGates, FortiAPs, FortiSwitches, and FortiExtenders in the Security Fabric. Information about the device type, number of devices, and number of unregistered and unauthorized devices is displayed. If there are devices that do not have a green checkmark in the *Status* column, hover over the status message to view the tooltip with required action. In this example, there are FortiAPs and FortiSwitches that are not registered. The tooltip includes a link to the *System > Firmware &* *Registration* page to register or authorize the devices. The tooltip for FortiExtenders includes a link to the *Network > FortiExtenders > Managed FortiExtenders* page to register or authorize the devices.

If the default `auto-auth-extension-device` settings on the FortiAP or FortiSwitch have been modified, manual authorization in the Security Fabric may not be required.

For more information about configuring FortiAPs, see Configuring the FortiGate interface to manage FortiAP units and Discovering, authorizing, and deauthorizing FortiAP units.

For more information about configuring FortiSwitches, see Discovering, authorizing, and deauthorizing FortiSwitch units.

For more information about configuring FortiExtenders, see Adding a FortiExtender on page 863 and FortiExtender and FortiGate integration.

The following example shows how to register a FortiSwitch that has been authorized to join the Security Fabric. The procedure is similar for FortiAPs and FortiExtenders. If the device requires authorization, refer to Authorizing devices on page 4239.

<!-- page 4896 -->

**To register a FortiSwitch:**

**1.** Connect the device to the root FortiGate. **2.** On the root FortiGate, go to *System > Firmware & Registration*. (Use the same page for a FortiAP, or *Network > FortiExtenders > Managed FortiExtenders* for a FortiExtender.) **3.** Select the unregistered device and click *Register*.

The *Device Registration* pane opens and the FortiGate verifies the registration information.

**4.** Once the registration process is complete, click *Close*.

<!-- page 4897 -->

## Configuring central management

The *Central Management* Fabric connector card on the root FortiGate is used to configure the FortiManager settings, which includes on-premises FortiManager, FortiGate Cloud, and FortiManager Cloud. After the *Central* *Management* connector is configured, it automatically synchronizes with any connected downstream devices.

This topic covers the following central management aspects:

- Configuring FortiManager

- Configuring FortiManager Cloud

### Configuring FortiManager

Once the *Central Management* Fabric connector is configured, the root FortiGate pushes this configuration to downstream FortiGates. FortiManager provides remote management of FortiGate devices over TCP port 541. The FortiManager must have internet access for it to join the Security Fabric.

Once configured, the FortiGate can receive antivirus and IPS updates, and allows remote management through FortiManager or the FortiGate Cloud service. The FortiGate management option must be enabled so that the FortiGate can accept management updates to its firmware and FortiGuard services.

Adding a FortiManager device to the Security Fabric requires the following steps in FortiOS, which can be completed in the GUI or CLI:

- Specify the FortiManager IP address or domain name.

- Approve the FortiManager serial number returned by the FortiManager server certificate. This ensures that the administrator is connecting the FortiGate to the desired FortiManager.

After completing the steps in FortiOS, go to FortiManager to complete the process by authorizing the FortiGate.

**To enable management of FortiGate VM devices in FortiManager:**

If you are using a FortiGate VM, enable recognition of FortiGate VM serial numbers in FortiManager. For FortiGate hardware models, skip this step. See Enabling management of VM devices in the FortiManager Administration Guide for more information.

In FortiManager, run the following command:

```
config sys global
    set fgfm-allow-vm enable
end
```

**To add a FortiManager to the Security Fabric in the GUI:**

**1.** On the root FortiGate, go to *Security Fabric > Fabric Connectors* and double-click the *Central Management* card. **2.** Set the *Status* to *Enabled*. **3.** Set the *Type* to *On-Premises*.

<!-- page 4898 -->

**4.** If VDOMs are enabled, enable *VDOM* and select the VDOM that has a route to the FortiManager. **5.** Enter the *IP/Domain Name* of the FortiManager. **6.** Click *OK*. The *Verify FortiManager Serial Number* pane appears.

**7.** Review the serial number, and click *Accept*. The *Request Sent & Received* pane appears, indicating the FortiGate must be authorized on FortiManager.

**8.** Go to FortiManager and authorize the FortiGate. See Authorizing the FortiGate in FortiManager on page 4900. **9.** After the FortiGate is registered, log in to FortiGate again as either read-only or read/write. **10.** Go to *Security Fabric > Fabric Connectors* and double-click the *Central Management* card. The *Connection* *Status* is updated to *Connected*.

<!-- page 4899 -->

**To add a FortiManager to the Security Fabric in the CLI:**

**1.** Enter the FortiManager connection information:

```
config system central-management
    set type fortimanager
    set fmg {<IP_address> | <Domain name>}
end
The Serial Number for FortiManager is not entered.
In order to verify identity of FortiManager serial number is needed.
If serial number is not set, connection will be set as unverified.
FortiGate can establish a connection to obtain the serial number now.Do you want to try to
connect now? (y/n)y
Obtained serial number from FortiManager 172.16.200.1 is: FMGVMSTM2300xxxx
Do you confirm that this is the correct serial number? (y/n)y
Successfully registered to FortiManager. This device may need to be authorized on
FortiManager.
Auto firmware upgrade in system.fortiguard has been paused since this FortiGate is now managed
by FortiManager. The upgrade will resume automatically when this FortiGate is released from
FortiManager. The upgrade status may be viewed using the following command diagnose test
application forticldd 13.
Any pending automatic patch-level firmware upgrade has been removed
```

**2.** Go to FortiManager and authorize the FortiGate. See Authorizing the FortiGate in FortiManager on page 4900. **3.** If necessary on FortiGate, use the `diagnose fdsm central-mgmt-status` command to diagnose the connection.

- If the connection is not yet successful because the FortiManager serial number is not verified, the following information is displayed:

```
# diagnose fdsm central-mgmt-status
Connection status: Handshake
Registration status: Unknown
Serial: FMGVMSTM2300xxxx
```

<!-- page 4900 -->
- If the connection is up, but the FortiGate has not been authorized by FortiManager, the following information is displayed:

```
# diagnose fdsm central-mgmt-status
Connection status: Up
Registration status: Unregistered
Serial: FMGVMSTM2300xxxx
```

- If the connection is up, and the FortiGate has been authorized, the following information is displayed:

```
# diagnose fdsm central-mgmt-status
Connection status: Up
Registration status: Registered
Serial: FMGVMSTM2300xxxx
```

### Authorizing the FortiGate in FortiManager

After completing the GUI or CLI steps in FortiOS, go to FortiManager to authorize the FortiGate to complete the process.

**To authorize the FortiGate in FortiManager:**

**1.** On FortiManager, go to *Device Manager* and find the FortiGate in the *Unauthorized Devices* list. The unauthorized device list is located in the root ADOM, regardless of the firmware version of the root ADOM or FortiOS. **2.** Select the FortiGate device or devices, and click *Authorize* in the toolbar. **3.** In the *Authorize Device* pop-up, adjust the device names as needed, select the appropriate ADOM (if applicable), and click *OK*.

For more information about using FortiManager, see the FortiManager Administration Guide.

### Configuring FortiManager Cloud

This cloud-based SaaS management service is available through FortiManager. This service is included in FortiCloud accounts with a FortiManager Cloud account level subscription (ALCI).

### Configuring a per-device license

Once the FortiGate has acquired a contract named *FortiManager Cloud*, FortiCloud creates a cloud-based FortiManager instance under the user account. You can launch the portal for the cloud-based FortiManager from FortiCloud, and its URL starts with the User ID.

You can use a FortiGate with a contract for *FortiManager Cloud* to configure central management by using the FQDN of *fortimanager.forticloud.com*. A FortiGate-FortiManager tunnel is established between FortiGate and the FortiManager instance.

After the tunnel is established, you can execute FortiManager functions from the cloud-based FortiManager portal.

<!-- page 4901 -->

**To configure FortiManager Cloud central management:**

**1.** Enable FortiManager Cloud. **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Central Management* card. **b.** Set the *Status* to *Enabled*. **c.** Set the *Type* to *FortiManager Cloud*.

**d.** Click *OK*.

The *FortiManager Cloud* button can only be selected if you have a FortiManager Cloud product entitlement.

**2.** In the FortiManager Cloud instance, go to *Device Manager* and authorize the FortiGate. See Authorizing devices for more information. When using the FortiGate to enable FortiManager Cloud, the FortiGate appears as an unauthorized device. After authorizing the FortiGate, it becomes a managed device. In FortiOS, the *Security Fabric > Fabric Connectors* page now displays green arrow in the *Central* *Management* card because FortiManager Cloud is registered.

### Configuring auto-registration of FortiGate VMs

FortiGate VMs can automatically register to a FortiManager Cloud instance for licensing and configuration using the CLI or a setting in the cloud-init file.

See also Enabling management of VM devices in the FortiManager Administration Guide.

**To configure auto-registration of FortiGate VMs:**

**1.** On FortiManager Cloud, configure automatic registration of FortiGate VMs. See To configure FortiManager Cloud for auto-registration of FortiGate VMs: on page 4902 for details. **2.** On FortiGate VM, enable automatic registration using the CLI:

```
# execute central-mgmt register-device-by-address <FortiManager Cloud domain> <API_KEY>
```

The FortiManager Cloud domain must end with `fortimanager.forticloud.com`, for example, `240102.ca-west-1.fortimanager.forticloud.com`. Alternatively, you can include this setting in the cloud-init file when deploying new FortiGate VMs:

```
--===============0740947994048919689==
Content-Type: text/plain; charset="us-ascii"
MIME-Version: 1.0
Content-Transfer-Encoding: 7bit
Content-Disposition: attachment; filename="vm.lic"
LICENSE-TOKEN:<API_KEY> SERVER:<FortiManager Cloud domain>
```

<!-- page 4902 -->
**3.** When FortiGate successfully connects to FortiManager Cloud by domain and token <API_KEY>, FortiManager Cloud sends a license file from license pool to FortiGate and creates a model device with the serial number. You can check license usage status in *FortiManager Cloud > License* pool. **4.** When the license is installed on FortiGate, FortiGate reboots. **5.** Following the reboot, FortiGate validates the license with FortiGuard. **6.** Once the license is validated, FortiGate automatically links to the model device in FortiManager Cloud and finishes the connectivity.

**To configure FortiManager Cloud for auto-registration of FortiGate VMs:**

**1.** Log in to FortiManager Cloud. **2.** Open a CLI window and enable `fgfm-allow-vm` and `usg` in global settings: **a.** On the top-right, select your account, and click *Open CLI Console*.

**b.** Enter:

```
config system global
    set fgfm-allow-vm enable
    set usg enable
end
```

**3.** Create a REST API user: **a.** Navigate to *System Settings > Administrators > Create New > REST API Admin*. **b.** Set *Admin Profile* to *Standard User* or *Super User*. **c.** Set *JSON API Access* to *Read-Write* permission. **d.** Enable *Automatic Register*.

<!-- page 4903 -->

**e.** Click *OK*. **f.** On the next screen, copy the *New API Key* that is displayed. Save the API key for later use. The API key can be regenerated later if required. **4.** Enable automatic onboarding: **a.** Go to *Device Manager > Device & Groups*. **b.** Select the dropdown next to *Add Device*, and select *Auto Onboarding*. **c.** Enable *Allow Auto Onboarding*. **d.** Click *OK* to confirm.

**5.** Create a new onboarding rule with the created REST API user: **a.** Go to *Device Manager > Device & Groups*. **b.** Select the dropdown next to *Add Device*, and select *Auto Onboarding*. **c.** Click *Create New* to create a new onboarding rule. **d.** Configure the settings and click *OK*.

**6.** From FortiCare, download unused FortiGate licenses, and import them to *FortiManager Cloud > License* *pool*.

<!-- page 4904 -->

### Diagnostics

**To verify the contract information:**

```
# diagnose test update info contract
...
System contracts:
    ...
Account contracts:
    FMGC,Thu Dec
                  2 16:00:00 2022
...
```

**To verify the FortiManager Cloud instance has launched and the FortiGate is registered:**

```
# diagnose fdsm central-mgmt-status
Connection status: Up
Registration status: Registered
Serial: FMGVMSTM2300xxxx
```

## Configuring sandboxing

The Security Fabric supports the following types of FortiSandbox deployments:

| **Type** | **Description** | **Requirements** | **Next steps** |
|---|---|---|---|
| FortiGate Cloud Sandbox (FortiSandbox SaaS) | Files are sent to Fortinet’s Cloud Sandbox cluster for post-processing. | • The FortiGate must be subscribed to the Advanced Malware Protection (AMP) license, which includes the AV license. | • Activate and configure your FortiGate Cloud Sandbox. • Use post-transfer scan with Antivirus. |
| FortiGuard Inline Malware Prevention System | Files are sent to Fortinet’s Cloud Sandbox cluster for real-time processing. | • The FortiGate must either be subscribed to the Enterprise Protection bundle or have an a la carte Inline Malware Prevention license. | • Verify your license. • Configure your FortiGate. • Use Inline Scan with Antivirus. • Verify Sandbox detection. |
| **Type** | **Description** | **Requirements** | **Next steps** |
| FortiSandbox Cloud (FortiSandbox PaaS) | Files are sent to a dedicated FortiCloud hosted instance of FortiSandbox for processing. | • FortiCloud premium license. • FortiSandbox Cloud entitlement. • The FortiGate and FortiCloud licenses are registered to the same account. | • Provision your dedicated instance. • Configure your FortiGate for post- transfer scan or inline scan. • Verify Sandbox detection. |
| FortiSandbox Appliance | Files are sent to a physical or VM appliance, typically residing on premise, for processing. | • None | • Configure your FortiSandbox. • Configure your FortiGate for post- transfer scan or inline scan. • Verify Sandbox detection. |

<!-- page 4905 -->

To apply sandboxing in a Security Fabric, connect one of the FortiSandbox deployments, then configure an antivirus profile to submit files for dynamic analysis. The submission results supplement the AV signatures on the FortiGate. FortiSandbox inspection can also be used in web filter profiles.

FortiGate support simultaneous use of FortiSandbox Cloud and Appliance (on-premise), enabling antivirus profiles to route files based on policy or auto-selection. This hybrid approach offers flexible sandboxing, data privacy, and compliance. Signature and URL databases are combined. See Simultaneous FortiSandbox Cloud and on-premise integration on page 4914 for information.

In a Security Fabric environment, sandbox settings are configured on the root FortiGate. Once configured, the root FortiGate pushes the settings to other FortiGates in the Security Fabric.

### FortiGate Cloud Sandbox (FortiSandbox SaaS)

FortiGate Cloud Sandbox allows users to take advantage of FortiSandbox features without having to purchase, operate, and maintain a physical appliance. It also allows you to control the region where your traffic is sent to for analysis. This allows you to meet your country's compliance needs regarding data storage locations.

Users are not required to have a FortiCloud account to use FortiGate Sandbox Cloud.

The submission to the cloud with a valid FortiGuard Antivirus (AVDB) license is rate limited per FortiGate model. Refer to the Service Description for details. For those without an AVDB license, the submission is limited to only 100 per day.

To configure FortiGate Cloud Sandbox, you must first activate the connection. Note that FortiGate Cloud Sandbox is decoupled from FortiGate Cloud logging, so you do not need to have a FortiCloud account or have cloud logging enabled.

<!-- page 4906 -->

To ensure proper connectivity to FortiGate Cloud Sandbox, on the FortiGate in *Security Profiles >* *AntiVirus*, create a profile with *Send files to FortiSandbox for inspection* configured, and create a firewall policy with logging enabled that uses the Sandbox-enabled AV profile.

**To enable FortiGate Cloud Sandbox in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Sandbox* card. **2.** Set *Device Type* to *FortiGate Cloud*.

If the *FortiGate Cloud* option is not available, enter the following in the CLI:

```
config system global
    set gui-fortigate-cloud-sandbox enable
end
```

**3.** Set the *Status* to *Enabled*. **4.** Select a *Region* from the dropdown.

**5.** Click *OK*.

**To activate the FortiGate Cloud Sandbox connection:**

```
# execute forticloud-sandbox region
0
   Europe
1
   Global
2
   Japan
3
   US
Please select cloud sandbox region[0-3]:3
```

After a region is selected, the following configuration is added:

```
config system fortiguard
    set sandbox-region <region>
end
```

Alternatively, using the `execute forticloud-sandbox update` command also works.

<!-- page 4907 -->

**To obtain or renew a FortiGuard antivirus license:**

**1.** See the How to Purchase or Renew FortiGuard Services video for FortiGuard antivirus license purchase instructions. **2.** Once a FortiGuard license is purchased and activated, users are provided with a paid FortiSandbox Cloud license. **a.** Go to *Dashboard > Status* to view the FortiSandbox Cloud license indicator.

**b.** Alternatively, go to *System > FortiGuard* to view the FortiSandbox Cloud license indicator.

### FortiSandbox Cloud (FortiSandbox PaaS)

FortiSandbox Cloud offers more features and better detection capability. Connecting to FortiSandbox Cloud will automatically use the cloud user ID of the FortiGate to connect to the dedicated FortiSandbox Cloud instance. The FortiGate automatically detects if there is a valid entitlement.

The following items are required to initialize FortiSandbox Cloud:

- A FortiCloud premium account.

- A valid FortiSandbox Cloud contract on the FortiGate. To view contract information in the CLI, enter `diagnose test update info`. The `User ID` at the end of the output shows FortiCloud which FortiSandbox Cloud account the FortiGate is connected to.

- A provisioned FortiSandbox Cloud. See Deploying FortiSandbox Cloud for information.

**To configure FortiSandbox Cloud in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Sandbox* card. **2.** Set *Device Type* to *FortiSandbox*. **3.** Under *FortiSandbox Cloud*, set the *Status* to *Enabled*. **4.** Optionally, if *FortiSandbox* is also enabled, configure the *Preferred FortiSandbox device*. **5.** Click *OK*.

**To configure FortiSandbox Cloud in the CLI:**

```
  config system fortisandbox
     edit sandbox-cloud
         set status enable
         set default enable
         set server fortisandboxcloud.com
    next
end
```

<!-- page 4908 -->
If the FortiGate does not detect the proper entitlement, a warning is displayed and the CLI configuration will not save.

If the FortiSandbox Cloud is running version 4.0.0 and later, the FortiGate will automatically connect to fortisandboxcloud.com, and then discover the specific region and server to connect to based on which region the customer selected to deploy their FortiSandbox Cloud instance. The FortiGate must have a FortiCloud premium account license and a FortiSandbox Cloud VM license for this functionality.

### FortiSandbox appliance

FortiSandbox appliance is the on-premise option for a full featured FortiSandbox.

FortiOS can authenticate FortiSandbox using Fortinet CA certificates. Third-party certificates are not supported.

By default, FortiOS uses an automatic certificate verification process to authenticate FortiSandbox. In the fabric connector, enable FortiSandbox and enter its IP address. FortiOS connects to FortiSandbox to retrieve and display its serial number for verification. Once verified, FortiOS adds the serial number to the `cn` (Common Name) field.

You can also disable automatic certificate verification, and use the CLI to manually configure CA (Certificate Authority) and CN fields for FortiSandbox.

FortiOS uses the following methods with FortiSandbox: post transfer and inline. Certificate checks and verification have only been implemented for the post-transfer method.

**To enable FortiSandbox appliance in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Sandbox* card. **2.** Set *Device Type* to *FortiSandbox*. **3.** Under *FortiSandbox*, set the *Status* to *Enabled*. **4.** Optionally, if *FortiSandbox Cloud* is also enabled, configure the *Preferred FortiSandbox device*. **5.** In the *Server* field, enter the FortiSandbox device's IP address.

<!-- page 4909 -->

**6.** Optionally, enter a *Notifier email*. **7.** Click *OK*. A verification message is displayed.

**8.** Click *Accept* to verify the correct serial number. The serial number is displayed beside *Verify FortiSandbox certificate*, and the *Connection status* is *Connected*.

<!-- page 4910 -->

**To enable FortiSandbox appliance in the CLI:**

**1.** Enable FortiSandbox and configure its IP address:

```
config system fortisandbox
    edit sandbox
        set status enable
        set default enable
        set server "10.100.88.13"
    next
end
```

**2.** After the message is displayed, type `y` to establish a connection and retrieve the FortiSandbox serial number:

```
In order to verify identity of FortiSandbox serial number is needed.
FortiGate can establish a connection to obtain the serial number now.
Do you want to try to connect now? (y/n)y
```

**3.** After FortiOS obtains the FortiSandbox serial number, type `y` to verify it:

```
Obtained serial number from X509 certificate of FortiSandbox is: FSAVM0**********
Serial number from certificate MUST be the same as serial number observed in FortiSandbox.
If these two serial numbers don't match, connection will be dropped.
Please make sure the serial numbers are matching.
Do you confirm that this is the correct serial number? (y/n)y
```

FortiOS adds the serial number to the `cn` field. **4.** Show the FortiSandbox settings to verify the CN field:

```
show system
fortisandbox
config system fortisandbox
    edit "sandbox"
        set status enable
        set default enable
        set server "10.100.88.13"
        set email "techdoc@fortinet.com"
        set certificate-verification enable
        set cn-list "FSAVM0**********"
    next
end
```

<!-- page 4911 -->
**5.** Check the FortiSandbox connection status:

```
# execute system fortisandbox test-connectivity sandbox
Reachable.
```

**To configure CN and CA fields in the CLI:**

**1.** Configure the fabric connector with CN and CA fields:

```
config system fortisandbox
    edit "sandbox"
        set status enable
        set default enable
        set server "172.18.70.76"
        set ca "Fortinet_CA_Backup"
        set cn "FSA3KET321000049"
        set certificate-verification disable
    next
end
```

**2.** Check the connection status:

```
# execute system fortisandbox test-connectivity sandbox
Reachable
```

### Authorizing the FortiGate from FortiSandbox Cloud and a FortiSandbox appliance

Once the FortiGate makes a connection to the FortiSandbox Cloud or appliance, the FortiGate must be authorized. See FortiGate devices in the FortiSandbox Administration guide for information.

### Antivirus profiles

An antivirus profile must be configured to send files to the sandbox. Once submitted, sandbox inspection is performed on the file to detect malicious activities. The FortiGate can use the dynamic malware detection database from the sandbox to supplement the AV signature database. See Using FortiSandbox post-transfer scanning with antivirus on page 2564 for more information.

FortiSandbox inline scanning is supported on FortiSandbox appliances in proxy and flow mode. When inline scanning is enabled, the client's file is held while it is sent to FortiSandbox for inspection. Once a verdict is returned, the appropriate action is performed on the held file. If there is an error or timeout on the FortiSandbox,

<!-- page 4912 -->

the FortiGate's configuration determines what to do with the held file. See Using FortiSandbox inline scanning with antivirus on page 2566 for more information.

Inline scanning requires FortiSandbox version 4.2 or later.

### Web filter profiles

Sandbox inspection can be used in web filter profiles. The FortiGate uses URL threat detection database from the sandbox to block malicious URLs. See Block malicious URLs discovered by FortiSandbox on page 2636 for more information.

### FortiSandbox Files FortiView monitor

In the *FortiSandbox Files* FortiView monitor, users can select a submitted file and drill down to view its static and dynamic file analysis. The full FortiSandbox report can be downloaded in PDF format. This feature works with FortiGate Cloud Sandbox, FortiSandbox Cloud, and FortiSandbox appliance. FortiSandbox must be running version 3.2.1 and later.

PDF reports are downloaded on-demand. By default, only 10 are kept in memory. PDFs are deleted from memory after 24 hours.

**Prerequisites:**

**1.** Add FortiSandbox to the Security Fabric. **2.** Configure an AV profile with *Send files to FortiSandbox for inspection* enabled (see Using FortiSandbox post-transfer scanning with antivirus on page 2564). **3.** Configure a firewall policy with the AV profile that allows traffic to the internet. **4.** Add the *FortiSandbox Files* FortiView monitor (see Adding dashboards of widgets and monitors on page 206). **5.** On a client PC, attempt to download a suspicious file.

**To view the FortiSandbox analysis and download the PDF:**

**1.** Go to *Dashboard > FortiSandbox Files*. The entry appears in the table, but the analysis is not available yet because the *Status* is *Pending*. The default view is *Files*.

<!-- page 4913 -->

**2.** After about five to ten minutes, refresh the table. The analysis is now available. **3.** Select the entry, then right-click and select *Drill Down to Details*.

The *Sandbox File Analysis Drill Down* pane opens.

<!-- page 4914 -->

**4.** Click *Download full report* to download the detailed PDF report. **5.** Change the view to *Reports* to verify that the file was downloaded successfully. The reports contains FortiSandbox job information and detailed file information.

When the file type is not supported, a warning message appears that the file was not scanned when the *Sandbox File Analysis Drill Down* pane opens.

**To change the maximum number of PDFs kept in memory:**

```
# diagnose test analytics-pdf-report max <integer>
```

The range is 1 - 10, and the default is 10. After the FortiGate is restarted, this value will revert to the default.

### Simultaneous FortiSandbox Cloud and on-premise integration

FortiGate now support simultaneous use of FortiSandbox Cloud and on-premise, enabling antivirus profiles to route files based on policy or auto-selection. This hybrid approach offers flexible sandboxing, data privacy, and compliance. Signature and URL databases are combined.

<!-- page 4915 -->

**To enable FortiSandbox Cloud and on-premise integration in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Sandbox* card. **2.** In the *FortiSandbox* section, set *Status* to *Enable* and configure the settings as required. See FortiSandbox appliance. **3.** In the *FortiSandbox Cloud* section, set*Status* to *Enable* and configure the settings as required. See FortiSandbox Cloud (FortiSandbox PaaS). **4.** Set *Preferred FortiSandbox device* to *FortiSandbox* or *FortiSandbox Cloud*. **5.** Click *OK*.

**To enable FortiSandbox Cloud and on-premise integration in the CLI:**

Only one can be set as the default.

```
config system fortisandbox
    edit "sandbox"
        set status enable
        set default enable
    next
    edit "sandbox-cloud"
        set status enable
        set default enable
    next
end
```

**To configure an antivirus profile:**

**1.** Go to *Security Profiles > AntiVirus* and click *Create New*. **2.** Set *Feature set* to *Flow-based* or *Proxy-based*. **3.** Enable the protocols to inspect. **4.** Enable *Send files to FortiSandbox for inspection*. **5.** Set *FortiSandbox destination* to *Auto*, *FortiSandbox*, or *FortiSandbox Cloud*. **6.** Configure the remaining settings as required, then click *OK*. See Antivirus for more information.

**To add the antivirus profile to a policy:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New* or edit an existing policy. **2.** Set *Inspection mode* to *Flow-based* or *Proxy-based*. **3.** In the *Security Profiles* section, enable *AntiVirus* and select the antivirus profile from the drop-down list. **4.** Configure the remaining settings as needed, then click *OK*.

### Use cases

- Use case 1: Default on-premise, post transfer, proxy mode on page 4916

- Use case 2: Default cloud, post transfer, flow mode on page 4917

- Use case 3: On-premise override, inline scan on page 4919

- Use case 4: Cloud override, inline scan on page 4921

<!-- page 4916 -->

- Use case 5: Split by policy, post transfer on page 4922

- Use case 6: Split by policy, inline scan on page 4925

- Use case 7: Combined analytics, broader coverage on page 4928

**Use case 1: Default on-premise, post transfer, proxy mode**

In this use case, the system is set to default to an on-premise FortiSandbox appliance. All file submissions are routed to the on-premise FortiSandbox for post transfer analysis.

Configure the following:

| **Option** | **Settings** |
|---|---|
| Sandbox Settings |  |

| FortiSandbox | • Inline scan: enabled |
|---|---|
| FortiSandbox Cloud | • Inline scan: enabled |
| Default FortiSandbox Device | • Preferred FortiSandbox device: FortiSandbox |

| Antivirus profile: fsa_dual_auto_post_transfer_ proxy | • Feature set: Proxy-based • Scan strategy: Post Transfer • FortiSandbox destination: Auto |
|---|---|
| Policy | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_auto_post_transfer_proxy |

Download a file from https://www.fortiguard.com/sample-files and check the logs on FortiGate to see the analytics submission log showing that the antivirus profile was applied, and the verdict returned from the FortiSandbox showing that the detection type was FortiSandbox.

<!-- page 4917 -->

**Use case 2: Default cloud, post transfer, flow mode**

In this use case, the system is set to default to FortiSandbox Cloud. All file submissions are routed to FortiSandbox Cloud for post transfer analysis.

Configure the following:

| **Option** | **Settings** |
|---|---|
| Sandbox Settings |  |
| **Option** | **Settings** |

| FortiSandbox | • Inline scan: enabled |
|---|---|
| FortiSandbox Cloud | • Inline scan: enabled |
| Default FortiSandbox Device | • Preferred FortiSandbox device: FortiSandbox Cloud |

| Antivirus profile: fsa_dual_auto_post_transfer_ flow | • Feature set: Flow-based • Scan strategy: Post Transfer • FortiSandbox destination: Auto |
|---|---|
| Policy | • Inspection mode: Flow-based • Security Profiles: fsa_dual_auto_post_transfer_flow |

<!-- page 4918 -->

Download a file from https://www.fortiguard.com/sample-files and check the logs on FortiGate to see the analytics submission log showing that the antivirus profile was applied, and the verdict returned from FortiSandbox Cloud showing that the detection type was FortiSandbox.

<!-- page 4919 -->

**Use case 3: On-premise override, inline scan**

In this use case, FortiSandbox cloud is set as the default, but the user explicitly assigns an antivirus profile that forces traffic to the on-premise FortiSandbox. All file submissions are routed to the on-premise FortiSandbox for real-time analysis.

Configure the following:

| **Option** | **Settings** |
|---|---|
| Sandbox Settings |  |

| FortiSandbox | • Inline scan: enabled |
|---|---|
| FortiSandbox Cloud | • Inline scan: enabled |
| Default FortiSandbox Device | • Preferred FortiSandbox device: FortiSandbox Cloud |

| Antivirus profile: fsa_dual_inline_override_ fortisandbox | • Feature set: Proxy-based • Scan strategy: Inline • FortiSandbox destination: FortiSandbox |
|---|---|
| Policy | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_inline_override_fortisandbox |

Attempt to download a file from https://www.fortiguard.com/sample-files. The file should be blocked.

<!-- page 4920 -->

Check the log on the FortiGate to see that the file was blocked.

Check the on-premise FortiSandbox to confirm the override selection.

<!-- page 4921 -->

**Use case 4: Cloud override, inline scan**

In this use case, on-premise FortiSandbox is set as the default, but the user explicitly assigns an antivirus profile that forces traffic to the FortiSandbox cloud. All file submissions are routed to FortiSandbox Cloud for real-time analysis.

Configure the following:

| **Option** | **Settings** |
|---|---|
| Sandbox Settings |  |

| FortiSandbox | • Inline scan: enabled |
|---|---|
| FortiSandbox Cloud | • Inline scan: enabled |
| Default FortiSandbox Device | • Preferred FortiSandbox device: FortiSandbox |

| Antivirus profile: fsa_dual_inline_override_ fortisandboxcloud | • Feature set: Proxy-based • Scan strategy: Inline • FortiSandbox destination: FortiSandbox Cloud |
|---|---|
| Policy | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_inline_override_fortisandboxcloud |

Download a file from https://www.fortiguard.com/sample-files and check the logs on FortiGate to see that the file was detected.

<!-- page 4922 -->

Check the FortiSandbox Cloud *Job Events* to confirm.

**Use case 5: Split by policy, post transfer**

In this use case, the system is set to default to an on-premise FortiSandbox appliance. Two firewall policies are configured with different antivirus profiles, one targeting the on-premise FortiSandbox (proxy-based) and the other targeting the FortiSandbox cloud (flow-based).

Routine traffic is routed to FortiSandbox Cloud and sensitive traffic is directed to the on-premise FortiSandbox for post transfer analysis.

Configure the following:

| **Option** | **Settings** |
|---|---|
| Sandbox Settings |  |

| FortiSandbox | • Inline scan: disabled |
|---|---|

<!-- page 4923 -->

| **Option** | **Settings** |
|---|---|

| FortiSandbox Cloud | • Inline scan: disabled |
|---|---|
| Default FortiSandbox Device | • Preferred FortiSandbox device: FortiSandbox |

| Antivirus profile 1: fsa_dual_post_override_ fortisandbox | • Feature set: Proxy-based • Scan strategy: Post Transfer • FortiSandbox destination: FortiSandbox |
|---|---|
| Antivirus profile 2: fsa_dual_post_override_ fortisandboxcloud | • Feature set: Flow-based • Scan strategy: Post Transfer • FortiSandbox destination: FortiSandbox Cloud |
| Policy 1 | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_post_override_fortisandbox |
| Policy 1 | • Inspection mode: Flow-based • Security Profiles: fsa_dual_post_override_fortisandboxcloud |

Download a file from a client that is routed to the non-sensitive policy and check the logs on FortiGate.

Download a file from a client that is routed to the sensitive policy and check the logs on FortiGate.

<!-- page 4924 -->

Add the *FortiSandbox Files* widget to a dashboard and then expand it to see that both submissions have verdicts returned from separate FortiSandboxes.

Check the FortiSandbox Cloud *Job Events* for the non-sensitive file log.

<!-- page 4925 -->

Check the on-premise FortiSandbox for the sensitive file log.

**Use case 6: Split by policy, inline scan**

In this use case, the system is set to default to an on-premise FortiSandbox appliance. Two firewall policies are configured with different antivirus profiles, one using the on-premise FortiSandbox and the other using FortiSandbox cloud.

File submissions are inspected in real-time based on the antivirus profile assigned to each policy, allowing simultaneous inline use of both the on-premise FortiSandbox and FortiSandbox Cloud.

Configure the following:

| **Option** | **Settings** |
|---|---|
| Sandbox Settings |  |

| FortiSandbox | • Inline scan: enabled |
|---|---|
| FortiSandbox Cloud | • Inline scan: enabled |
| Default FortiSandbox Device | • Preferred FortiSandbox device: FortiSandbox |

| Antivirus profile 1: fsa_dual_inline_auto_selection | • Feature set: Proxy-based • Scan strategy: Inline • FortiSandbox destination: Auto |
|---|---|
| Antivirus profile 2: fsa_dual_inline_override_ fortisandboxcloud | • Feature set: Proxy-based • Scan strategy: Inline • FortiSandbox destination: FortiSandbox Cloud |
| **Option** | **Settings** |
| Policy 1 | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_inline_auto_selection |
| Policy 2 | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_inline_override_fortisandboxcloud |

<!-- page 4926 -->

Attempt to download a file from a client that is routed to the non-sensitive policy and submits files to FortiSandbox Cloud. The file should be blocked.

Check the log on the FortiGate to see that the file was blocked.

Attempt to download a file from a client that is routed to the sensitive policy and submits files to the on-premise FortiSandbox. The file should be blocked.

Check the log on the FortiGate to see that the file was blocked.

<!-- page 4927 -->

Check the FortiSandbox Cloud *Job Events* for the non-sensitive file log.

Check the on-premise FortiSandbox for the sensitive file log.

<!-- page 4928 -->

**Use case 7: Combined analytics, broader coverage**

In this use case, dual FortiSandbox appliances provides access to merged signature and URL databases across both the on-premise FortiSandbox and FortiSandbox Cloud. Any antivirus profile applied to a firewall policy utilizes data from both sources, resulting in broader detection coverage.

Configure the following:

| **Option** | **Settings** |
|---|---|
| Sandbox Settings |  |

| FortiSandbox | • Inline scan: enabled |
|---|---|
| FortiSandbox Cloud | • Inline scan: enabled |
| Default FortiSandbox Device | • Preferred FortiSandbox device: FortiSandbox |

| Antivirus profile 1: fsa_dual_post_db_on_fsa_cld | • Feature set: Proxy-based • Scan strategy: Post Transfer • FortiSandbox destination: FortiSandbox Cloud |
|---|---|
| Antivirus profile 2: fsa_dual_post_db_on_auto | • Feature set: Proxy-based • Scan strategy: Post Transfer • FortiSandbox destination: Auto |
| Policy 1 | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_post_db_on_fsa_cld |
| Policy 2 | • Inspection mode: Proxy-based • Security Profiles: fsa_dual_post_db_on_auto |

<!-- page 4929 -->

Download a file from https://www.fortiguard.com/sample-files and check the logs on FortiGate to see the analytics submission and verdict logs.

Download the same file again using the same client. The file should be blocked. Check the log on the FortiGate to see that the file was blocked.

<!-- page 4930 -->

Download the same file again using the other policy that is pointing to the other FortiSandbox. The file should be blocked. Check the log on the FortiGate to see that the file was blocked.

## Connecting to FortiTelemetry agents

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 143. See also *FortiTelemetry Administration Guide*.

<!-- page 4931 -->

The FortiTelemetry Controller connects to FortiTelemetry agents through the *Telemetry* connector. The following agent connection methods are supported:

- FortiTelemetry Controller automatically discovers telemetry agents and displays them in the *Telemetry* connector for manual authorization. You must authorize each agent before the controller can use it.

- You can configure pre-authorized telemetry connectors, and FortiTelemetry Controller uses the connectors to automatically authorize discovered telemetry agents for use.

FortiTelemetry agents are either hardware-based or software-based. Deployed agents must be in the same subnet as the internal interface of the FortiTelemetry Controller.

After FortiTelemetry agents are authorized, a telemetry address with the agent's name and *Telemetry* sub-type is automatically created.

### Viewing the Telemetry connector and agents

The *Telemetry* connector displays the number of FortiTelemetry agents. Edit the *Telemetry* card to display the list of agents, and edit each agent to display and edit its details.

**To view the Telemetry connector and FortiTelemetry agents:**

**1.** Go to *Security Fabric > Fabric Connectors*. The *Telemetry* connector is displayed.

| **Status** | Status of FortiTelemetry: *Enabled* or *Disabled*. |
|---|---|
| **Agents** | The number of online, authorized FortiTelemetry agents discovered by the FortiTelemetry Controller. |
| **Monitored Tasks** | Number of tasks being monitored by the FortiTelemetry agents based on the configured telemetry profile(s) selected in the firewall policy used by the FortiTelemetry Controller. |

**2.** Click the *Telemetry* connector, and click *Edit*. The *FortiTelemetry Settings* pane opens. FortiTelemetry agents are grouped by interface.

<!-- page 4932 -->

| **Create new** | Click to create pre-authorized Telemetry connectors to automatically authorize FortiTelemetry agents. See Configuring pre-authorized telemetry connectors on page 4934. |
|---|---|
| **Name** | Name of the FortiTelemetry agent. |
| **Status** | Status of the FortiTelemetry agent. Change the status by hovering over the status to display the *Edit* icon. Click *Edit* to choose *Authorize*, *Unauthorize*, or *Reject* and click *Apply*. |
| **Agent Profile** | Profile assigned to the agent when FortiTelemetry Controller discovers the agent. FortiTelemetry Controller automatically creates and assigns the following profiles when no pre-configured profiles exist: • The *Auto-WINDOWS* agent profile is assigned to software agents. • The *Auto-FTL100G* agent profile is assigned to hardware agents. • The *Auto-MACOS* agent profile is assigned to software agents. Agent profile details can be viewed in the CLI using the `config` `telemetry-controller agent-profile` command. |
| **Agent Model** | Model of the agent: Windows for software agents and FTL100G for hardware agents. |
| **Agent Version** | Agent version. |
| **IP** | IP address of the FortiTelemetry agent. |

**3.** Select an agent to access additional buttons, such as *Edit*, *Delete*, and *More*.

**4.** Select an agent and click *Edit*. The *Telemetry Agent* pane opens.

<!-- page 4933 -->

**5.** Click *OK* to close the *Telemetry Agent* pane. **6.** Click *Cancel* to close the *FortiTelemetry Settings* pane.

### Authorizing discovered FortiTelemetry agents

The FortiTelemetry Controller automatically discovers FortiTelemetry agents, displays them in the *Telemetry* connector, and assigns to each agent a profile.

You must manually authorize each discovered FortiTelemetry agent before the FortiTelemetry Controller can use it.

Some settings can be edited in the GUI or CLI, such as adding an alias or comment or changing the authorization status.

**To authorize FortiTelemetry agents in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors*. **2.** Click the *Telemetry* connector, and click *Edit*. The *FortiTelemetry Settings* pane opens. **3.** Select an agent, and click *More > Set Status > Authorize*.

**To authorize FortiTelemetry agents in the CLI:**

**1.** By default, automatically discovered telemetry agents are unauthorized, but you can authorize each agent after it connects to FortiGate.

```
config telemetry-controller agent
  edit "FT100GTK24000002"
    set authz authorize
  next
end
```

**To edit FortiTelemetry agent settings in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors*. **2.** Click the *Telemetry* connector, and click *Edit*. The *FortiTelemetry Settings* pane opens. **3.** Select an agent, and click *Edit* to view or edit the following options on the *Telemetry Agent* pane:

| **Name** | Displays the name of the FortiTelemetry agent. You cannot change the name. |
|---|---|
| **Alias** | Enter an alias for the FortiTelemetry agent. |
| **Authorization** | Change the authorization status to *Authorize*, *Unauthorize*, or *Reject*. |
| **Agent Profile** | Displays the assigned agent profile. You cannot change the profile. |
| **Comments** | Enter optional comments to help identify the agent. |

**4.** Click *OK* to save changes.

<!-- page 4934 -->

### Configuring pre-authorized telemetry connectors

You can configure telemetry connectors to automatically authorize agents after they connect to the FortiTelemetry Controller. You must know the agent name to configure pre-authorized telemetry connectors. The agent name is used to match the discovered agent to the corresponding telemetry connector.

You can create and use a custom agent profile, or you can use a default agent profile (Auto-WINDOWS and Auto-MACOS for software agents, and Auto-FTL100G for hardware agents) if the FortiTelemetry Controller has created a default agent profile.

If you create an agent profile, ensure that the model in the agent profile matches the type of agent used.

**To create agent profiles in the CLI:**

**1.** Create an agent profile for the type of agent you are using. A profile for hardware agents should use the ftl-100g model, and a profile for software agents should use the windows or macos model.

```
config telemetry-controller agent-profile
    edit "WINDOWS-pre-auth"
        set comment dev win devices
        set model windows
    next
    edit "FTL100G-pre-auth"
        set comment hardware
        set model ftl-100g
    next
    edit "MACOS-pre-auth"
        set comment dev macos devices
        set model macos
    next
end
```

**To create pre-authorized telemetry connectors in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors*. **2.** Click the *Telemetry* connector, and click *Edit*. The *FortiTelemetry Settings* pane opens. **3.** Click *Create New*, and set the following options on the *Telemetry Agent* pane:

| **Name** | Enter the agent name. The name starts with `FTLWIN` for Windows agents, `FTLMAC` for macOS agents and `FT100G` for hardware agents. |
|---|---|
| **Alias** | (Optional) Enter an alias for the FortiTelemetry agent. |
| **Authorization** | Select *Authorize*. |
| **Agent Profile** | Select an agent profile. Ensure the model configured in the profile matches the type of agent. |
| **Comments** | (Optional) Enter optional comments to help identify the agent. |

<!-- page 4935 -->

**4.** Click *OK*. The telemetry connector is displayed in the uncategorized list until the FortiTelemetry Controller discovers the corresponding telemetry agent and uses the connector to automatically authorize the agent and assign a status of *Online*.

**To create pre-authorized telemetry connectors in the CLI:**

**1.** Create a pre-authorized telemetry connector for each agent to specify the agent name, authorization, and agent profile. The name starts with `FTLWIN` for Windows agents, `FTLMAC` for macOS agents and `FT100G` for hardware agents.

```
config telemetry-controller agent
    edit "FT100GTK24000007"
        set alias "FTL100G"
        set authz authorized
        set agent-profile "FTL100G-pre-auth"
    next
    edit "FTLWIN8662451639"
        set alias "WINDOWS-108"
        set authz authorized
        set agent-profile "WINDOWS-pre-auth"
    next
    edit "FTLMAC0123456789"
        set alias "macOS"
        set authz authorized
        set agent-profile "MACOS-pre-auth "
    next
end
```

### Centralized FortiTelemetry agent upgrade control

FortiGate supports centralized upgrade of FortiTelemetry agents, enabling administrators to deploy upgrades for FortiTelemetry-100G, FortiTelemetry Windows, and FortiTelemetry macOS Agents directly from the FortiGate, starting with the following versions:

- FortiTelemetry-100G Agent 7.6.7 and later

- FortiTelemetry Windows Agent 7.6.5 and later

- FortiTelemetry macOS Agent 7.6.5 and later

The upgrade process checks FortiGuard for the latest compatible agent version for the current version of the FortiGate acting as FortiTelemetry Controller, downloads the image from FortiGuard, and installs it to the agent. The agent might reboot as part of the upgrade process.

The `diagnose` command includes new options:

```
# diagnose fdsm fortitlm-latest-ver <model>
```

Where <model> is `FTLWIN`, `FTLMAC`, `FT100G`, or `""` for all models.

```
# diagnose fdsm fortitlm-download <id>
```

Where <id> is the image ID to download from FortiGuard.

<!-- page 4936 -->

The `execute` command includes a new option:

```
# execute device-upgrade immediate fortitelemetry <serial> <major> <minor> <patch>
```

Where:

- <serial> is the serial number of the FortiTelemetry agent.

- <major> <minor> <patch> is the version of the FortiGate acting as FortiTelemetry Controller. The upgrade process checks FortiGuard for the latest compatible agent version for the current version of the FortiTelemetry Controller.

### Example

This example demonstrates how to use a FortiGate acting as FortiTelemetry Controller to upgrade the firmware image on a FortiTelemetry-100G Agent using the GUI and CLI.

**To upgrade FortiTelemetry-100G Agent using the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* page. **2.** Double-click the *Telemetry* card to open it for editing. **3.** On *Telemetry Agents* tab, select FT100G agent FT100GTK24000007. The *Agent Version* column shows the agent is running 7.6.7 build 0071.

**4.** Click *Upgrade Firmware* to open the *Upgrade FortiTelemetry Agent* wizard. On the *Select Firmware* step, the *Recommended Firmware* column displays 7.6.7 build 0072 as the recommended firmware for the agent.

<!-- page 4937 -->

**5.** Click *Next* to proceed to the *Choose Schedule* step. The *Upgrade schedule* is to *Immediate*, which is the default.

**6.** Click *Next* to proceed to the *Review* step.

<!-- page 4938 -->

**7.** Click *Upgrade*. A window at the bottom-right communicates the different phases: *Downloading*, *Staging*, *Upgrading*, *Rebooting*, and *Done*.

**8.** After the upgrade completes and its status is *Done*, click *Refresh*. The agent version has changed to 7.6.7 build 0072.

**To upgrade FortiTelemetry-100G Agent using the CLI:**

**1.** View the latest FortiTelemetry agent builds on FortiGuard: For the FortiTelemetry-100G (FT100G), build 72 is available.

```
  # diagnose fdsm fortitlm-latest-ver ""
  FTLWIN - 7.6.5
                 b51
                       07000000FIMG1700201003
FTLMAC - 7.6.5
                b1
                      07000000FIMG1700301001
FT100G - 7.6.7
                b72
                      07000000FIMG1700101001
```

<!-- page 4939 -->
**2.** Check the firmware version running on FortiTelemetry-100G (FT100GTK24000007). The build is 0071.

```
get telemetry-controller agent-status FT100GTK24000007
FT100GTK24000007:
    alias
 :
    model
                     : FTL100G
    software version : FT100G-7.6.7.0071-Interim-260617
    vdom
                     : root
    capwap state
                     : run
    join time
                     : Fri Jul 10 14:40:49 PDT 2026
    session id
                     : 0x254602384b2e682eb45b6301ce073c74
    interface
                     : port3
    ipv4 addr
                     : 192.168.14.8
    port
                     : 51491
    local ipv4 addr
                     : 192.168.14.2
```

**3.** Upgrade FortiTelemetry-100G (FT100GTK24000007) to the latest build:

```
# execute device-upgrade immediate fortitelemetry FT100GTK24000007 8 0 1
Upgrading FortiTelemetry FT100GTK24000007 to latest compatible image for FortiOS 3000_Security
Fabric\Fabric connectors\Telemetry.
Do you want to continue? (y/n)y
```

**4.** Check the firmware version the FortiTelemetry-100G (FT100GTK24000007). The build upgraded to 0072.

```
# get telemetry-controller agent-status FT100GTK24000007
FT100GTK24000007:
    alias
 :
    model
                     : FTL100G
    software version : FT100G-7.6.7.0072-Interim-260629
    vdom
                     : root
    capwap state
                     : run
    join time
                     : Fri Jul 10 16:03:51 PDT 2026
    session id
                     : 0xe17b4e31b8dde66625d0d12623deed57
    interface
                     : port3
    ipv4 addr
                     : 192.168.14.8
    port
                     : 42529
    local ipv4 addr
                     : 192.168.14.2
```

## Connecting to FortiData

FortiData is a data security product for discovering, classifying, and labeling files with sensitive data within your file storage system. Integration of FortiData with FortiGate lets you configure FortiGate to pass the fingerprint of

<!-- page 4940 -->

transferred files to FortiData to check the label of the file. The labeling result is then returned and used for DLP processing in FortiGate policies

Integration requires FortiData 7.6.1 or later and FortiOS 7.6.4 or later. See the *FortiData Administration Guide* for more information about FortiData.

Fabric connectors are used to integrate FortiData with FortiGate. You must configure both FortiData and FortiGate to establish the connection between them. Configure the products in the following order:

**1.** On FortiData, configure a fabric connector to FortiGate, and add FortiGate as an allowed device. See Connecting FortiData to FortiGate on page 4940. **2.** On FortiGate, enable FortiData and establish a connection with FortiData. See Enabling FortiData on page 4942. **3.** On FortiGate, authorize FortiData. See Authorizing FortiData on page 4943. **4.** On FortiData, discover, classify, and label files with sensitive data in a file storage system. See the *FortiData* *Administration Guide* for information. **5.** Configure FortiGate to use the FortiData labels. See FortiData labels on page 3031.

Information about Diagnostics on page 4945 is also included.

### Connecting FortiData to FortiGate

On FortiData 7.6.1 or later, configure a fabric connector for FortiGate, identify a TLS certificate, and configure the HTTP2 service. Add FortiGate as an allowed device in FortiData.

After configuring the fabric connector in FortiData and adding FortiGate as an allowed device, go to FortiGate and complete the connection.

**To configure FortiData in the GUI:**

**1.** In FortiData on the *Fabric > Connector* page, enable security fabric, specify the details of the FortiGate, and click *SAVE*.

<!-- page 4941 -->

The authorization status is shown as *Pending Authorized* at this point as the FortiGate configuration is not complete yet. **2.** On the *System > Certificates* page, verify that at least one TLS certificate is listed. FortiData includes a default certificate that you can use.

**3.** On the *Fabric > HTTP2 Service* page, ensure you have selected a valid certificate, which is required for the HTTPS connection between the FortiGate and FortiData. The default certificate will be used if you do not have any custom ones imported.

<!-- page 4942 -->

**To add FortiGate as an allowed device in the GUI:**

**1.** Go to *Fabric > HTTP2 Service*. **2.** Under *Settings*, click *ADD DEVICE*.

**3.** From the *Device Type* dropdown list, select *FortiGate*. **4.** In the *IPv4 Address / Ranges* field, enter `0.0.0.0/0` to allow all IP addresses, or enter a specific IP or IP range for the FortiGate to restrict access for security reasons.

**5.** From the *Associated Scan Policies* dropdown list, select the desired scan policy, or create a new one. **6.** Configure any advanced settings as needed to narrow down the file types and size to scan. **7.** Click *Save*.

### Enabling FortiData

FortiData can be enabled only in the CLI.

<!-- page 4943 -->

**To enable FortiData in the CLI:**

**1.** In FortiOS, enable FortiData:

```
config system fortidata
    set status enable
    unset source-ip
    set interface-select-method auto
    set vrf-select 0
end
```

| **Command** | **Description** |
|---|---|
| `status {enable \| disable}` | Enable/disable FortiData. |
| `source-ip <string>` | Source IPv4 address used to communicate with FortiData. |
| `interface-select-method` `{auto \| sdwan \|` `specify}` | Specify how to select outgoing interface to reach server. • `auto`: Set outgoing interface automatically. • `sdwan`: Set outgoing interface by SD-WAN or policy routing rules. • `specify`: Set outgoing interface manually. |
| vrf-select | VRF ID used for connection to server (0 to 511, default = 0). |

### Authorizing FortiData

On FortiGate, authorize FortiData to establish a connection between the two products.

**To authorize FortiData:**

**1.** Find the required serial number and certificate information for the incoming connection:

```
# diagnose sys csf authorization pending-list
Type
                Serial
                                        IP Address
                                                               HA-Members
         Appliance
                         Path
----------------------------------------------------------------------------------------------
------------------------------------------
Downstream
                FDTVMSTM26000039
                                        10.6.30.187
         fortidata
                         FG6H1FTB22902589:FDTVMSTM26000039
Certificate(0):
        Subject:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiData, CN
= FDTVMSTM26000039, emailAddress = support@fortinet.com
        Issuer:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate
Authority, CN = fortinet-subca2001, emailAddress = support@fortinet.com
[...]
-----END CERTIFICATE-----
```

**2.** Approve the FortiData by passing its specific serial number discovered in the previous step into the following command:

<!-- page 4944 -->

```
# diagnose sys csf authorization accept FDTVMSTM26000039
    Action saved in system.csf.trusted-list
```

**3.** To further verify the authorization status in FortiData, go to the *Fabric > Connector* page and ensure that the authorization status is *Authorized*.

**4.** Go to the *Log & Report > System Events* page and verify that a log entry is generated indicating a device joined the Security Fabric. Confirm that the serial number displayed in the log details is *FDTVMSTM26000039*.

<!-- page 4945 -->

### Diagnostics

Use the following diagnose commands to debug FortiData integration issues:

- Verify the integration is successful and a list of supported file types is returned:

```
# diagnose sys icb status
current time 2025-06-18 15:32:39 -07:00
icb.status_updated.count: 21
icb.status_updated.last.time: 1750282634
icb.status_updated.last.ago: 3325
icb.status_updated.last.local: 2025-06-18 14:37:14 -0700
======= fai =======
icb.state: stop
icb.file_type_list: not available
======= fsa =======
icb.state: stop
icb.file_type_list: not available
======= fortidata =======
icb.state: ready
icb.file_type_list:
ft.1: AVFT_JAVASCRIPT (7)
ft.2: AVFT_MSOFFICE (10)
ft.3: AVFT_PDF (42)
ft.4: AVFT_MSOFFICEX (52)
ft.5: AVFT_C_CPP (110)
ft.6: AVFT_JPEG (1006)
ft.7: AVFT_GIF (1007)
ft.8: AVFT_TIFF (1008)
ft.9: AVFT_PNG (1009)
ft.10: AVFT_BMP (1010)
icb.file_type_extensions:
ext.1: avif
ext.2: cer
ext.3: cfg
ext.4: conf
ext.5: crt
ext.6: csv
ext.7: env
ext.8: go
ext.9: ini
ext.10: java
ext.11: jpeg
ext.12: json
ext.13: key
ext.14: kt
ext.15: md
ext.16: odp
ext.17: ods
ext.18: odt
ext.19: p7b
ext.20: pem
ext.21: php
ext.22: py
ext.23: rtf
ext.24: service
ext.25: sh
ext.26: tiff
ext.27: toml
ext.28: txt
ext.29: webp
ext.30: yaml
ext.31: yml
```

<!-- page 4946 -->
- Show statistics:

```
# diagnose sys icb stats
```

- Restart the ICB manager daemon:

```
# diagnose sys icb restart
```

- Query FortiData-related information:

```
# diagnose sys fortidata {labels | local-labels | service-ip}
```

## Configuring supported connectors

The *Supported Connectors* card displays the icons of different Fortinet devices that support full Security Fabric integration. Configuration of supported connectors requires some configuration on FortiOS and some configuration on the supported connector device.

Click a device name card to access documentation that explains how configure it in the Security Fabric.

<!-- page 4947 -->

### Supported connectors overview

The following is an overview of how to add supported connectors to the Security Fabric:

**1.** In FortiOS, ensure Security Fabric is enabled, and prepare the root FortiGate for communication with supported Security Fabric devices. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) Configure pre-authorization of the supported Security Fabric device. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** On the supported Security Fabric device, configure the device to join the Security Fabric. See:

- Configuring FortiDeceptor on page 4955

- Configuring FortiMail on page 4956

- Configuring FortiMonitor on page 4957

- Configuring FortiNAC on page 4958

- Configuring FortiNDR on page 4960

- Configuring FortiTester on page 4960

- Configuring FortiVoice on page 4962

- Configuring FortiWeb on page 4963 **4.** Wait for the supported Security Fabric device to establish a connection with the root FortiGate in the Security Fabric. **5.** In FortiOS, authorize the supported Security Fabric device. See Authorizing supported connectors on page 4954. If the supported device is pre-authorized, you can skip this step. **6.** In FortiOS, go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view information about the authorized device.

### Preparing FortiGate for supported Security Fabric devices

Before adding supported Security Fabric devices to FortiGate, ensure the following:

- On FortiGate, ensure that Security Fabric is enabled.

- On the root FortiGate of the Security Fabric, ensure that *Allow other Security Fabric devices to join* is enabled.

- On the root FortiGate, ensure that the appropriate interface is enabled to listen for supported Fabric devices.

- (As needed) On the root FortiGate, ensure that *Allow downstream device REST API access* is enabled, if the device requires REST API access to the root FortiGate, and select an administrator profile. The minimum permission required for the selected *Administrator profile* is *Read/Write* for *User & Device* (`set authgrp read-write`).

See Configuring the root FortiGate and downstream FortiGates on page 4848 for details.

Although optional, you can configure pre-authorization of the supported Fabric device on the root FortiGate. Pre-authorized devices can join the Security Fabric at any time, and do not require manual authorization in FortiOS. See Configuring pre-authorization of supported Security Fabric devices on page 4949.

The following table identifies commands used for adding supported devices to the Security Fabric.

<!-- page 4948 -->

| **Command** | **Description** |
|---|---|
| `config system interface` `edit <port name>` `set allowaccess` `{protocols}` `next` `end` | Specify management access to the port for the supported Security Fabric device. |
| `config system csf` `set status enable` | Enable the Security Fabric on FortiGate. |
| `config system csf` `set group-name <string>` | Specify a group name for the Security Fabric. |
| `config system csf` `set downstream-access` `enable` | On the root FortiGate of the Security Fabric, enable downstream access. |
| `config system csf` `set downstream-` `accprofile <string>` | Specify the administration profile used for REST API access. |
| `config system csf` `config trusted-list` | Configure pre-authorization for a device. |

In this example FortiNDR is added to the Security Fabric using the CLI.

**To add FortiNDR to the Security Fabric in the CLI:**

**1.** Configure the interface to allow other Security Fabric devices to join:

```
config system interface
    edit "port1"
        set allowaccess ping https ssh http fgfm fabric
    next
end
```

**2.** Enable the Security Fabric:

```
config system csf
    set status enable
    set group-name "fabric-ai"
end
```

**3.** In FortiNDR, configure the device to join the Security Fabric:

```
config system csf
    set status enable
    set upstream-ip 10.6.30.14
    set managment-ip 10.6.30.251
end
```

<!-- page 4949 -->
**4.** Authorize the FortiNDR in FortiOS:

```
config system csf
    config trusted-list
        edit "FAIVMSTM21000000"
            set authorization-type certificate
            set certificate "*******************"
        next
    end
end
```

### Configuring pre-authorization of supported Security Fabric devices

When the serial number or certificate for a supported Security Fabric device is added to the trusted list on the root FortiGate, the device can join the Security Fabric as soon as it connects.

Pre-authorization is optional. When a supported Security Fabric device connects to the Security Fabric without pre-authorization configured, you can manually authorize the device in FortiOS. See Authorizing supported connectors on page 4954.

Before you can configure pre-authorization with a certificate, you must download the certificate for the device to your management computer.

See also Authorizing Security Fabric devices by certificate on page 4965.

**To configure pre-authorization in the GUI:**

**1.** On the root FortiGate, go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** In the *Device authorization* field and click *Edit*. The *Device Authorization* pane opens. **3.** Click *Create New* to add a new device for pre-authorization. **4.** Enter the device name in the *Name* field. **5.** Select the *Authorization type*, either *Serial Number* or *Certificate*. **6.** If *Certificate* is selected, click *Browse* to upload the certificate from the management computer for the supported Security Fabric device. **7.** Set the *Action* to *Accept*. **8.** Click *OK* and add more devices as required. **9.** Click *OK*.

**To configure pre-authorization in the CLI:**

This example shows how to configure pre-authorization of a FortiVoice with a certificate.

<!-- page 4950 -->

```
config system csf
    config trusted-list
        edit "<name>"
            set action accept
            set authorization-type certificate
            set certificate "-----BEGIN CERTIFICATE-----
...
<encrypted_certificate_data>
...
-----END CERTIFICATE-----"
        next
    end
end
```

### Pre-authorizing using the FortiMail certificate

In this example, FortiMail is configured for pre-authorization using a certificate.

**To pre-authorize FortiMail using a third-party or default certificate:**

**1.** Log in to FortiMail. **2.** Download the certificate. For example, in Chrome: **a.** In the left side of the address bar, click the icon to view the site information. **b.** Click *Certificate.* **c.** Click the *Details* tab, then click *Copy to File*.

**d.** The *Certificate Export Wizard* opens. Click *Next* to continue.

<!-- page 4951 -->

**e.** For the file format, select *Base-64 encoded X.509 (.CER)*, then click *Next*.

**f.** Browse to the folder location and enter a file name, then click *Next*. **g.** Click *Finish*, then click *OK* to close the dialog box. **3.** In FortiOS, go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **4.** Beside *Device authorization*, click *Edit > Create New* and configure the following: **a.** Enter the FortiMail serial number. **b.** Set the *Authorization type* to *Certificate*. **c.** Click *Browse* to upload the .CER file you saved previously.

**d.** Click *OK*.

### Pre-authorizing using the FortiVoice certificate

In this example, FortiVoice is configured for pre-authorization using a certificate.

**To pre-authorize a FortiVoice using a third-party or default certificate in the GUI:**

**1.** Log in to the FortiVoice. **2.** Download the certificate. For example, in Chrome: **a.** In the left side of the address bar, click the icon to view the site information. **b.** Click *Certificate*. **c.** In the *Certificate* window, click the *Details* tab, then click *Copy to File*.

<!-- page 4952 -->

**d.** The *Certificate Export Wizard* opens. Click *Next*. **e.** Set the format to *Base-64 encoded X.509 (.CER)*, then click *Next*.

**f.** Browse to the folder location, enter a file name, then click *Next*. **g.** Click *Finish*, then click *OK* to close the wizard. **3.** In FortiOS, go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **4.** Beside *Device authorization*, click *Edit*. **5.** Click *Create New* and enter the following:

<!-- page 4953 -->

**a.** In the *Name* field, enter the FortiVoice serial number. **b.** Set the *Authorization type* to *Certificate*. **c.** Upload the .CER file.

**d.** Click *OK*, then close the *Device authorization* pane.

### Pre-authorizing using the FortiWeb certificate

In this example, FortiWeb is configured for pre-authorization using a certificate.

**To authorize a FortiWeb to join the Security Fabric in FortiOS:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** Beside *Device authorization*, click *Edit*. The *Device authorization* pane opens. **3.** Add the FortiWeb: **a.** Click *Create New* and enter a device name. **b.** For *Authorization type*, select *Certificate*. **c.** Click *Browse* to upload the certificate. **d.** For *Action*, select *Accept*. **e.** Click *OK*. The FortiWeb appears in the table.

<!-- page 4954 -->

### Authorizing supported connectors

Supported connectors can be authorized from the *Security Fabric > Fabric Connectors* page.

For information about authorizing other devices, see Authorizing devices on page 4239.

**To authorize a supported connector in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* , either by selecting it in the tree menu, or clicking the link in the notification center dropdown.

**2.** In the *Security Fabric Connectors* section, click on the card of the unauthorized device, and select *Authorize*.

**3.** Verify the device certificate, then click *Accept*.

The device is authorized and should come online in a few moments. If the device does not come online in six to eight minutes, check its connection settings.

<!-- page 4955 -->

**To authorize a supported connector in the CLI:**

```
config system csf
    config trusted-list
        edit "<serial number>"
            set action accept
        next
    end
end
```

### Configuring FortiDeceptor

FortiDeceptor can be added to the Security Fabric so it appears in the topology views and the dashboard widgets.

FortiDeceptor requires REST API access to FortiGate.

**To add FortiDeceptor to the Security Fabric in the GUI:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiDeceptor to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) In FortiOS, configure pre-authorization of FortiDeceptor to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** In FortiDeceptor, integrate the device: FortiDeceptor instructions are included for convenience. For the latest FortiDeceptor instructions, see the *FortiDeceptor Administration Guide*. **a.** Go to *Fabric > Quarantine Integration*. **b.** Click *Quarantine Integration With New Device*. **c.** Click the toggle to enable the device. **d.** For *Upstream IP Address*, enter the root FortiGate's management IP address.

**e.** Click *Apply*. **4.** In FortiOS, authorize the FortiDeceptor. See Authorizing supported connectors on page 4954. If FortiDeceptor is pre-authorized, you can skip this step. **5.** Go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information. Physical topology view:

<!-- page 4956 -->

Logical topology view:

### Configuring FortiMail

FortiMail can be added to the Security Fabric so it appears in the topology views and the dashboard widgets.

**To add FortiMail to the Security Fabric in the GUI:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiMail to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) In FortiOS, configure pre-authorization of FortiMail to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** In FortiMail, integrate the device:

<!-- page 4957 -->

FortiMail instructions are included for convenience. For the latest FortiMail instructions, see the *FortiMail* *Administration Guide*. **a.** Go to *System > Customization* and click the *Corporate Security Fabric* tab (or the *Corporate Security* *Fabric* tab in FortiMail 6.4.2 and earlier). **b.** Click the toggle to enable the Fabric. **c.** Enter the *Upstream IP Address* (root FortiGate) and the *Management IP* of the FortiMail. **d.** Click *Apply*. **4.** In FortiOS, authorize the device. See Authorizing supported connectors on page 4954. If FortiMail is pre-authorized, you can skip this step. **5.** On FortiOS, go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information.

### Configuring FortiMonitor

FortiMonitor can be added to the Security Fabric so it appears in the topology views and the dashboard widgets.

FortiMonitor requires REST API access to FortiGate.

**To add FortiMonitor to the Security Fabric:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiMonitor to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) In FortiOS, configure pre-authorization of FortiMonitor to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** In FortiMonitor, start configuring the device to join the Security Fabric (see Enable Security Fabric monitoring for detailed instructions): **a.** Complete the *Discovery Details* page.

**4.** In FortiOS, authorize the FortiMonitor. See Authorizing supported connectors on page 4954. If FortiMonitor is pre-authorized, you can skip this step.

<!-- page 4958 -->

**5.** Go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information. Physical topology view:

Logical topology view:

**6.** In FortiMonitor, complete the device configuration. (See Enable Security Fabric monitoring for detailed instructions.)

### Configuring FortiNAC

A FortiNAC device can be added to the Security Fabric on the root FortiGate. After the device has been added and authorized, you can log in to the FortiNAC from the FortiGate topology views.

FortiNAC requires REST API access to FortiGate.

Adding a FortiNAC to the Security Fabric requires a FortiNAC with a license issued in the year 2020 or later that includes an additional certificate. The device cannot be added if it has an older license. Use the `licensetool` in the FortiNAC CLI to determine if your license includes the additional certificate.

<!-- page 4959 -->

**To add FortiNAC to the Security Fabric in the GUI:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiNAC to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. On the root FortiGate, *Allow downstream* *device REST API access* must be enabled. **2.** (Optional) In FortiOS, configure pre-authorization of FortiNAC to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** On FortNAC, configure telemetry and input the IP address of the root FortiGate. See the FortiNAC Security Fabric SSO guide for more information. **4.** In FortiOS on the root FortiGate, authorize the FortiNAC. See Authorizing supported connectors on page 4954. If FortiNAC is pre-authorized, you can skip this step. **5.** Go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information. Physical topology view:

Logical topology view:

**6.** Run the following command in the CLI to view information about the FortiNAC device's status:

```
# diagnose sys csf downstream-devices fortinac
{
  "path":"FG5H1E5818900126:FNVMCATM20000306",
  "mgmt_ip_str":"10.1.100.197",
  "mgmt_port":0,
  "admin_port":8443,
  "serial":"FNVMCATM20000306",
  "host_name":"adnac",
  "device_type":"fortinac",
  "upstream_intf":"port2",
  "upstream_serial":"FG5H1E5818900126",
  "is_discovered":true,
  "ip_str":"10.1.100.197",
  "downstream_intf":"eth0",
  "authorizer":"FG5H1E5818900126",
  "idx":1
}
```

<!-- page 4960 -->
### Configuring FortiNDR

FortiNDR can be added to the Security Fabric so that it appears in the topology views and the dashboard widgets.

**To add FortiNDR to the Security Fabric in the GUI:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiNDR to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) In FortiOS, configure pre-authorization of FortiNDR to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** On FortiNDR: **a.** Verify that the pre-trained models (engines) are up to date. See FortiGuard in the FortiNDR Administration Guide for more information. **b.** Configure and authorize the FortiGate. See Security Fabric Connector in the FortiNDR Administration Guide for more information. **4.** In FortiOS on the root FortiGate, authorize the FortiNDR. See Authorizing supported connectors on page 4954. If FortiNDR is pre-authorized, you can skip this step. **5.** On FortiOS, go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information.

### Configuring FortiTester

FortiTester can be added to the Security Fabric and authorized from the Security Fabric topology views. Once added, the FortiTester will appear in the *Security Fabric* widget on the dashboard.

**To add FortiTester to the Security Fabric in the GUI:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiTester to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) In FortiOS, configure pre-authorization of FortiTester to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** In FortiTester, enable the Security Fabric: See also the *FortiTester Administration Guide*. **a.** Go to *System Settings > Security Fabric > Settings*. **b.** Click the toggle to enable the device (*Enable Security Fabric*).

<!-- page 4961 -->

**c.** Enter the *FortiGate Root IP Address*.

**d.** Click *Apply*. **4.** In FortiOS, authorize the FortiTester. See Authorizing supported connectors on page 4954. If FortiTester is pre-authorized, you can skip this step. **5.** Go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information. Physical topology view:

Logical topology view:

<!-- page 4962 -->

### Configuring FortiVoice

A FortiVoice can be added to the Security Fabric on the root FortiGate. Once the FortiVoice is added and authorized, you can log in to the device from the Security Fabric topology pages.

**To add FortiVoice to the Security Fabric in the GUI:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiVoice to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) In FortiOS, configure pre-authorization of FortiVoice to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949. **3.** On FortiVoice, enable the Security Fabric. See Enabling Security Fabric in the FortiVoice Phone System Administration Guide. **4.** In FortiOS, authorize the FortiVoice. See Authorizing supported connectors on page 4954. If FortiVoice is pre-authorized, you can skip this step. **5.** Go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information. Physical topology view:

<!-- page 4963 -->

Logical topology view:

**6.** For additional device (FortiFone) information, go to the *Security Fabric > Asset Identity Center* page.

### Configuring FortiWeb

A FortiWeb can be added to the Security Fabric on the root FortiGate.

**To add FortiWeb to the Security Fabric in the GUI:**

**1.** In FortiOS, ensure that FortiGate is prepared to add FortiWeb to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4947. **2.** (Optional) In FortiOS, configure pre-authorization of FortiWeb to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4949.

<!-- page 4964 -->

**3.** On FortiWeb, edit the FortiGate *Fabric Connector* settings. See Fabric Connector: Single Sign On with FortiGate. The *Connection Status* is currently *Authorize pending*. **4.** In FortiOS, authorize the FortiWeb. See Authorizing supported connectors on page 4954. If FortiWeb is pre-authorized, you can skip this step. **5.** Go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology* to view more information. Physical topology view:

Logical topology view:

<!-- page 4965 -->

## Allowing FortiDLP Agent communication through the FortiGate

Every FortiDLP Agent requires a direct connection to the FortiDLP Cloud to report real-time data and receive configuration updates. This is outlined in Allowing communication between the FortiDLP Agent and FortiDLP Cloud.

As such, FortiDLP Agents operating behind the FortiGate firewall must be able to reach the FortiDLP Cloud servers. The servers must be trusted by the FortiGate and a corresponding firewall policy must allow traffic to these servers.

**To view the FortiDLP Cloud server addresses on the FortiGate:**

**1.** Go to *Policy & Objects > Internet Service Database*. **2.** Search for *FortiDLP*. **3.** Double-click the *Fortinet-FortiDLP.Cloud* entry to view it. **4.** In the right hand panel, click *View/Edit Entries* to see the addresses.

**To allow traffic to FortiDLP Cloud servers:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create new*. **3.** Select the *Incoming interface* and the *Outgoing interface*. **4.** Select the *Source* address. **5.** For the *Destination* address **a.** Click in the field and, in the slide-out pane, select *Internet Service* from the drop-down menu. **b.** Search for *FortiDLP*. **c.** Select the *Fortinet-FortiDLP.Cloud* entry. **d.** Click *Close*. **6.** Leave remaining settings as their default values and click *OK*.

## Authorizing Security Fabric devices by certificate

Downstream Security Fabric members can be authorized based on the certificate issuer's CN and the device's subject CN. As long as the issuer is a trusted CA, or one of the CAs in the hierarchy of signing chain is a trusted CA, downstream devices will maintain authorization, even if certificates are renewed, reducing administration reauthorization frequency.

Use the following commands:

```
config system csf
    ...
    config trusted-list
        edit <name>
            set action [accept | deny]
            set ca <string>
            set ca-fingerprint <string>
            set cn <string>
            set index <integer>
            set role {downstream | upstream}
        next
    end
end
```

<!-- page 4966 -->
| **Option** | **Description** |
|---|---|
| `ca <string>` | Used for custom certificates. Displays the name of the CA from the certificate chain for the downstream FortiGate in a Security Fabric. You must upload the CA to the root FortiGate, and edit the certificate to set `fabric-ca enabled`. |
| `ca-fingerprint <string>` | SHA512 fingerprint of a CA on the certificate chain for the downstream FortiGate. |
| `cn <string>` | Displays the value retrieved from the Security Fabric pending list. Can be a factory or custom certificate. Can also be the serial number for the downstream or upstream FortiGate. When set to a serial number, the factory certificate is used by default. |
| `role {downstream \|` `upstream}` | Device role to this member: • `downstream`: Downstream device (client). • `upstream`: Upstream device (server). |

Starting in FortiOS 8.0.0, the following commands are no longer available:

```
config system csf
    ...
    config trusted-list
        edit <name>
            set action [accept|deny]
            set authorization-type {serial | certificate}
            set certificate <var-string>
            set downstream-authorization {enable | disable}
            set ha-members <string>
            set index <integer>
            set serial <string>
        next
    end
end
```

### Example

This example uses the following FortiGates in a Security Fabric:

- Root FortiGate: 30-FGT-HA-93

- Downstream FortiGate using a third-party certificate: 130-FGT-HA-95

<!-- page 4967 -->

- Downstream FortiGate using a built-in Fortinet_Factory certificate: 130-FGT-HA-91

Following is a summary of the process:

**1.** Configure the Security Fabric root FortiGate (130-FGT-HA-93): **a.** Enable the FortiGate to serve as the root FortiGate **b.** Import the CA certificate for the third-party certificate that downstream FortiGate 130-FGT-HA-95 will use to join the Security Fabric. **2.** Configure downstream FortiGate 130-FGT-HA-95: **a.** Enable the FortiGate to join the Security Fabric using a third-party certificate. **b.** Verify and authorize the root FortiGate in the Security Fabric. **3.** Configure downstream FortiGate 130-FGT-HA-91: **a.** Enable the FortiGate to join the Security Fabric through FortiGate 130-FGT-HA- using a built-in certificate. **b.** Verify and authorize the root FortiGate in the Security Fabric. **4.** On the root FortiGate (130-FGT-HA-93): **a.** Verify and authorize downstream FortiGate 130-FGT-HA-95 to join the Security Fabric. **b.** Verify and authorize downstream FortiGate 130-FGT-HA-91 to join the Security Fabric.

**To configure a Security Fabric root FortiGate in the GUI:**

**1.** Configure 130-FGT-HA-93 as Security Fabric root FortiGate. **a.** On the root FortiGate (130-FGT-HA-93), go to *Security Fabric > Fabric Connectors*, and double-click the *Security Fabric Setup* card to open it for editing. **b.** Set *Security Fabric role* to *Serve as Fabric Root*.

**c.** Set the remaining options, and click *OK*. **2.** On the root FortiGate (130-FGT-HA-93), import the CA certificate of the third-party certificate.

<!-- page 4968 -->

The imported CA certificate will be used to verify the downstream FortiGate (130-FGT-HA-95) when it joins the Security Fabric. **a.** Go to *System > Certificates*. **b.** Click *Create/Import > CA Certificates*. **c.** Complete the options, and click *OK* to import the CA certificate. **d.** Edit the imported CA in the CLI to enable `fabric-ca`: The CA is renamed to format `CSF_CA_Cert_uid in csf setting_index` (for example, `CSF_CA_Cert_` `ba22ec741e30ed89a0729517eb48859a_2`).

```
config vpn certificate ca
    edit "<CA certificate>"
        set range global
        set fabric-ca enable
    next
...
end
```

**e.** Double-click the renamed CA certificate to display its details.

**To configure a downstream FortiGate 130-FGT-HA-95 in the GUI:**

**1.** On the downstream FortiGate (130-FGT-HA-95), import the third-party certificate. **2.** Configure the downstream FortiGate to join the Security Fabric with the third-party certificate. **a.** Go to *Security Fabric > Fabric Connectors*. **b.** Set *Security Fabric role* to *Join Existing Fabric*. **c.** Set *Certificate* to *Third-party* and select the imported third-party certificate.

<!-- page 4969 -->

**d.** Set the remaining options and click *OK*. **3.** On the downstream FortiGate (130-FGT-HA-95), verify and authorize the root FortiGate (130-FGT-HA-93) in the Security Fabric.

**To configure a downstream FortiGate 130-FGT-HA-91 in the GUI:**

**1.** Configure the other downstream FortiGate (130-FGT-HA-91) to join the Security Fabric through downstream FortiGate 130-FGT-HA-95 using a built-in Fortinet_Factory certificate. When *Certificate* is set to *Built-in*, the certificate details are not shown.

<!-- page 4970 -->

**2.** On the downstream FortiGate 130-FGT-HA-91, verify and authorize the root FortiGate (130-FGT-HA-95) in the Security Fabric.

**To verify downstream FortiGates on the root FortiGate in the GUI:**

**1.** On the root FortiGate (130-FGT-HA-93), verify the downstream FortiGate (130-FGT-HA-95) certificate chain and accept it. The third-party certificate `ca` and `cn` fields for the downstream FortiGate (130-FGT-HA-95) are saved in the trusted list for the root FortiGate (130-FGT-HA-93). **2.** On the root FortiGate (130-FGT-HA-93), the downstream FortiGate (130-FGT-HA-95) is authorized.

<!-- page 4971 -->

**3.** On the root FortiGate (130-FGT-HA-93), verify downstream FortiGate 130-FGT-HA-91 certificate chain and accept it. The trusted-list on the root FortiGate is updated with information about the downstream FortiGate 130-FGT-HA-91. The `cn` field includes the serial number. The `ca` field is empty because built-in Fortinet_Factory certificate is verified by the built-in Factory CA. The downstream FortiGate 130-FGT-HA-91 is authorized.

<!-- page 4972 -->

**4.** On the downstream FortiGate (130-FGT-HA-95), the *Fabric Status* is *Authorized*. The trusted-list on the downstream FortiGate is updated to include the serial numbers.

<!-- page 4973 -->

**5.** On the other downstream FortiGate (130-FGT-HA-91), the *Fabric Status* is *Authorized*. The trusted-list on the downstream FortiGate is updated to include the serial numbers.

**To configure a Security Fabric root FortiGate in the CLI:**

**1.** Configure 130-FGT-HA-146 as Security Fabric root FortiGate:

```
config system csf
    set status enable
    set group-name "130_csf_9394"
    set downstream-access enable
    set downstream-accprofile "prof_admin"
end
```

**2.** Import to the root FortiGate the CA certificate for the third-party certificate for downstream FortiGate 130-FGT-HA-95.

<!-- page 4974 -->

**To configure downstream FortiGate 130-FGT-HA-95 in the CLI:**

**1.** Import the third-party certificate to FortiGate 130-FGT-HA-95.

```
config vpn certificate local
    edit "cert-sha2"
        set password *
        set range global
    next
end
```

**2.** Configure downstream FortiGate 130-FGT-HA-95 to join the Security Fabric using the third-party certificate:

```
config system csf
    set status enable
    set upstream "192.168.93.93"
    set certificate "cert-sha2"
    set downstream-access enable
    set downstream-accprofile "prof_admin"
    config trusted-list
    end
end
```

**3.** Verify the certificate chain and accept it.

```
# diagnose sys csf authorization pending-list
Type
                Serial
                                        IP Address
                                                               HA-Members
        Appliance
                        Path
----------------------------------------------------------------------------------------------
------------------------------------------
Upstream
                FGVMSLTM25096310
                                        172.18.64.3:49394
                         FGVMSLTM25096310
Certificate(0):
        Subject:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN
= FGVMSLTM25096310, emailAddress = support@fortinet.com
        Issuer:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate
Authority, CN = fortinet-subca2001, emailAddress = support@fortinet.com
        Valid from:
                     2025-09-21 18:27:19
                                          GMT
        Valid to:
                     2056-05-26 20:48:33
                                          GMT
# diagnose sys csf authorization accept FGVMSLTM25096310
Action saved in system.csf.trusted-list
```

**To configure a downstream FortiGate 130-FGT-HA-91 in the CLI:**

**1.** Configure downstream FortiGate 130-FGT-HA-91 to join the Security Fabric through FortiGate 130-FGT-HA-95 using a built-in certificate:

```
config system csf
    set status enable
    set upstream "10.6.30.95"
    set downstream-access enable
    set downstream-accprofile "prof_admin"
    config trusted-list
    end
end
```

<!-- page 4975 -->
**2.** Verify the upstream certificate chain from FortiGate 130-FGT-HA-95 and accept it.

```
# diagnose sys csf authorization pending-list
Type
                Serial
                                        IP Address
                                                               HA-Members
        Appliance
                        Path
----------------------------------------------------------------------------------------------
------------------------------------------
Upstream
                FGVMSLTM25096312
                                        172.18.64.3:49596
                         FGVMSLTM25096312
Certificate(0):
        Subject:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN
= FGVMSLTM25096312, emailAddress = support@fortinet.com
        Issuer:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate
Authority, CN = fortinet-subca2001, emailAddress = support@fortinet.com
        Valid from:
                     2025-09-21 18:28:49
                                          GMT
        Valid to:
                     2056-05-26 20:48:33
                                          GMT
# diagnose sys csf authorization accept FGVMSLTM25096312
Action saved in system.csf.trusted-list
```

**To verify downstream FortiGates on the root FortiGate in the CLI:**

**1.** On the root FortiGate (130-FGT-HA-93), verify the certificate chain for the downstream FortiGate 130-FGT-HA-95 and accept it:

```
# diagnose sys csf authorization pending-list
Type
                Serial
                                        IP Address
                                                               HA-Members
        Appliance
                        Path
----------------------------------------------------------------------------------------------
------------------------------------------
Downstream
                FGVMSLTM25096312
                                        172.18.64.3:49596
                                                               FGVMSLTM25096313
        fortigate
                        FGVMSLTM25096310:FGVMSLTM25096312
Certificate(0):
        Subject:
                     C = CA, ST = BC, L = Burnaby, O = Fortinet, OU = QA, CN = 10.1.100.1
        Issuer:
                     C = CA, ST = BC, L = Burnaby, O = Fortinet, OU = QA, CN = Eternity-CA
        Valid from:
                     2015-08-06 16:35:09
                                          GMT
        Valid to:
                     2035-08-01 16:35:09
                                          GMT
# diagnose sys csf authorization accept FGVMSLTM25096312
Action saved in system.csf.trusted-list
```

For downstream FortiGate 130-FGT-HA-95, the third-party certificate `ca` and `cn` fields are updated in the trusted-list for the root FortiGate (130-FGT-HA-93):

<!-- page 4976 -->

```
config system csf
    set status enable
    set group-name "130_csf_9394"
    set downstream-access enable
    set downstream-accprofile "prof_admin"
    config trusted-list
        edit "FGVMSLTM25096312"
            set index 1
            set ca "CSF_CA_Cert_ba22ec741e30ed89a0729517eb48859a_2"
            set cn "10.1.100.1"
        next
    end
    config shared-objects
        edit "4670f93890ec08f97422e7c8816122c5"
            set trusted-list-entry "FGVMSLTM25096312"
        next
    end
end
```

The root FortiGate (130-FGT-HA-93) shows downstream FortiGate 130-FGT-HA-95 as authorized.

```
# diagnose sys csf downstream
 1:
        FGVMSLTM25096312 (192.168.95.95) UID: 4670f93890ec08f97422e7c8816122c5 Management-IP:
172.18.64.3 Management-port:49596 parent: FGVMSLTM25096310
        path:FGVMSLTM25096310:FGVMSLTM25096312
        data received: Y downstream intf:port7 upstream intf:port6 upstream vdom:root
         admin-port:443 authorizer:FGVMSLTM25096310
```

**2.** Verify downstream FortiGate 130-FGT-HA-91 certificate chain and accept it.

```
# diagnose sys csf authorization pending-list
Type
                Serial
                                        IP Address
                                                               HA-Members
        Appliance
                        Path
----------------------------------------------------------------------------------------------
------------------------------------------
Downstream
                FGVMSLTM25096396
                                        172.18.64.3:49192
                                                               FGVMSLTM25096397
        fortigate
                        FGVMSLTM25096310:FGVMSLTM25096312:FGVMSLTM25096396
Certificate(0):
        Subject:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN
= FGVMSLTM25096396, emailAddress = support@fortinet.com
        Issuer:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate
Authority, CN = fortinet-subca2001, emailAddress = support@fortinet.com
        Valid from:
                     2025-09-29 22:57:38
                                          GMT
        Valid to:
                     2056-05-26 20:48:33
                                          GMT
# diagnose sys csf authorization accept FGVMSLTM25096396
Action saved in system.csf.trusted-list
```

On downstream FortiGate 130-FGT-HA-91, the built-in Fortinet_Factory certificate `cn` field is saved in the trusted-list for the root FortiGate (130-FGT-HA-93). Because the downstream FortiGate is part of an HA cluster, the `cn` field includes primary and secondary serial numbers.

<!-- page 4977 -->

The `ca` field is empty because built-in Fortinet_Factory certificate is verified by the built-in Factory CA.

```
config system csf
    set status enable
    set group-name "130_csf_9394"
    set downstream-access enable
    set downstream-accprofile "prof_admin"
    config trusted-list
        edit "FGVMSLTM25096312"
            set index 1
            set ca "CSF_CA_Cert_ba22ec741e30ed89a0729517eb48859a_2"
            set cn "10.1.100.1"
        next
        edit "FGVMSLTM25096396"
            set index 2
            set ca ''
            set cn "FGVMSLTM25096396" "FGVMSLTM25096397"
        next
    end
    config shared-objects
        edit "4670f93890ec08f97422e7c8816122c5"
            set trusted-list-entry "FGVMSLTM25096312"
        next
        edit "d7e6029874fa17cffe3b86145c54572c"
            set trusted-list-entry "FGVMSLTM25096396"
        next
    end
end
```

Then the root FortiGate (130-FGT-HA-93) shows downstream FortiGate 130-FGT-HA-91 is authorized.

```
# diagnose sys csf downstream
 1:
        FGVMSLTM25096312 (192.168.95.95) UID: 4670f93890ec08f97422e7c8816122c5 Management-IP:
172.18.64.3 Management-port:49596 parent: FGVMSLTM25096310
        path:FGVMSLTM25096310:FGVMSLTM25096312
        data received: Y downstream intf:port7 upstream intf:port6 upstream vdom:root
         admin-port:443 authorizer:FGVMSLTM25096310
 2:
        FGVMSLTM25096396 (10.6.30.91) UID: d7e6029874fa17cffe3b86145c54572c Management-IP:
172.18.64.3 Management-port:49192 parent: FGVMSLTM25096312
        path:FGVMSLTM25096310:FGVMSLTM25096312:FGVMSLTM25096396
        data received: Y downstream intf:port1 upstream intf:port1 upstream vdom:root
         admin-port:443 authorizer:FGVMSLTM25096312
```
