---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "System"
title: "Virtual Domains"
pages: [3696, 3738]
---

# Virtual Domains

<!-- page 3696 -->

Virtual Domains (VDOMs) are used to divide a FortiGate into two or more virtual units that function independently. VDOMs can provide separate security policies and, in NAT mode, completely separate configurations for routing and VPN services for each connected network.

Multiple VDOMs can be created and managed as independent units in multi-VDOM mode.

The number of FortiGate units is dependent on the FortiGate series and many FortiGate models support purchasing a license key to increase the maximum number. For example, 200 to 400 series FortiGates support 25 VDOMs while 500 to 900 series FortiGates support 50 VDOMs. Some exceptions may apply.

The following topics provide an overview of VDOM concepts, topologies, best practices, and the general configurations involved when working with multi-VDOM mode:

- VDOM overview on page 3696

- General configurations on page 3701

- Configuring global profiles on page 3709

- Backing up and restoring configurations in multi-VDOM mode on page 3710

The following topics provide examples of configuring VDOMs:

- Inter-VDOM routing configuration example: Internet access on page 3714

- Inter-VDOM routing configuration example: Partial-mesh VDOMs on page 3724

## VDOM overview

The following sections provide conceptual information on VDOMs:

- Multi-VDOM mode on page 3696

- Global settings on page 3697

- Global and per-VDOM resources on page 3697

- Management VDOM on page 3697

- VDOM types on page 3697

- Administrator roles and views on page 3698

- Inter-VDOM routing on page 3698

The following sections provide information on methods of VDOM configuration:

- Topologies on page 3698

- Best practices on page 3700

### Multi-VDOM mode

In multi-VDOM mode, the FortiGate can have multiple VDOMs that function as independent units. When multi-VDOM mode is first enabled, all VDOM configurations will move to the root VDOM by default. The root VDOM cannot be deleted, and remains in the configuration even if it is not processing any traffic. New VDOMs can be created, up to the VDOM limit allowable on your device.

<!-- page 3697 -->

### Global settings

Global settings are configured outside of a VDOM. They effect the entire FortiGate, and include settings such as interfaces, firmware, DNS, some logging and sandboxing options, and so on. Global settings should only be changed by top level administrators.

### Global and per-VDOM resources

Global and per-VDOM resources can be configured when the FortiGate is in multi-VDOM mode. Global resources apply to resources that are shared by the whole FortiGate, while per-VDOM resources are specific to each VDOM.

By default, all per-VDOM resource settings are set to have no limits. This means that any single VDOM can use all of the FortiGate device's resources. This could deprive other VDOMs of the resources that they require, to the point that could be unable to function. We recommend setting maximum values on the resources that are vital to you.

### Management VDOM

The management VDOM refers to the specific role that must be designated to one of the VDOMs. By default, the root VDOM is the management VDOM, and management-related services such as FortiGuard updates and other local out (self-originating) traffic such as logs to remote servers originate from the management VDOM. The management VDOM cannot be deleted. See Management VDOM on page 3702 for configuration details.

### VDOM types

When a FortiGate is in multi-VDOM mode, a VDOM can be configured as an *Admin*, *Traffic*, or LAN extension type VDOM.

When the VDOM type is set to *Admin*, the VDOM is used to administer and manage the FortiGate. Usually, the *Admin* VDOM resides in a management network which is only accessible by administrators. Global and VDOM administrators can log in to the FortiGate using SSH, HTTPS, and so on but traffic cannot pass through this *Admin* VDOM. A FortiGate does not need to have an *Admin* VDOM and, at most, there can only be one *Admin* VDOM per FortiGate.

When VDOM type is set to *Traffic*, the VDOM can pass traffic like a regular firewall. Most VDOMs will be *Traffic* type VDOMs. Network interfaces on a *Traffic* VDOM can also enable SSH, HTTPS, and so on for administrative and management purposes.

In general, an *Admin* VDOM has a subset of a *Traffic* VDOM’s capabilities. See Configure an administrative VDOM type on page 3705 for configuration details.

A LAN extension mode VDOM allows a remote FortiGate to provide remote connectivity to a local FortiGate over a backhaul connection. It can only be configured in the CLI. See FortiGate LAN extension on page 940 for details.

FortiGate-VM supports having at least two VDOMs; one that supports an administrative VDOM and another that supports a traffic VDOM.

<!-- page 3698 -->

### Administrator roles and views

When a FortiGate has been configured in multi-VDOM mode, the device can be managed by global administrators and per-VDOM administrators. Each type of administrator will have a different view of the GUI in multi-VDOM mode which corresponds to their role.

### Global administrators

Global administrators have complete visibility and access because the scope of their role is to manage the entire physical FortiGate device. An example of a global administrator is an administrator working for a managed security services provider (MSSP) providing the FortiGate as a multi-tenant environment to its clients.

When global administrators log into the GUI, from the *VDOM: Global* view they will see all pages for global settings shared between VDOMs, and VDOM-specific settings.

To create a global administrator that has access to all VDOMs and access to global settings, it must be created at the global level and must use the *super_admin* administrator profile.

See Administrator profiles on page 3600 and Local authentication on page 3565 for configuration details.

### VDOM administrators

VDOM administrators will be unable to view global settings or VDOMs not assigned to them because the scope of their role is restricted to managing specific VDOMs only. An example of a VDOM administrator is the administrator working for a company which is a client, or tenant, of an MSSP’s multi-tenant FortiGate.

When VDOM administrators log into the GUI, from the *VDOM:<VDOM>* view they will see pages for settings specific to the VDOM they have been configured to administer such as interfaces, routes, firewall policies, and security profiles.

See Create per-VDOM administrators on page 3704 for configuration details.

### Inter-VDOM routing

VDOM links are virtual interfaces that allow VDOMs to communicate internally without using additional physical interfaces. A VDOM link contains a pair of interfaces, each one connected to a VDOM to form each end of the inter-VDOM connection. Inter-VDOM routing can be configured in order to communicate between one VDOM to another.

When VDOMs are configured on your FortiGate unit, configuring inter-VDOM routing and VDOM links is similar to creating a VLAN interface. VDOM links can be managed in either the CLI or in the network interface list in the GUI.

See Inter-VDOM routing configuration example: Internet access on page 3714 for more information.

### Topologies

These are the main configuration types in multi-VDOM mode:

<!-- page 3699 -->

### Independent VDOMs

Multiple, completely separate VDOMs are created. Any VDOM can be the management VDOM, as long as it has Internet access to connect to FortiGuard services and other management resources. There are no inter-VDOM links, and each VDOM is independently managed.

### Internet access VDOM

