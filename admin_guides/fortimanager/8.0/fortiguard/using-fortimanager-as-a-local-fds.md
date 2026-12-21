---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiGuard"
title: "Using FortiManager as a local FDS"
pages: [1079, 1089]
---

# Using FortiManager as a local FDS

<!-- page 1079 -->

In FortiGuard Management, you can configure the FortiManager system to act as a local FDS, or use a web proxy server to connect to the FDN.

FortiManager systems acting as a local FDS synchronize their FortiGuard service update packages with the FDN, then provide FortiGuard these updates and look up replies to your private network’s FortiGate devices. The local FDS provides a faster connection, reducing Internet connection load and the time required to apply frequent updates, such as antivirus signatures, to many devices.

As an example, you might enable FortiGuard services to FortiGate devices on the built-in FDS, then specify the FortiManager system’s IP address as the override server on your devices. Instead of burdening your Internet connection with all the devices downloading antivirus updates separately, the FortiManager system would use the Internet connection once to download the FortiGate antivirus package update, then redistribute the package to the devices.

**FortiManager FDS updates available per platform**

To see a list of which updates are available per platform when FortiManager is acting as a local FDS, see the FortiManager Release Notes.

**Prerequisites**

Before you can use your FortiManager system as a local FDS, you must:

- Register your devices with Fortinet Customer Service & Support and enable the FortiGuard service licenses. See your device documentation for more information on registering your products.

- FortiManager must have a valid FortiCare Elite or FortiCare Premium support contract.

- If the FortiManager system’s Unregistered Device Options do not allow service to unauthorized devices, add your devices to the device list, or change the option to allow service to unauthorized devices. For more information, see the *FortiManager CLI Reference*.

<!-- page 1080 -->

For information about FDN service connection attempt handling or adding devices, see Device Manager on page 97.

- Enable and configure the FortiManager system’s built-in FDS. For more information, see Configuring network interfaces on page 1167.

- Connect the FortiManager system to the FDN. The FortiManager system must retrieve service update packages from the FDN before it can redistribute them to devices and FortiClient agents on the device list. For more information, see Connecting the built-in FDS to the FDN on page 1082.

- Configure each device or FortiClient endpoint to use the FortiManager system’s built-in FDS as their override server. You can do this when adding a FortiGate system. For more information, see Add devices on page 100 and Configuring devices to use the built-in FDS on page 1080.

**Trial License**

FortiManager-VM with a trial license does not support FortiGuard subscriptions and cannot act as a local FDS.

## Configuring devices to use the built-in FDS

After enabling and configuring the FortiManager system’s built-in FDS, you can configure devices to use the built-in FDS by providing the FortiManager system’s IP address and configured port as their override server.

Devices are not required to be authorized by FortiManager in *Device Manager* to use the built-in FDS for FortiGuard updates and services.

Some settings must be first configured on FortiManager before it can act as the FDS. After configuring FortiManager settings, the procedures for configuring devices to use the built-in FDS vary by device type. See the documentation available for your device for more information.

**Prerequisite configuration of FortiManager:**

- *FortiGate Updates* and/or *Web Filtering* is enabled on the management interface used by devices connecting to FortiManager for FDS services. See *Service Access* in Configuring network interfaces on page 1167.

- Communication with the FortiGuard server settings are configured as required. See Settings on page 1062.

- The types of FDN services that you want to provide through your FortiManager system’s built-in FDS are enabled as needed in FortiGuard settings. See Connecting the built-in FDS to the FDN on page 1082 and Settings on page 1062.

If you are connecting a device to a FortiManager system’s built-in FDS, some types of updates, such as antivirus engine updates, require you to enable SSH and HTTPS Administrative Access on the network interface which will receive push updates. See Network on page 1166 for details.

<!-- page 1081 -->

### FortiGuard Service Status

On FortiGate, the `include-default-servers` command controls whether the FortiGate can receive updates directly from the default FortiGuard servers.

In the managed FortiGate configuration, `include-defualt-servers` should be set to `disable` and the `server-address` should be set to the FortiManager IP address. This configuration ensures that the FortiGate will only receive updates from FortiManager, and that FortiManager will display the correct *Service Status* for the device.

When `include-default-servers` is `enabled`, the FortiGate update service list includes the production FDS server and FortiManager. If FortiGate receives an update from the FDS production server, FortiManager will not know that the FortiGate object's package version was updated, and FortiManager will not show the correct *Service Status*.

