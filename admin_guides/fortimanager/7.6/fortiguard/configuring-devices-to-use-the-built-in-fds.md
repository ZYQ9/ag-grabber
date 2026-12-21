---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiGuard"
title: "Configuring devices to use the built-in FDS"
pages: [957, 963]
---

# Configuring devices to use the built-in FDS

<!-- page 957 -->

After enabling and configuring the FortiManager system’s built-in FDS, you can configure devices to use the built-in FDS by providing the FortiManager system’s IP address and configured port as their override server.

Devices are not required to be authorized by FortiManager in *Device Manager* to use the built-in FDS for FortiGuard updates and services.

Some settings must be first configured on FortiManager before it can act as the FDS. After configuring FortiManager settings, the procedures for configuring devices to use the built-in FDS vary by device type. See the documentation available for your device for more information.

<!-- page 958 -->

**Prerequisite configuration of FortiManager:**

- *FortiGate Updates* and/or *Web Filtering* is enabled on the management interface used by devices connecting to FortiManager for FDS services. See *Service Access* in Configuring network interfaces on page 1039.

- Communication with the FortiGuard server settings are configured as required. See Settings on page 937.

- The types of FDN services that you want to provide through your FortiManager system’s built-in FDS are enabled as needed in FortiGuard settings. See Connecting the built-in FDS to the FDN on page 943 and Settings on page 937.

If you are connecting a device to a FortiManager system’s built-in FDS, some types of updates, such as antivirus engine updates, require you to enable SSH and HTTPS Administrative Access on the network interface which will receive push updates. See Network on page 1038 for details.

## FortiGuard Service Status

On FortiGate, the `include-default-servers` command controls whether the FortiGate can receive updates directly from the default FortiGuard servers.

In the managed FortiGate configuration, `include-defualt-servers` should be set to `disable` and the `server-address` should be set to the FortiManager IP address. This configuration ensures that the FortiGate will only receive updates from FortiManager, and that FortiManager will display the correct *Service Status* for the device.

When `include-default-servers` is `enabled`, the FortiGate update service list includes the production FDS server and FortiManager. If FortiGate receives an update from the FDS production server, FortiManager will not know that the FortiGate object's package version was updated, and FortiManager will not show the correct *Service Status*.

**Related information:**

- Using FortiManager as a local FortiGuard server in the FortiGate/FortiOS Administration Guide.

- Incoming Ports in the FortiManager Ports guide.

- Operating as an FDS in a closed network on page 943

- Connecting the built-in FDS to the FDN on page 943

## Handling connection attempts from unauthorized devices

The built-in FDS replies to FortiGuard update and query connections from devices authorized for central management by FortiManager. If the FortiManager is configured to allow connections from unauthorized devices, unauthorized devices can also connect.

For example, you might choose to manage a FortiGate unit’s firmware and configuration locally (from its GUI), but use the FortiManager system when the FortiGate unit requests FortiGuard antivirus and IPS updates. In this case, the FortiManager system considers the FortiGate unit to be an unauthorized device, and must decide how

<!-- page 959 -->

to handle the connection attempt. The FortiManager system will handle the connection attempt based on how it is configured. Connection attempt handling is only configurable via the CLI.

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

For more information, see the *FortiManager CLI Reference*.

## Configure a FortiManager without Internet connectivity to access a local Fort...

By default, FortiManager connects to the public FDN to download security feature updates, including databases and engines for security feature updates such as Antivirus and IPS. Your FortiManager can be configured to use a second, local FortiManager for FDS updates.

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

In a closed network environment, the upstream FortiManager can be configured to operate as the local FDS by manually downloading package updates and licenses. See Operating as an FDS in a closed network on page 943.

**2.** Configure the downstream FortiManager.

<!-- page 960 -->