In the Internet access VDOM configuration, Internet access is provided primarily by a single VDOM; for example, the management VDOM (depicted as root VDOM in the preceding diagram). Each tenant connects to the management VDOM via an inter-VDOM link. The management VDOM has complete control over Internet access, including the types of traffic that are allowed in both directions. This can improve security, as there is only one point of ingress and egress.

There is no communication between the other VDOMs.

### Meshed VDOMs

<!-- page 3700 -->

VDOMs can communicate with inter-VDOM links. In full-mesh configurations, all the VDOMs are interconnected. In partial-mesh configurations, only some of the VDOMs are interconnected.

In this configuration, inter-vdom links between tenants are created by the global administrator, but each tenant controls the firewall policies to allow access to other tenants.

See Inter-VDOM routing on page 3706 and Inter-VDOM routing configuration example: Internet access on page 3714 for configuration details.

### Administrative VDOM on a management network

The administrative VDOM type can be used to limit administrative access to the FortiGate using SSH, HTTPS and so on to administrators working from a management network. Administrators may be limited to management settings or may have global privileges to access other VDOMs. The user or tenant network (depicted as Network A in the diagram) uses a traffic type VDOM, which allows traffic to pass through it like a regular firewall and allows configuration of firewall-related settings. This configuration can improve security if the management network is a closed network and administrative access is not enabled on any interfaces on the traffic VDOM.

### Best practices

VDOMs can provide separate firewall policies and, in NAT mode, completely separate configurations for routing and VPN services for each connected network or organization. This section provides a list of best practices for configuring VDOMs.

### Per-VDOM resource setting

All per-VDOM resource settings are set to no limit by default. To ensure proper functionality of all VDOMs, it is recommended that you set some maximum values for the most vital resources. See Global and per-VDOM resources on page 3703 for configuration details.

### Virtual domains in NAT mode

Once the virtual domains have been enabled and one or more VDOMs have been created, they must be configured. The following steps provide a general overview of the configuration process.

<!-- page 3701 -->

**To configure VDOMs:**

**1.** Change the management virtual domain. **2.** Configure FortiGate interfaces for your VDOMs in NAT mode. **3.** Configure VDOM routing. **4.** Configure security policies for VDOMs in NAT mode. **5.** Configure UTM profiles for VDOMs in NAT mode. **6.** Test the configuration.

While you may not require all of the steps for your network topology, it is recommended that you perform them in the order given.

See General configurations on page 3701 for configuration details.

### Virtual clustering

Virtual clustering is an extension of FGCP HA that provides failover protection between two instances of one or more VDOMs operating on two FortiGates that are in a virtual cluster. A standard virtual cluster consists of FortiGates that are operating in active-passive HA mode with multiple VDOMs enabled. See HA virtual cluster setup on page 3768 for more details.

Typically, virtual clustering is configured with override enabled and uses device priorities to distribute traffic between the primary and secondary FortiGates.

If you decide to disable override for clustering, as a result of persistent renegotiating, you should disable it for both cluster units.

## General configurations

VDOMs can be configured in the GUI and the CLI. To ensure that no VDOMs are accidentally configured in the CLI, prompts can be enabled. These prompts will display to ask for confirmation that the VDOM is meant to be configured in the CLI.

**To configure confirmation prompts:**

```
config system global
    set edit-vdom-prompt enable
end
```

The following topics provide information on general VDOM configurations:

- Enable multi-VDOM mode on page 3702

- Management VDOM on page 3702

- Global and per-VDOM resources on page 3703

- Create per-VDOM administrators on page 3704

- Configure an administrative VDOM type on page 3705

- Assign interfaces to a VDOM on page 3706

<!-- page 3702 -->

- Inter-VDOM routing on page 3706

- Allow FortiGuard services and updates to initiate from a traffic VDOM on page 3708

### Enable multi-VDOM mode

Enable multi-VDOM mode and create the VDOMs in the GUI and CLI.

On FortiGate 90 series models and lower, VDOMs can only be enabled using the CLI.

**To enable VDOMs in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *System Operation Settings* sections, enable *Virtual Domains*. **3.** Click *OK*.

**To enable VDOMs in the CLI:**

```
config system global
    set vdom-mode multi-vdom
end
```

You will be logged out of the device when the VDOM mode is enabled.

### Management VDOM

By default, the management VDOM is *root*. The management VDOM can be manually assigned from the GUI or the CLI.

**To assign the management VDOM in the GUI:**

**1.** In the *Global* VDOM, go to *System > VDOM*. **2.** Select the VDOM you want to assign as the management VDOM. **3.** Click *Switch Management*. **4.** Click *OK*.

**To assign the management VDOM in the CLI:**

```
config global
    config system global
        set management-vdom <vdom>
    end
end
```

<!-- page 3703 -->
Only one management VDOM can exist at a time. It is strongly recommended that the management VDOM have Internet access otherwise management-related services, such as FortiGuard updates and queries, will not work.

### Global and per-VDOM resources

Global resources apply to resources that are shared by the whole FortiGate, while per-VDOM resources are specific to each VDOM.

**To configure global resources:**

**1.** In the *Global* VDOM, go to *System > Global Resources*. **2.** Enable the resource's override in the *Override Maximum* column, then enter the override value.

**3.** Click *Apply*. To reset all of the override values, click *Reset All*.

**To configure per-VDOM resources:**

**1.** In the *Global* VDOM, go to *System > VDOM*. **2.** Select the VDOM whose resources need to be configured and click *Edit*. **3.** Enable the resource's override in the *Override Maximum* column, then enter the override value. **4.** Optionally, enter a value in the *Guaranteed* column.

<!-- page 3704 -->

**5.** Click *OK*. To reset all of the override values, click *Reset All*.

### Create per-VDOM administrators

Per-VDOM administrators can be created that can access only the administrative or traffic VDOM. These administrators must use either the *prof_admin* administrator profile, or a custom profile.

A per-VDOM administrator can only access the FortiGate through a network interface that is assigned to the VDOM that they are assigned to. The interface must also be configured to allow management access. They can also connect to the FortiGate using the console port.

To assign an administrator to multiple VDOMs, they must be created at the global level. When creating an administrator at the VDOM level, the *super_admin* administrator profile cannot be used.

**To create a per-VDOM administrator in the GUI:**

**1.** On the FortiGate, connect to the *Global* VDOM. **2.** Go to *System > Administrators* and click *Create New > Administrator*. **3.** Fill in the required information, setting the *Type* as *Local User*. **4.** In the *Virtual Domains* field, add the VDOM that the administrator will be assigned to, and if necessary, remove the other VDOM from the list.

**5.** Click *OK*.

<!-- page 3705 -->

**To create a per-VDOM administrator using the CLI:**

```
config global
    config system admin
        edit <name>
            set vdom <VDOM_name>
            set password <password>
            set accprofile <admin_profile>
            ...
        next
    end
end
```

