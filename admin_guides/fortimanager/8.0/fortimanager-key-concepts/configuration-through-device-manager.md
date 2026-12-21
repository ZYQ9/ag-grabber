---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiManager Key Concepts"
title: "Configuration through Device Manager"
pages: [52, 55]
---

# Configuration through Device Manager

<!-- page 52 -->

The *Device Manager* module contains a database for each managed device. Each database contains the entire configuration of the managed device.

The database is created when the device is added to FortiManager, an FGFM connection is established between the device and FortiManager, and FortiManager retrieves the configuration from the managed device.

You can edit the database by using the following methods:

- Directly in *Device Manager*

- Indirectly by using the central management modules to provide changes to *Device Manager*

This section contains the following topics:

- Direct device database editing on page 52

- Indirect device database editing on page 52

- Model devices on page 53

- Zero-touch and low-touch provisioning on page 53

## Direct device database editing

In *Device Manager*, you can directly edit the device database. However the changes apply only to the device.

Some device settings can only be changed by directly editing the device database. For example, you can only change the hostname or the IP address for an interface by editing the device database in *Device Manager*.

After you change the settings, you must install the changes to the device. When you install the changes, the configuration in the FortiManager device database is compared to the configuration on the managed device, and the difference is installed to or removed from the device.

Policy package changes overwrite device database changes.

## Indirect device database editing

When you use the following central management modules to configure managed devices, the changes affect *Device Manager*, and you are indirectly editing the device database:

- *Policy & Objects*

- *AP Manager*

- *VPN Manager*

- *FortiSwitch Manager*

- *Extender Manager*

In the central management modules, you can make changes and apply the changes to one or more managed devices. For example, you can use *AP Manager* to create settings, and then apply the settings to every FortiGate that manages an AP.

<!-- page 53 -->

Each of the central management modules utilizes the Object Database to access shared objects, such as Address Objects, Security Profiles, and Services.

Any configuration done by using one of the central management modules generates settings that are then "pushed" to the device database on the next policy package install. This push overwrites the existing configuration in the device's database for that setting.

After the device database has been updated by the policy package push, an install of the device database takes place in the same way as if you edited directly.

## Model devices

Model devices are used to store configuration for a device that is not yet online and not yet connected to the network.

Once the device is online, connected to the network, and connected to FortiManager, the following process begins:

- FortiManager adds the unregistered FortiGate device.

- The FortiGate device is authorized for management by FortiManager.

- FortiManager checks the version of the Internet Service database on the FortiGate. If the Internet Service database is lower on the FortiGate, FortiManager requests FortiGate to update its objects.

- After the Internet Service database version is updated on the FortiGate device, FortiManager installs the configuration to the FortiGate. If the Internet Service database version is not updated after three minutes, FortiManager still installs the configuration to the FortiGate.

See also Adding offline model devices on page 115.

## Zero-touch and low-touch provisioning

FortiManager supports zero-touch provisioning (ZTP) and low-touch provisioning (LTP) of FortiGate devices using model devices.

A model device is configured for a FortiGate device before it is added to FortiManager. The FortiManager administrator can apply device configurations and policies to the model device. When the real FortiGate comes online and is connected to FortiManager, the auto-link process begins, and the device settings and policies are installed on the real device. Once auto-linking is complete, the real device is configured and connected to FortiManager for central management, replacing the model device.

How the FortiGate devices discover and connect to the FortiManager determines if it is zero-touch or low-touch provisioning.

### Zero-touch provisioning

Preconfiguration of FortiGate is **not** required. FortiGate boots up, obtains connectivity to the WAN or Internet, and connects to the FortiManager for auto-linking and central management. Example methods for ZTP include:

<!-- page 54 -->

### FortiCloud/FortiDeploy

FortiGate boots up and obtains its internet connectivity from a DHCP server, automatically connects to FortiCloud, and obtains the location of the FortiManager from FortiCloud.

### DHCP Option 240/241

FortiGate boots up and obtains its WAN connectivity from a DHCP server, and the same DHCP server provides the location of FortiManager using DHCP Option 240/241.

**ZTP with DHCP Option 240/241**

For ZTP methods where DHCP is used to establish the FortiGate’s network connection, generally, FortiGate models that have ports labeled as 'WAN' have the interface IP addressing mode set to DHCP client. This provides the ability to connect with WAN upon boot from factory-default configuration. There are models with exceptions where a non-WAN interface has IP addressing mode set to DHCP client by default. The DHCP Option 240/241 will only work with FortiGates that are in factory default. If any setting is modified, the FortiGate will no longer accept the DHCP Option 240/241. Therefore, the DHCP Option 240/241 method of ZTP only works with models which have interfaces in DHCP client mode by default.

### USB boot method

FortiGate obtains its initial configuration from a USB stick.

### ZTP URL

Define basic network and central management settings in a script and generate a ZTP URL from that script. The resulting URL contains the required configuration and can be used by the FortiGate end user to initiate the ZTP process and apply initial network and central management settings to a new FortiGate device. See Generating ZTP URLs from scripts on page 316.

### Low-touch provisioning

Some preconfiguration on FortiGate is required before it can discover the FortiManager. For example, configuring network settings on FortiGate and providing the location of FortiManager.

### Related topics

See the following related topics for more information:

- Model devices on page 53

- Adding offline model devices on page 115

- Sequence of operations for installation to managed devices on page 60

- Adding FortiGate devices using automatic onboarding on page 133

- Generating ZTP URLs from scripts on page 316

<!-- page 55 -->