**Related information:**

- Using FortiManager as a local FortiGuard server in the FortiGate/FortiOS Administration Guide.

- Incoming Ports in the FortiManager Ports guide.

- Operating as an FDS in a closed network on page 1082

- Connecting the built-in FDS to the FDN on page 1082

## Handling connection attempts from unauthorized devices

The built-in FDS replies to FortiGuard update and query connections from devices authorized for central management by FortiManager. If the FortiManager is configured to allow connections from unauthorized devices, unauthorized devices can also connect.

For example, you might choose to manage a FortiGate unit’s firmware and configuration locally (from its GUI), but use the FortiManager system when the FortiGate unit requests FortiGuard antivirus and IPS updates. In this case, the FortiManager system considers the FortiGate unit to be an unauthorized device, and must decide how to handle the connection attempt. The FortiManager system will handle the connection attempt based on how it is configured. Connection attempt handling is only configurable via the CLI.

**To configure connection attempt handling:**

**1.** From the toolbar, open the `CLI Console`, or connect to the FortiManager with terminal emulation software. **2.** To configure the system to add unauthorized devices and allow service requests, enter the following command:

```
config system admin setting
       set unreg_dev_opt add_allow_service
end
```

**3.** To configure the system to add unauthorized devices but deny service requests, enter the following command:

```
config system admin setting
       set unreg_dev_opt add_no_service
end
```

<!-- page 1082 -->
For more information, see the *FortiManager CLI Reference*.

## Connecting the built-in FDS to the FDN

When you enable the built-in FDS and initiate an update either manually or by a schedule, the FortiManager system attempts to connect to the FDN.

If all connection attempts to the server list fail, the connection status will be *Disconnected*.

If the connection status remains *Disconnected*, you may need to configure the FortiManager system’s connection to the FDN by:

- configuring a connection through a web proxy.

- overriding the default IP address and/or port

After establishing a connection with the FDN, the built-in FDS can receive FortiGuard service update packages, such as antivirus engines and signatures or web filtering database updates, from the FDN.

**To enable the built-in FDS:**

**1.** Go to *FortiGuard > Settings*. **2.** Enable the types of FDN services that you want to provide through your FortiManager system’s built-in FDS. For more information, see Configuring FortiGuard services on page 1089. **3.** Click *Apply*. The built-in FDS attempts to connect to the FDN.

If the built-in FDS is unable to connect, you may need to enable the selected services on a network interface. For more information, see Configuring network interfaces on page 1167. If you still cannot connect to the FDN, check routes, DNS, and any intermediary firewalls or NAT devices for policies that block necessary FDN ports and protocols. See also Using FortiManager as a local FDS on page 1079.

## Operating as an FDS in a closed network

The FortiManager can be operated as a local FDS server when it is in a closed network with no internet connectivity.

Without a connection to a FortiGuard server, update packages and licenses must be manually downloaded from the Fortinet Support portal, and then uploaded to the FortiManager.

**Example topology**

In the topology example below, FortiManager is operating in a closed network without access to the FortiGuard Distribution Server (FDS), and is acting as the FDS for managed FortiGate devices. Update packages, license files and metadata files are downloaded from the Fortinet Support portal and an online FortiManager, and then uploaded to the air-gapped FortiManager.

<!-- page 1083 -->

**To use FortiManager as FDS in a closed network:**

**1.** On FortiGate, enable the update services/profiles that you require. **2.** On FortiManager, go to *FortiGuard > Settings* to configure FortiManager as a local FDS server:

<!-- page 1084 -->

| **Enable Communication with** **FortiGuard Servers** | Toggle *OFF* to disable communication with the FortiGuard servers. |
|---|---|
| **Enable Antivirus and IPS** **Service** | Toggle *ON* to enable antivirus and intrusion protection service, and select what versions for each product to support. |
| **Enable Web Filter Services** | Toggle *ON* to enable web filter services. When uploaded to FortiManager, the Web Filter database is displayed. |
| **Enable Email Filter Services** | Toggle *ON* to enable email filter services. When uploaded to FortiManager, the Email Filter database is displayed. |

**3.** Download the service update package(s) that are required by your managed devices. **a. Required**: Download the service update package(s) that are required by your managed device from the Fortinet Support Portal. Alternatively, you can export service update packages from an online FortiManager.

FortiGate only downloads service updates from FortiManager for the services/profiles that it has enabled. For more information on available services, see *FortiGuard* in the FortiGate Administration Guide.