### Configure an administrative VDOM type

Individual VDOMs can be configured as an administrative type in multi-VDOM mode.

Only one administrative VDOM can exist at a time and cannot be set on a FortiWifi. A VDOM cannot be an administrative type and in transparent mode at the same time.

**To configure an administrative VDOM in the GUI:**

**1.** Go to *System > VDOM*. **2.** Click *Create New*. **3.** Enter a *Virtual Domain* name and set the *Type* to *Admin*. **4.** Click *OK*.

**5.** Click *OK* in the confirmation pane. The administrative VDOM is created.

<!-- page 3706 -->

**To configure the VDOM type in the CLI:**

```
config system settings
    set vdom-type {traffic | admin}
end
```

### Assign interfaces to a VDOM

An interface can only be assigned to one of the VDOMs. An interface cannot be moved if it is referenced in an existing configuration.

In the GUI, the interface list *Ref.* column shows if the interface is referenced in an existing configuration, and allows you to quickly access and edit those references.

**To assign an interface to a VDOM in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Select the interface that will be assigned to a VDOM and click *Edit*. **3.** Select the VDOM that the interface will be assigned to from the *Virtual Domain* list.

**4.** Click *OK*.

**To assign an interface to a VDOM using the CLI:**

```
config global
    config system interface
        edit <interface>
            set vdom <VDOM_name>
        next
    end
end
```

### Inter-VDOM routing

VDOM links allow VDOMs to communicate internally without using additional physical interfaces.

<!-- page 3707 -->

A VDOM link cannot share the same name as a VDOM.

VDOM link does not support traffic offload. If you want to use traffic offload, use NPU-VDOM-LINK. See Configuring inter-VDOM link acceleration with NP6 processors in the Hardware Acceleration guide for details.

**To configure a VDOM link in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Click *Create New > VDOM Link*. **3.** Configure the fields, including the *Name*, *Virtual Domain*, IP information, *Administrative Access*, and so on, then click *OK*.

By default, VDOM links are created as point-to-point (ppp) links. If required, the link type can be changed in the CLI. For example, when running OSPF in IPv6, a link-local address is required in order to communicate with OSPF neighbors. For a VDOM link to obtain a link-local address, its type must be set to `ethernet`.

**To configure a VDOM link in the CLI:**

```
config global
    config system vdom-link
        edit "<vdom-link-name>"
            set type {ppp | ethernet}
        next
    end
    config system interface
        edit "<vdom-link-name0>"
            set vdom "<VDOM Name>"
            set type vdom-link
        next
        edit "<vdom-link-name1>"
            set vdom "<VDOM Name>"
            set type vdom-link
        next
    end
end
```

**To delete a VDOM link in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Select a *VDOM Link* and click *Delete*.

<!-- page 3708 -->

**To delete a VDOM link in the CLI:**

```
config global
    config system vdom-link
        delete <VDOM-LINK-Name>
    end
end
```

### Allow FortiGuard services and updates to initiate from a traffic VDOM

In multi-VDOM mode, users can choose from which VDOM FortiGuard services and updates are initiated from, instead of being locked to the management VDOM. This allows deployment scenarios where the management VDOM resides in a closed management network.

When the management VDOM resides in a closed network, it does not have internet access. FortiGuard services (FortiGuard updates, web filters, DNS proxy, DDNS, and so on) must be configured in a VDOM with Internet access in order to work. Therefore, in the example above, change the FortiGuard settings to initiate from the root VDOM.

**To configure FortiGuard services on a traffic VDOM:**

**1.** Set up a traffic VDOM for FortiGuard services:

```
config global
    config system fortiguard
        set vdom "root"
    end
end
```

**2.** Ensure the traffic VDOM has the correct gateway to reach the internet:

```
config vdom
    edit root
        config router static
            edit 1
                set gateway 172.16.200.254
                set device "wan1"
            next
        end
    next
end
```

<!-- page 3709 -->
**3.** Configure the DNS servers to ensure the FortiGuard services can resolve the server name through the traffic VDOM:

```
config vdom
    edit root
        config system vdom-dns
            set vdom-dns enable
            set primary 208.91.112.53
            set secondary 208.91.112.52
        end
    next
end
```

## Configuring global profiles

Global profiles can be configured globally across multiple VDOMs, even when multi-VDOM mode is disabled. When used in multi-VDOM mode, some or all profiles may be commonly-shared across VDOMs. Global profiles are available as read-only for VDOM-level administrators and can only be edited or deleted from within the global settings. The name for any global profile must begin with *g-* for identification. Each security feature has at least one default global profile, available for all VDOMs to use.

Some security profile features, such as URL filters under web-filter, are not available for use in a global profile.

External feeds also support global profile setting by specifying the *g-* prefix. When the FortiGate is in multi-VDOM mode, a global external feed will connect to the feed through one of the management VDOM’s interfaces. A per-VDOM external feed will connect to the feed through the specific VDOM’s interfaces.

In a non-VDOM setup, a profile with a *g-* prefix is accepted and, when created, is applied in the root VDOM. If the FortiGate is changed to multi-VDOM mode, the *g-* profile will automatically be moved to the global VDOM.

The following examples demonstrate configuring and editing Web Filter global security profiles. Similarly, you can view, edit, and configure other global security profiles for Antivirus, Application Control, Intrusion Prevention, and File Filter.

**To configure a global security profile:**

**1.** Go to *Security Profile > Web Filter*. **2.** Click *Create new*. **3.** Enter any suitable name that begins with *g-* and configure the web-filter settings required. **4.** Click *OK*. This global web-filter is now available to be used in different VDOMs as required.

**To view and edit a global security profile:**

**1.** In the Global VDOM, go to *Security Profiles > Web Filter*. The names of the global web-filter security profile begins with *g-* for identification. **2.** Select the default global web-filter profile named *g-default* and click *Edit*. **3.** Under *FortiGuard Category Based Filter* select *Drug Abuse* and set the *Action* to *Block*.

<!-- page 3710 -->

**4.** Click *OK*.

## Backing up and restoring configurations in multi-VDOM mode

When a FortiGate is in multi-VDOM mode, the configuration can be backed up or restored using the GUI or the CLI. Back up and restoration permissions depend on the VDOM administrator when in multi-VDOM mode:

- A global *super_admin* can back up and restore the global configuration or the configuration of a specific VDOM.

- A VDOM administrator of one VDOM can only back up and restore the configuration of the current VDOM.

- A VDOM administrator of multiple VDOMs can back up and restore the configuration of multiple VDOMs.

**To back up the configuration using the GUI:**

**1.** Click on the user name in the upper right-hand corner of the screen and select *Configuration > Backup*. **2.** Select *VDOM* for the *Scope*. The *VDOM* dropdown menu is displayed. **3.** Select the VDOM you want to back up. **4.** Direct the backup to your *Local PC* or to a *USB Disk*. **5.** Enable *Encryption*.