**a.** On the second FortiManager, go to *FortiGuard > Settings*. **b.** Ensure that *Communication with FortiGuard Server* is set to *Global Servers*. **c.** Under *FortiGuard Antivirus and IPS Settings*: **i.** Turn on *Use Override Server Address for FortiGate/FortiMail* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8890. **ii.** If required, turn on *Use Override Server Address for FortiClient* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8891. **d.** Under *FortiGuard Web Filter and Email Filter Settings*: **i.** Turn on *Use Override Server Address for FortiGate/FortiMail* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8900. **ii.** If required, turn on *Use Override Server Address for FortiClient* and enter the IP address of the FortiManager unit being used as the FDS, and port number 8901. **e.** Click *Apply*. The FortiManager will use the second FortiManager unit as the FDS.

## Validating VM license entitlements for devices using FortiManager as FDS

You can use FortiManager acting as the FDS to validate the VM license entitlement of devices.

This allows you to validate your device's VM license while the device is operating in a closed network and is unable to directly communicate with FortiGuard.

For a list of the devices which support VM license validation, see the FortiManager Release Notes.

**To use FortiManager to validate VM license entitlement:**

**1.** If VM license entitlement validation is for an unauthorized device (devices connecting to the FortiManager for service updates which are not centrally managed by FortiManager), enable connection attempts from unauthorized devices. See Handling connection attempts from unauthorized devices on page 958. **2.** On the connecting device, override the FortiGuard settings to use the FortiManager IP address as an override server. These instructions vary depending on your device type. See the documentation for your device for instructions. **3.** After the connecting device requests license entitlement validation from the FortiManager acting as the FDS, FortiManager will connect to FortiGuard to validate the VM license entitlement.

**To use FortiManager in closed network to validate VM license entitlement:**

**1.** If VM license entitlement validation is for an unauthorized device (devices connecting to the FortiManager for service updates which are not centrally managed by FortiManager), enable connection attempts from unauthorized devices. See Handling connection attempts from unauthorized devices on page 958. **2.** Download your entitlement file through FortiCloud. See Requesting account entitlement files on page 950. **3.** Go to *FortiGuard > Settings*, and disable *Enable Communication with FortiGuard Server* to operate FortiManager in a closed network. See FortiGuard on page 913. This configuration can also be done through the FortiManager CLI:

<!-- page 961 -->

```
config fmupdate publicnetwork
   set status {enable | disable}
       enable <--- default setting, FMG can connect to FDS
       disable <-- closed network
```

**4.** Upload the entitlement file under *Upload Options for FortiGate/FortiMail >  Service License*. See Uploading account entitlement files on page 953. **5.** On the connecting device, override the FortiGuard settings to use the FortiManager IP address as an override server. These instructions vary depending on your device type. See the documentation for your device for instructions. **6.** After the connecting device requests license entitlement validation from the FDS (FortiManager), FortiManager will validate the VM license based on the uploaded entitlement file.

### Allowing VM license validation without adding unauthorized devices

Optionally, you can configure the following setting before the device connects to FortiManager to allow FortiManager to provide service updates and VM license validation without adding the connecting device as an unauthorized device in the *Device Manager*.

```
config fmupdate fds-setting
    set unreg-dev-option svc-only
end
```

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

**3.** Go to *FortiGuard > Settings*, and disable *Enable Communication with FortiGuard Server* to use FortiManager as the FDS. **4.** Under *Upload Options for FortiGate/FortiMail > Service License*, upload your entitlement file.

<!-- page 962 -->

**5.** On FortiSandbox, go to *System > FortiGuard*, enable *Use override FDN server to download multiple updates* *(IP or FQDN)*, and enter the FortiManager address as the override server. **6.** Click *Update from FDN now*.

**7.** FortiSandbox is added to FortiManager as an unauthorized device.

<!-- page 963 -->

**8.** On FortiSandbox, upload your VM license file. See Uploading the license file. FortiSandbox will connect to the FDS (FortiManager) for VM license entitlement validation, and FortiManager will validate the FortiSandbox VM license entitlement using the uploaded entitlement file.