**b. Optional**: If your managed FortiGate devices are using features which require metadata packages (for example, IPS or Application Control ), the relevant metadata packages must also be manually imported into the FortiManager. For example, FortiGates using the *Slim Extended Database* will require the *Signature Meta Data (IPS Slim)* package. Metadata packages are not available for download through the Fortinet Support Portal; instead, they can only be exported from an online FortiManager. See Exporting packages on page 1044. **c. Optional**: FortiClient EMS receives AntiVirus, Web Filter, Application Firewall, Vulnerability Scan, and Sandbox signatures and engines updates from FortiManager and deploys the updates to FortiClient while in an air-gapped or isolated network. You can export the relevant FortiGuard packages that provide signature and engine from an online FortiManager and import them on the offline FortiManager.

Online FortiManager devices used to export packages must include a valid license.

**4.** Go to *FortiGuard > Settings* and upload the service update packages:

> **Upload Options for FortiGate/FortiMail (and FortiSOAR)**

| **Packages and Database** | Select to upload antivirus and IPS packages, web filter databases, and email filter databases. Browse for the file you downloaded from the Fortinet Support portal on your management computer, or drag and drop the file onto the dialog box, and click *OK*. As databases can be large, we recommend uploading them using the CLI. See Uploading packages with the CLI on page 1085. |
|---|---|

> As databases can be large, we recommend uploading them using the CLI. See Uploading packages with the CLI on page 1085.

| **Service License** | Select to import the FortiGate or FortiSOAR license. |
|---|---|

<!-- page 1085 -->

> License files can be obtained from support by requesting your account entitlement for the device. See Requesting account entitlement files on page 1071. Browse for the file you downloaded from the Fortinet Support portal on your management computer, or drag and drop the file onto the dialog box, and click *OK*. Multiple entitlement files for different FortiCare accounts can be uploaded to FortiManager. This is required when the managed devices are registered to different FortiCloud accounts.

> Multiple entitlement files for different FortiCare accounts can be uploaded to FortiManager. This is required when the managed devices are registered to different FortiCloud accounts.

> **Upload Options for FortiClient**

| **AntiVirus/IPS Packages** | Select to upload the FortiClient AntiVirus/IPS packages. Browse for the file you downloaded from the Fortinet Support portal on your management computer, or drag and drop the file onto the dialog box, and click *OK*. |
|---|---|

### Uploading packages with the CLI

Packages and licenses can be uploaded using the CLI. This should be used when the packages being uploaded are large, like database packages.

**To upload packages and license files using the CLI:**

**1.** If not already done, disable communications with the FortiGuard server and enable a closed network with the following CLI commands:

```
config fmupdate publicnetwork
    set status disable
end
```

**2.** Upload an update package or license: **a.** Load the package or license file to an FTP, SCP, or TFTP server **b.** Run the following CLI command:

```
execute fmupdate {fgd-db-merge | ftp | scp | tftp} import <type> <filename> <server>
<port> <directory> <username> <password>
```

## Configure a FortiManager without Internet connectivity to access a local Fort...

By default, FortiManager connects to the public FDN to download security feature updates, including databases and engines for security feature updates such as Antivirus and IPS. Your FortiManager can be configured to use a second, local FortiManager for FDS updates.

<!-- page 1086 -->

**To use a second FortiManager as the FDS in cascade mode:**

**1.** Configure the upstream FortiManager that is connected to FDS. **a.** On the upstream FortiManager, enable *FortiGate Updates*, *FortiClient Updates*, and *Webfilter-Antispam* service access on the interface where the downstream FortiManager(s) will connect. For example, in the FortiManager CLI you can enter the following commands:

```
edit "port1"
       set ip x.x.x.x 255.255.254.0
       set allowaccess ping https ssh snmp http
       set serviceaccess fgtupdates fclupdates webfilter-antispam
       set type physical
next
```

In a closed network environment, the upstream FortiManager can be configured to operate as the local FDS by manually downloading package updates and licenses. See Operating as an FDS in a closed network on page 1082.