This is recommended to secure your backup configurations and prevent unauthorized parties from reloading your configuration.

<!-- page 3711 -->

**6.** Enter a password, and enter it again to confirm it. This password will be required to restore the configuration. **7.** Click *OK*. **8.** When prompted, select a location on the PC or USB disk to save the configuration file. The configuration file will have a .conf extension.

**To restore the FortiGate configuration using the GUI:**

**1.** Click on the user name in the upper right-hand corner of the screen and select *Configuration > Restore*. **2.** Select *VDOM* for the *Scope*. The *VDOM* dropdown menu is displayed. **3.** Select the VDOM that you want to restore the configuration for. **4.** Identify the source of the configuration file to be restored: your *Local PC* or a *USB Disk*. The *USB Disk* option will not be available if no USB drive is inserted in the USB port. You can restore from the FortiManager using the CLI. **5.** Click *Upload*, locate the configuration file, and click *Open*.

Confirm that the configuration file you are uploading is for the same VDOM selected from the dropdown menu.

**6.** Enter the password if required. **7.** Click *OK*.

### Backing up configurations in the CLI

Configuration backups can be performed in the CLI using the `execute backup` commands. If you are backing up a VDOM configuration instead of the global configuration, first enter the commands:

```
config vdom
    edit <vdom_name>
```

Configurations can be backed up in FortiOS and YAML format.

Configuration files can be backed up to various locations depending on the command:

- `flash`: Backup the configuration file to the flash drive.

- `ftp`: Backup the configuration file to an FTP server.

- `sftp`: Backup the configuration file to a SFTP server.

- `tftp`: Backup the configuration file to a TFTP server.

- `usb`: Backup the configuration file to an external USB drive.

| **Command** | **Description** |
|---|---|
| `# execute backup config` | Back up the configuration in FortiOS format. Backup your configuration file to: • `flash` • `ftp` |
| **Command** | **Description** |
|  | • `sftp` • `tftp` • `usb` |
| `# execute backup full-` `config` | Backup the configuration, including backups of default configuration settings. Backup your configuration file to: • `ftp` • `sftp` • `tftp` • `usb` |
| `# execute backup yaml-` `config` | Backup the configuration in YAML format. Backup your configuration file to: • `ftp` • `tftp` |

<!-- page 3712 -->

**To back up the configuration in FortiOS format using the CLI:**

For FTP, note that port number and username are optional depending on the FTP site:

```
config vdom
    edit <vdom_name>
        execute backup config ftp <backup_filename> <ftp_server>[<:ftp_port>] [<user_name>]
[<password>] [<backup_password>]
```

or for TFTP:

```
config vdom
    edit <vdom_name>
        execute backup config tftp <backup_filename> <tftp_servers> [<backup_password>]
```

or for SFTP:

```
config vdom
    edit <vdom_name>
        execute backup config sftp <backup_filename> <sftp_server>[<:sftp_port>] <user> <password>
[<backup_password>]
```

or for an external USB:

```
config vdom
    edit <vdom_name>
        execute backup config usb <backup_filename> [<backup_password>]
```

**To back up the configuration in YAML format using the CLI:**

For FTP:

<!-- page 3713 -->

```
config vdom
    edit <vdom_name>
        execute backup yaml-config ftp <file_path> <ftp_server>[<:port>] [<user_name>] [<FTP
password>]
```

or for TFTP:

```
config vdom
    edit <vdom_name>
        execute backup yaml-config tftp <file_path> <tftp_server>
```

### Restoring configurations in the CLI

Restoring configurations can be performed in the CLI using the `execute restore` command. If you are restoring a VDOM configuration instead of the global configuration, first enter the commands:

```
config vdom
    edit <vdom_name>
```

When restoring a VDOM configuration, ensure that the configuration file is for the correct VDOM specified.

| **Command** | **Description** |
|---|---|
| `# execute restore config` | Restore a configuration that is in FortiOS or YAML format. Configurations can be loaded from: • `dhcp`: Load the configuration though DHCP. • `flash`: Load the configuration file from flash to firewall. • `ftp`: Load the configuration file from an FTP server. • `tftp`: Load the configuration from a TFTP server. • `usb`: Load the configuration file from an external USB disk to firewall. |

**To restore the FortiGate configuration in FortiOS or YAML format using the CLI:**

For FTP, note that port number and username are optional depending on the FTP site:

```
config vdom
    edit <vdom_name>
        execute restore config ftp <file_path> <ftp_server>[<:port>] [<user_name>] [<FTP
password>] [<password>]
```

or for TFTP:

```
config vdom
    edit <vdom_name>
        execute restore config tftp <file_name> <tftp_server> [<password>]
```

or for DHCP:

<!-- page 3714 -->

```
config vdom
    edit <vdom_name>
        execute restore config dhcp <port> [<VLAN_ID>]
```

or for flash:

```
config vdom
    edit <vdom_name>
        execute restore config flash <revision_ID>
```

or for an external USB:

```
config vdom
    edit <vdom_name>
        execute restore config usb <file_name> [<password>]
```

## Inter-VDOM routing configuration example: Internet access

This example shows how to configure a FortiGate unit to use inter-VDOM routing to route outgoing traffic from individual VDOMs to a root VDOM with Internet access. See Inter-VDOM routing on page 3706 for more information.

Two departments of a company, Accounting and Sales, are connected to one FortiGate. The company uses a single ISP to connect to the Internet. This is an example of the Internet access configuration. See Topologies on page 3698 for details.

This example assumes that the interfaces of the FortiGate have already been configured with the IP addresses depicted in the preceding diagram.

### General steps for this example

This example includes the following general steps. We recommend following the steps in the order below:

<!-- page 3715 -->

**1.** Enable multi-VDOM mode and create the VDOMs on page 3715 **2.** Assign interfaces to VDOMs on page 3716 **3.** Configure the VDOM links on page 3716 **4.** Configure inter-VDOM routing on page 3717 **5.** Configure the firewall policies on page 3718 **6.** Test the configuration on page 3720

This example demonstrates how to configure these steps first using the GUI and then, at the end of the section, using the CLI. See Configuration with the CLI on page 3720 for details.

### Enable multi-VDOM mode and create the VDOMs

Create the Accounting and Sales VDOMs.

**To enable VDOMs in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *System Operation Settings* section, enable *Virtual Domains*. **3.** Click *OK*.

On FortiGate 90 series models and lower, VDOMs can only be enabled using the CLI.

**To create the Sales and Accounting VDOMs in the GUI:**

**1.** In the *Global* VDOM, go to *System > VDOM*. **2.** Click *Create New*. **3.** In the *Virtual Domain* field, enter *Sales*.

**4.** If required, set the *NGFW Mode*. If the *NGFW Mode* is *Profile-based*, *Central SNAT* can be enabled. **5.** Click *OK* to create the VDOM. **6.** Repeat the above steps for *Accounting*.

<!-- page 3716 -->

### Assign interfaces to VDOMs

This example uses three interfaces on the FortiGate unit: port2 (AccountingLocal), port3 (SalesLocal), and port1 (WAN). Port2 and port3 interfaces each have a department’s network connected. Port1 is for all traffic to and from the Internet and uses DHCP to configure its IP address, which is common with many ISPs.

**To assign interfaces to VDOMs in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Select *port2* and click *Edit*. **3.** From the *Virtual domain* list, select *Accounting*.

**4.** Click *OK*. **5.** Repeat the preceding steps to assign *port3* to the *Sales* VDOM. **6.** Repeat the preceding steps to assign *port1* to the *root* VDOM.

### Configure the VDOM links

To complete the connection between each VDOM and the management VDOM, add the two VDOM links. One pair is the Accounting – management link and the other is the Sales – management link. Each side of these links will be assigned IP addresses since they will be handy in configuring inter-VDOM routing in the next step.

**To configure the Accounting and management VDOM link in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Select *Create New > VDOM Link*. **3.** Enter the following information:

| **Name** | AccountVlnk |
|---|---|
| **Interface 0** |  |

| **Virtual Domain** | Accounting |
|---|---|
| **IP/Netmask** | 11.11.11.2/255.255.255.252 |
| **Administrative** **Access** | HTTPS, PING, SSH |
| **Comment** | Accounting side of the VDOM link |

> **Interface 1**

| **Virtual Domain** | root |
|---|---|
| **IP/Netmask** | 11.11.11.1/255.255.255.252 |
| **Administrative** **Access** | HTTPS, PING, SSH |
| **Comment** | Management side of the VDOM link |

<!-- page 3717 -->

**4.** Click *OK*.

**To configure the Sales and management VDOM link in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Select *Create New > VDOM link*. **3.** Enter the following information:

| **Name** | SalesVlnk |
|---|---|
| **Interface 0** |  |

| **Virtual Domain** | Sales |
|---|---|
| **IP/Netmask** | 12.12.12.2/255.255.255.252 |
| **Administrative** **Access** | HTTPS, PING, SSH |
| **Comment** | Accounting side of the VDOM link |

> **Interface 1**

| **Virtual Domain** | root |
|---|---|
| **IP/Netmask** | 12.12.12.1/255.255.255.252 |
| **Administrative** **Access** | HTTPS, PING, SSH |
| **Comment** | Management side of the VDOM link |

**4.** Click *OK*.

### Configure inter-VDOM routing

A default static route can be configured on each VDOM to provide Internet access. In other words, this static route would provide inter-VDOM routing between each department VDOM and the root VDOM.

For this static route, these settings are used:

<!-- page 3718 -->

- Default Gateway: IP address of the management side of the VDOM link

- Accounting VDOM: 11.11.11.1

- Sales VDOM: 12.12.12.1

- Interface: Interface on the department VDOM side of the VDOM link

- Accounting VDOM: AccountVlnk0

- Sales VDOM: SalesVlnk0

- IP address: 0.0.0.0/0.0.0.0 (default)

**To configure the default static route to the Internet in the Accounting VDOM:**

**1.** In the *Accounting* VDOM, go to *Network > Static Routes*. **2.** Click on *Create New* and select the version you need. **3.** Enter the following information:

| **Destination** | Subnet |
|---|---|
| **IP address** | 0.0.0.0/0.0.0.0 |
| **Gateway** | 11.11.11.1 |
| **Interface** | AccountVlink0 |
| **Administrative Distance** | 10 |

**4.** Click *OK*.

**To configure the default static route to the Internet in the Sales VDOM:**

**1.** In the *Sales* VDOM, go to *Network > Static Routes*. **2.** Click on *Create New* and select the version you need. **3.** Enter the following information:

| **Destination** | Subnet |
|---|---|
| **IP address** | 0.0.0.0/0.0.0.0 |
| **Gateway** | 12.12.12.1 |
| **Interface** | SalesVlink0 |
| **Administrative Distance** | 10 |

**4.** Click *OK*.

### Configure the firewall policies

With the VDOMs, physical interfaces, VDOM links, and static routes configured, the firewall must now be configured to allow the proper traffic. Firewalls are configured per-VDOM, and firewall objects and routes must be created for each VDOM separately.

<!-- page 3719 -->

**To configure the firewall policies from AccountingLocal to Internet in the GUI:**

**1.** In the *Accounting* VDOM, go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following information:

| **Name** | Account-Local-to-Management |
|---|---|
| **Incoming Interface** | port2 |
| **Outgoing Interface** | AccountVlnk0 |
| **Source** | All |
| **Destination** | All |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | enabled |

**4.** Click *OK*. **5.** In the *root* VDOM, go to *Policy & Objects > Firewall Policy*. **6.** Click *Create New*. **7.** Enter the following information:

| **Name** | Account-VDOM-to-Internet |
|---|---|
| **Incoming Interface** | AccountVlnk1 |
| **Outgoing Interface** | port1 |
| **Source** | All |
| **Destination** | All |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | enabled |

**8.** Click *OK*.

**To configure the firewall policies from SalesLocal to Internet in the GUI:**

**1.** In the *Sales* VDOM, go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following information:

| **Name** | Sales-Local-to-Management |
|---|---|

<!-- page 3720 -->

| **Incoming Interface** | port3 |
|---|---|
| **Outgoing Interface** | SalesVlnk0 |
| **Source** | All |
| **Destination** | All |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | enabled |

**4.** Click *OK*. **5.** In the *root* VDOM, go to *Policy & Objects > Firewall Policy*. **6.** Click *Create New*. **7.** Enter the following information:

| **Name** | Sales-VDOM-to-Internet |
|---|---|
| **Incoming Interface** | SalesVlnk1 |
| **Outgoing Interface** | port1 |
| **Source** | All |
| **Destination** | All |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | enabled |

**8.** Click *OK*.

### Test the configuration

When the inter-VDOM routing has been configured, test the configuration to confirm proper operation. Testing connectivity ensures that physical networking connections, FortiGate unit interface configurations, and firewall policies are properly configured.

The easiest way to test connectivity is to use the `ping` and `traceroute` commands on hosts in the Accounting and Sales networks, respectively, to confirm the connectivity of different routes on the network. Test connectivity with hosts connected to port2 (AccountingLocal) in the Accounting VDOM to the internet and hosts connected to port3 (SalesLocal) in the Sales VDOM to the internet.