**2.** Configure the downstream FortiManager. **a.** On the second FortiManager, go to *FortiGuard > Settings*. **b.** Ensure that *Communication with FortiGuard Server* is set to *Global Servers*. **c.** Under *FortiGuard Antivirus and IPS Settings*: **i.** Turn on *Use Override Server Address for FortiGate/FortiMail* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8890. **ii.** If required, turn on *Use Override Server Address for FortiClient* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8891. **d.** Under *FortiGuard Web Filter and Email Filter Settings*: **i.** Turn on *Use Override Server Address for FortiGate/FortiMail* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8900. **ii.** If required, turn on *Use Override Server Address for FortiClient* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8901. **e.** Click *Apply*. The FortiManager will use the second FortiManager unit as the FDS.

## Validating VM license entitlements for devices using FortiManager as FDS

You can use FortiManager acting as the FDS to validate the VM license entitlement of devices.

This allows you to validate your device's VM license while the device is operating in a closed network and is unable to directly communicate with FortiGuard.

For a list of the devices which support VM license validation, see the FortiManager Release Notes.

<!-- page 1087 -->

**To use FortiManager to validate VM license entitlement:**

**1.** If VM license entitlement validation is for an unauthorized device (devices connecting to the FortiManager for service updates which are not centrally managed by FortiManager), enable connection attempts from unauthorized devices. See Handling connection attempts from unauthorized devices on page 1081. **2.** On the connecting device, override the FortiGuard settings to use the FortiManager IP address as an override server. These instructions vary depending on your device type. See the documentation for your device for instructions. **3.** After the connecting device requests license entitlement validation from the FortiManager acting as the FDS, FortiManager will connect to FortiGuard to validate the VM license entitlement.

**To use FortiManager in closed network to validate VM license entitlement:**

**1.** If VM license entitlement validation is for an unauthorized device (devices connecting to the FortiManager for service updates which are not centrally managed by FortiManager), enable connection attempts from unauthorized devices. See Handling connection attempts from unauthorized devices on page 1081. **2.** Download your entitlement file through FortiCloud. See Requesting account entitlement files on page 1071. **3.** Go to *FortiGuard > Settings*, and disable *Enable Communication with FortiGuard Server* to operate FortiManager in a closed network. See Using FortiManager as a local FDS on page 1079. This configuration can also be done through the FortiManager CLI:

```
config fmupdate publicnetwork
   set status {enable | disable}
       enable <--- default setting, FMG can connect to FDS
       disable <-- closed network
```

**4.** Upload the entitlement file under *Upload Options for FortiGate/FortiMail >  Service License*. See Uploading account entitlement files on page 1074. **5.** On the connecting device, override the FortiGuard settings to use the FortiManager IP address as an override server. These instructions vary depending on your device type. See the documentation for your device for instructions. **6.** After the connecting device requests license entitlement validation from the FDS (FortiManager), FortiManager will validate the VM license based on the uploaded entitlement file.

### Allowing VM license validation without adding unauthorized devices

Optionally, you can configure the following setting before the device connects to FortiManager to allow FortiManager to provide service updates and VM license validation without adding the connecting device as an unauthorized device in the *Device Manager*.

```
config fmupdate fds-setting
    set unreg-dev-option svc-only
end
```

<!-- page 1088 -->
### Example: Validating FortiSandbox-VM license entitlement using FortiManager FDS

In this example, both the FortiSandbox and FortiManager are in a closed network without access to FortiGuard.

The FortiManager administrator can upload the account entitlement file on FortiManager and then add the license to FortiSandbox to trigger the FortiSandbox-VM license entitlement validation through FortiManager.

**To validate the VM license of a FortiSandbox using FortiManager as the FDS:**

**1.** Download your entitlement file in FortiCloud. **2.** On FortiManager, enable service requests for unauthorized devices.

```
config system admin setting
    set unreg_dev_opt add_allow_service
end
```

**3.** Go to *FortiGuard > Settings*, and disable *Enable Communication with FortiGuard Server* to disable FortiManager's communication with FortiGuard. **4.** Under *Upload Options for FortiGate/FortiMail > Service License*, upload your entitlement file.

**5.** On FortiSandbox, go to *System > FortiGuard*, enable *Use override FDN server to download multiple updates* *(IP or FQDN)*, and enter the FortiManager address as the override server. **6.** Click *Update from FDN now*.

<!-- page 1089 -->

**7.** FortiSandbox is added to FortiManager as an unauthorized device.

**8.** On FortiSandbox, upload your VM license file. See Uploading the license file. FortiSandbox will connect to the FDS (FortiManager) for VM license entitlement validation, and FortiManager will validate the FortiSandbox VM license entitlement using the uploaded entitlement file.