### Configuration with the CLI

The example can also be configured in the CLI.

<!-- page 3721 -->

**To configure inter-VDOM routing in the CLI:**

**1.** Enable multi-VDOM mode:

```
config system global
    set vdom-mode multi-vdom
end
```

You will be logged out of the device when VDOM mode is enabled. **2.** Create the Sales and Accounting VDOMs:

```
config vdom
    edit Accounting
    next
    edit Sales
    next
end
```

**3.** Assign interfaces to the VDOMs:

```
config global
    config system interface
        edit port2
            set vdom Accounting
        next
        edit port3
            set vdom Sales
        next
        edit port1
            set vdom root
        next
    end
end
```

**4.** Configure the Accounting and management VDOM link:

```
config global
    config system vdom-link
        edit AccountVlnk
        next
    end
    config system interface
        edit AccountVlnk0
            set vdom Accounting
            set ip 11.11.11.2 255.255.255.252
            set allowaccess https ping ssh
            set description "Accounting side of the VDOM link"
        next
        edit AccountVlnk1
            set vdom root
            set ip 11.11.11.1 255.255.255.252
            set allowaccess https ping ssh
            set description "Management side of the VDOM link"
        next
    end
end
```

<!-- page 3722 -->
**5.** Configure the Sales and management VDOM link:

```
config global
    config system vdom-link
        edit SalesVlnk
        next
    end
    config system interface
        edit SalesVlnk0
            set vdom Sales
            set ip 12.12.12.2 255.255.255.252
            set allowaccess https ping ssh
            set description "Sales side of the VDOM link"
        next
        edit SalesVlnk1
            set vdom root
            set ip 12.12.12.1 255.255.255.252
            set allowaccess https ping ssh
            set description "Management side of the VDOM link"
        next
    end
end
```

**6.** Configure the default static route to the Internet in the Accounting VDOM:

```
config vdom
    edit Accounting
    config router static
        edit 1
            set gateway 11.11.11.1
            set device "AccountVlnk0"
        next
    end
end
```

**7.** Configure the default statis route to the Internet in the Sales VDOM:

```
config vdom
    edit Sales
    config router static
        edit 1
            set gateway 12.12.12.1
            set device "SalesVlnk0"
        next
    end
end
```

**8.** Configure the firewall policies from AccountingLocal to the Internet:

<!-- page 3723 -->

```
config vdom
    edit Accounting
        config firewall policy
            edit 1
                set name "Accounting-Local-to-Management"
                set srcintf port2
                set dstintf AccountVlnk0
                set srcaddr all
                set dstaddr all
                set action accept
                set schedule always
                set service ALL
                set nat enable
            next
        end
    next
    edit root
        config firewall policy
            edit 2
                set name "Accounting-VDOM-to-Internet"
                set srcintf AccountVlnk1
                set dstintf port1
                set srcaddr all
                set dstaddr all
                set action accept
                set schedule always
                set service ALL
                set nat enable
            next
        end
    next
end
```

**9.** Configure the firewall policies from SalesLocal to the Internet:

```
config vdom
    edit Sales
        config firewall policy
            edit 3
                set name "Sales-local-to-Management"
                set srcintf port3
                set dstintf SalesVlnk0
                set srcaddr all
                set dstaddr all
                set action accept
                set schedule always
                set service ALL
                set nat enable
            next
        end
    next
    edit root
        config firewall policy
            edit 4
                set name "Sales-VDOM-to-Internet"
                set srcintf SalesVlnk1
                set dstintf port1
                set srcaddr all
                set dstaddr all
                set action accept
                set schedule always
                set service ALL
                set nat enable
            next
        end
    next
end
```

<!-- page 3724 -->
## Inter-VDOM routing configuration example: Partial-mesh VDOMs

This example shows how to configure a FortiGate unit to use inter-VDOM routing to route traffic between an internal network and FTP server that are each behind separate VDOMs. See Inter-VDOM routing on page 3706 for more information.

The following example shows how to configure per-VDOM settings, such as operation mode, routing, and firewall policies, in a network that includes the following VDOMs:

- VDOM-A: allows the internal network to access the Internet.

- VDOM-B: allows external connections to an FTP server.

- root: the management VDOM.

You can use VDOMs in either NAT or transparent mode on the same FortiGate. By default, VDOMs operate in NAT mode. In this example, both VDOM-A and VDOM-B use NAT mode. An inter-VDOM link is created and inter-VDOM routes configured to allow users on the internal network to access the FTP server.

<!-- page 3725 -->

This is an example of the partial-mesh VDOMs configuration since only VDOM-A is connected to VDOM-B but neither of those VDOMs are connected to the root VDOM. See Topologies on page 3698 for details.

This example assumes that the interfaces of the FortiGate have already been configured with the IP addresses depicted in the preceding diagram.

### General steps for this example

This configuration requires the following general steps:

**1.** Enable Multi-VDOM mode and create the VDOMs on page 3725 **2.** Assign interfaces to VDOMs on page 3726 **3.** Configure VDOM-A on page 3726 **4.** Configure VDOM-B on page 3728 **5.** Configure the VDOM link on page 3729 **6.** Configure inter-VDOM routing on page 3730 **7.** Configure firewall policies using the VDOM link on page 3731

This example demonstrates how to configure these steps first using the GUI and then, at the end of the section, using the CLI. See Configuration with the CLI on page 3732 for details.

### Enable Multi-VDOM mode and create the VDOMs

Multi-VDOM mode can be enabled in the GUI or CLI. Enabling it does not require a reboot, but does log you out of the device. The current configuration is assigned to the root VDOM.

On FortiGate 90 series models and lower, VDOMs can only be enabled using the CLI.

**To enable multi-VDOM mode in the GUI:**

**1.** On the FortiGate, go to *System > Settings*. **2.** In the *System Operation Settings* section, enable *Virtual Domains*. **3.** Click *OK*.

**To create the VDOMs in the GUI:**

**1.** In the *Global* VDOM, go to *System > VDOM*. Click *Create New*. **2.** In the *Virtual Domain* field, enter *VDOM-A*.

<!-- page 3726 -->

**3.** If required, set the *NGFW Mode*. If the *NGFW Mode* is *Profile-based*, *Central SNAT* can be enabled. **4.** Click *OK* to create the VDOM. **5.** Repeat the above steps for *VDOM-B*.

### Assign interfaces to VDOMs

This example uses three interfaces on the FortiGate unit: port1 (internal network), port2 (FTP server), wan1 (WAN link for VDOM-A), and wan2 (WAN link for VDOM-B). The port1 and port2 interfaces are connected to the internal network and FTP server, respectively. The wan1 and wan2 interfaces are static assigned with IP addresses and default gateways provided by the ISPs for those WAN links.

**To assign interfaces to VDOMs in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Select *port1* and click *Edit*. **3.** From the *Virtual domain* list, select *VDOM-A*.

**4.** Click *OK*. **5.** Repeat the preceding steps to assign *port2* to *VDOM-B*. **6.** Repeat the preceding steps to assign *wan1* to *VDOM-A*. **7.** Repeat the preceding steps to assign *wan2* to *VDOM-B*.

### Configure VDOM-A

VDOM-A allows connections from devices on the internal network to the Internet. WAN1 and port1 are assigned to this VDOM.

The per-VDOM configuration for VDOM-A includes the following:

<!-- page 3727 -->

- A firewall address for the internal network

- A static route to the ISP gateway

- A firewall policy allowing the internal network to access the Internet

All procedures in this section require you to connect to VDOM-A, either using a global or per-VDOM administrator account.

**To add the firewall addresses in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Enter the following information:

| **Name** | internal-network |
|---|---|
| **Type** | Subnet |
| **IP/Netmask** | 192.168.10.0/255.255.255.0 |
| **Interface** | port1 |

**4.** Click *OK*.

**To add a default route in the GUI:**

**1.** Go to *Network > Static Routes* and create a new route. **2.** Enter the following information:

| **Destination** | Subnet |
|---|---|
| **IP address** | 0.0.0.0/0.0.0.0 |
| **Gateway** | 172.20.201.254 |
| **Interface** | wan1 |
| **Administrative Distance** | 10 |

**3.** Click *OK*.

**To add the firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following information:

| **Name** | VDOM-A-Internet |
|---|---|
| **Incoming Interface** | port1 |
| **Outgoing Interface** | wan1 |
| **Source** | internal-network |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | enabled |

<!-- page 3728 -->

**4.** Click *OK*.

### Configure VDOM-B

VDOM-B allows external connections to reach an internal FTP server. WAN2 and port2 are assigned to this VDOM.

The per-VDOM configuration for VDOM-B includes the following:

- A firewall address for the FTP server

- A virtual IP address for the FTP server

- A static route to the ISP gateway

- A firewall policy allowing external traffic to reach the FTP server

The procedures described above require you to connect to VDOM-B, either using a global or per-VDOM administrator account.

**To add the firewall addresses in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Enter the following information:

| **Name** | FTP-server |
|---|---|
| **Type** | Subnet |
| **IP/Netmask** | 192.168.20.10/255.255.255.255 |
| **Interface** | port2 |

**4.** Click *OK*.

**To add the virtual IP address in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs* and navigate to the *Virtual IP* tab. **2.** Click *Create new*. **3.** Enter the following information:

| **Name** | FTP-server-VIP |
|---|---|
| **Interface** | wan2 |
| **External IP address/range** | 172.20.10.2 |
| **Map To** | 192.168.20.10 |

<!-- page 3729 -->

**4.** Click *OK*.

**To add a default route in the GUI:**

**1.** Go to *Network > Static Routes* and create a new route. **2.** Enter the following information:

| **Destination** | Subnet |
|---|---|
| **IP address** | 0.0.0.0/0.0.0.0 |
| **Gateway** | 172.20.201.254 |
| **Interface** | wan2 |
| **Administrative Distance** | 10 |

**3.** Click *OK*.

**To add the firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following information:

| **Name** | Access-server |
|---|---|
| **Incoming Interface** | wan2 |
| **Outgoing Interface** | port2 |
| **Source** | all |
| **Destination** | FTP-server-VIP |
| **Schedule** | always |
| **Service** | FTP |
| **Action** | ACCEPT |
| **NAT** | enabled |

**4.** Click *OK*.

### Configure the VDOM link

The VDOM link allows connections from VDOM-A to VDOM-B. The VDOM link interface configured in this step will be used for inter-VDOM routing.

This step requires you to connect to the global VDOM using a global administrator account.

<!-- page 3730 -->

**To add the VDOM link in the GUI:**

**1.** In the *Global* VDOM, go to *Network > Interfaces*. **2.** Create *New > VDOM link*. **3.** Enter the following information:

| **Name** | VDOM-link |
|---|---|
| **Interface 0** |  |

| **Virtual Domain** | VDOM-A |
|---|---|
| **IP/Netmask** | 11.11.11.1/255.255.255.252 |

> I**nterface 1**

| **Virtual Domain** | VDOM-B |
|---|---|
| **IP/Netmask** | 11.11.11.2/255.255.255.252 |

**4.** Click *OK*.

### Configure inter-VDOM routing

Inter-VDOM routing allows users on the internal network to route traffic to the FTP server through the FortiGate.

The configuration of inter-VDOM routing includes the following:

- Firewall addresses for the FTP server on VDOM-A and for the internal network on VDOM-B

- Inter-VDOM routing using static routes for the FTP server on VDOM-A and for the internal network on VDOM-B

- Policies allowing traffic using the VDOM link

The procedures described above require you to connect to both VDOM-A and VDOM-B, either using a global or per-VDOM administrator account.

**To add the firewall address on VDOM-A in the GUI:**

**1.** In the *VDOM-A* VDOM, go to *Policy & Objects > Addresses* and select Address. **2.** Click *Create new*. **3.** Enter the following information:

| **Name** | FTP-server |
|---|---|
| **Type** | Subnet |
| **IP/Netmask** | 192.168.20.10/32 |
| **Interface** | VDOM-link2 |
| **Static route configuration** | enabled |

**4.** Click *OK*.

<!-- page 3731 -->

**To add the static route on VDOM-A in the GUI:**

**1.** Connect to *VDOM-A*. **2.** Go to *Network > Static Routes* and create a new route. **3.** Enter the following information:

| **Destination** | Named Address |
|---|---|
| **Named Address** | FTP-server |
| **Gateway** | 11.11.11.2 |
| **Interface** | VDOM-link0 |

**4.** Click *OK*.

**To add the firewall address on VDOM-B in the GUI:**

**1.** In the *VDOM-B* VDOM, go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Enter the following information:

| **Name** | internal-network |
|---|---|
| **Type** | Subnet |
| **IP/Netmask** | 192.168.10.0/24 |
| **Interface** | VDOM-link1 |
| **Static route configuration** | enabled |

**4.** Click *OK*.

**To add the static route on VDOM-B in the GUI:**

**1.** In the *VDOM-B* VDOM, go to *Network > Static Routes* and create a new route. **2.** Enter the following information:

| **Destination** | Named Address |
|---|---|
| **Named Address** | internal-network |
| **Gateway** | 11.11.11.1 |
| **Interface** | VDOM-link1 |

**3.** Click *OK*.

### Configure firewall policies using the VDOM link

Firewall policies using the VDOM link allows users on the internal network to access the FTP server through the FortiGate.

Configuring policies allowing traffic using the VDOM link require you to connect to both VDOM-A and VDOM-B, respectively, either using a global or per-VDOM administrator account.

<!-- page 3732 -->

**To add the firewall policy on VDOM-A in the GUI:**

**1.** In the *VDOM-A* VDOM, go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following information:

| **Name** | Access-FTP-server |
|---|---|
| **Incoming Interface** | port1 |
| **Outgoing Interface** | VDOM-link0 |
| **Source** | internal-network |
| **Destination** | FTP-server |
| **Schedule** | always |
| **Service** | FTP |
| **Action** | ACCEPT |
| **NAT** | disabled |

**4.** Click *OK*.

**To add the firewall policy on VDOM-B in the GUI:**

**1.** In the *VDOM-B* VDOM, go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following information:

| **Name** | Internal-server-access |
|---|---|
| **Incoming Interface** | VDOM-link1 |
| **Outgoing Interface** | port2 |
| **Source** | internal-network |
| **Destination** | FTP-server |
| **Schedule** | always |
| **Service** | FTP |
| **Action** | ACCEPT |
| **NAT** | disabled |

**4.** Click *OK*.

### Configuration with the CLI

The example can also be configured in the CLI.

<!-- page 3733 -->

**To configure the two VDOMs:**

**1.** Enable multi-VDOM mode:

```
config system global
    set vdom-mode multi-vdom
end
```

You will be logged out of the device when VDOM mode is enabled. **2.** Create the VDOMs:

```
config vdom
    edit VDOM-A
    next
    edit VDOM-B
    next
end
```

**3.** Assign interfaces to the VDOMs:

```
config global
    config system interface
        edit port1
            set vdom VDOM-A
        next
        edit port2
            set vdom VDOM-B
        next
        edit wan1
            set vdom VDOM-A
        next
        edit wan2
            set vdom VDOM-B
        next
    end
end
```

**4.** Add the firewall addresses to VDOM-A:

```
config vdom
    edit VDOM-A
        config firewall address
            edit internal-network
                set associated-interface port1
                set subnet 192.168.10.0 255.255.255.0
            next
        end
    next
end
```

**5.** Add a default route to VDOM-A:

<!-- page 3734 -->

```
config vdom
    edit VDOM-A
        config router static
            edit 0
                set gateway 172.20.201.254
                set device wan1
            next
        end
    next
end
```

**6.** Add the firewall policy to VDOM-A:

```
config vdom
    edit VDOM-A
        config firewall policy
            edit 1
                set name "VDOM-A-Internet"
                set srcintf "port1"
                set dstintf "wan1"
                set srcaddr "internal-network"
                set dstaddr "all"
                set action accept
                set schedule "always"
                set service "ALL"
                set nat enable
            next
        end
    next
end
```

**7.** Add the firewall addresses to VDOM-B:

```
config vdom
    edit VDOM-B
        config firewall address
            edit FTP-server
                set associated-interface port2
                set subnet 192.168.20.10 255.255.255.255
            next
        end
    next
end
```

**8.** Add the virtual IP address to VDOM-B:

```
config vdom
    edit VDOM-B
        config firewall vip
            edit FTP-server-VIP
                set extip 172.20.10.2
                set extintf wan2
                set mappedip 192.168.20.10
            next
        end
    next
end
```

<!-- page 3735 -->
**9.** Add a default route to VDOM-B:

```
config vdom
    edit VDOM-B
        config router static
            edit 0
                set gateway 172.20.10.254
                set device wan2
            next
        end
    next
end
```

**10.** Add the firewall policy to VDOM-B:

```
config vdom
    edit VDOM-B
        config firewall policy
            edit 1
                set name "Access-server"
                set srcintf "wan2"
                set dstintf "port2"
                set srcaddr "all"
                set dstaddr "FTP-server-VIP"
                set action accept
                set schedule "always"
                set service "FTP"
                set nat enable
            next
        end
    next
end
```

**To configure the VDOM link:**

**1.** Configure the VDOM link:

```
config global
    config system vdom-link
        edit "VDOM-link"
        next
    end
    config system interface
        edit VDOM-link0
            set vdom VDOM-A
            set ip 11.11.11.1 255.255.255.252
            set allowaccess https ping ssh
            set description "VDOM-A side of the VDOM link"
        next
        edit VDOM-link1
            set vdom VDOM-B
            set ip 11.11.11.2 255.255.255.252
            set allowaccess https ping ssh
            set description "VDOM-A side of the VDOM link"
        next
    end
end
```

<!-- page 3736 -->
**2.** Configure the firewall addresses on VDOM-A:

```
config vdom
    edit VDOM-A
        config firewall address
            edit "FTP-server"
                set associated-interface "VDOM-link0"
                set allow-routing enable
                set subnet 192.168.20.10 255.255.255.255
            next
        end
    next
end
```

**3.** Add the firewall policy to VDOM-B:

```
config vdom
    edit VDOM-B
        config firewall policy
            edit 1
                set name "Access-server"
                set srcintf "wan2"
                set dstintf "port2"
                set srcaddr "all"
                set dstaddr "FTP-server-VIP"
                set action accept
                set schedule "always"
                set service "FTP"
                set nat enable
            next
        end
    next
end
```

**4.** Add the static route on VDOM-A:

```
config vdom
    edit VDOM-A
        config router static
            edit 0
                set device VDOM-link0
                set dstaddr FTP-server
                set gateway 11.11.11.2
            next
        end
    next
end
```

<!-- page 3737 -->
**5.** Configure the firewall addresses on VDOM-B:

```
config vdom
    edit VDOM-B
        config firewall address
            edit internal-network
                set associated-interface VDOM-link1
                set allow-routing enable
                set subnet 192.168.10.0 255.255.255.0
            next
        end
    next
end
```

**6.** Add the static route on VDOM-B:

```
config vdom
    edit VDOM-B
        config router static
            edit 0
                set device VDOM-link1
                set dstaddr internal-network
                set gateway 11.11.11.1
            next
        end
    next
end
```

**7.** Add the security policy on VDOM-A:

```
config vdom
    edit VDOM-A
        config firewall policy
            edit 0
                set name Access-FTP-server
                set srcintf port1
                set dstintf VDOM-link0
                set srcaddr internal-network
                set dstaddr FTP-server
                set action accept
                set schedule always
                set service FTP
            next
        end
    next
end
```

<!-- page 3738 -->
**8.** Add the firewall policy on VDOM-B:

```
config vdom
    edit VDOM-B
        config firewall policy
            edit 0
                set name Internal-server-access
                set srcintf VDOM-link1
                set dstintf port2
                set srcaddr internal-network
                set dstaddr FTP-server
                set action accept
                set schedule always
                set service FTP
            next
        end
    next
end
```
