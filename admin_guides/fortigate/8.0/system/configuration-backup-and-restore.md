---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Configuration backup and restore"
pages: [4555, 4568]
---

# Configuration backup and restore

<!-- page 4555 -->

Once you successfully configure the FortiGate, it is extremely important that you back up the configuration. In some cases, you may need to reset the FortiGate to factory defaults or perform a firmware upload, which will erase the existing configuration. In these instances, the configuration on the device must be recreated unless a backup can be used to restore it.

You can use the GUI or CLI to back up and restore FortiOS configuration files. Configuration files can be exported in FortiOS or YAML format and can be protected using one of three methods:

- **Encrypted**: Encrypts the entire configuration file using a user-provided password.

- **Secrypt**: Encrypts only sensitive information using a user-provided password while leaving the remainder of the configuration in plaintext.

- **Obfuscated**: Masks all secrets and passwords. Obfuscated configuration files cannot be restored and are intended for sharing with Fortinet Support or trusted third parties.

This topic includes the following information:

- Backing up and restoring configurations in the GUI on page 4556

- Backing up and restoring configurations in the CLI on page 4559

- Configuration revision on page 4562

- Restore factory defaults on page 4564

- Secure file copy on page 4565

<!-- page 4556 -->

Administrators can back up a configuration file when using an admin profile with access permissions for *System* set to *Read/Write*. Therefore, administrators using admin profiles with access permissions for *System* set to *Read* cannot back up a config file from the FortiGate or through SCP. For more granular control, set *System* permissions to *Custom*. In this mode:

- *Administrator Users* controls whether configuration files can be backed up using the GUI.

- *Configuration* controls whether configuration files can be backed up using the CLI.

## Backing up and restoring configurations in the GUI

### Backing up the configuration

Configurations can be backed up using the GUI to your PC or a USB disk.

| **Field** | **Description** |
|---|---|
| Scope | Available when the FortiGate is operating in multi-VDOM mode and the administrator is logged in as a global administrator. |
| Security option | Select how secrets are protected in the exported file. • *Encrypt sensitive information only* (`secrypt`): Passwords, certificates, etc. will be encrypted with the password of your choosing. Configuration can be restored with the same password. • *Encrypt entire configuration file* (`encrypted`): The entire configuration file will be encrypted with the password of your choosing. Configuration can be restored with the same password. • *Mask sensitive information* (`obfuscated`): All passwords, certificates, etc. will be permanently masked. This resulting configuration file cannot be applied to a device but can be safely shared with Fortinet support and/or other trusted parties. |
| **Field** | **Description** |
| Password | Required when using *Encrypted* or *Secrypt* protection modes. |
| Confirm password | Reenter the password. |
| Backup to | You can choose where to save the configuration backup file. • *Local PC*: Save the configuration file to your PC. • *USB Disk*: Save the configuration file to an external USB disk. This option is only available when there is a USB drive inserted in the USB port. You can also back up to FortiManager using the CLI. |
| File format | The configuration file can be saved in FortiOS or YAML format. |

<!-- page 4557 -->

**To back up the configuration using the GUI:**

**1.** Click on the admin user name in the upper right-hand corner of the screen and select *Configuration >* *Backup*. **2.** If VDOMs are enabled, indicate whether the scope of the backup is the entire FortiGate configuration (*Global*) or only a specific VDOM configuration (*VDOM*). If backing up a VDOM configuration, select the VDOM name from the list. **3.** Select the *Security option*: *Encrypt sensitive information only*, *Encrypt entire configuration file*, or *Mask* *sensitive information*. **4.** Enter a password, and enter it again to confirm it. This password will be required to restore the configuration. This option is not available if *Security option* is *Mask sensitive information*. **5.** Select the backup destination. The *USB Disk* option will not be available if no USB drive is inserted in the USB port. You can also backup to the FortiManager using the CLI. **6.** Select the file format: *FortiOS* or *YAML*. **7.** Click *OK*. **8.** When prompted, select a location on the PC or USB disk to save the configuration file. The configuration file will have a .conf or .yaml extension.

The configuration is also backup up when upgrade the device firmware. See Upgrading individual devices on page 4212.

<!-- page 4558 -->

The following is an example of some of a FortiOS formatted configuration file with password masking enabled:

```
config system admin
    edit "admin"
        set vdom "root"
        set old-password FortinetPasswordMask
        set accprofile "super_admin"
        set gui-dashboard-id 1
        set password FortinetPasswordMask
    next
end
config certificate local
    edit "Fortinet_CA_SSL"
        set password FortinetPasswordMask
        set private-key FortinetPasswordMask
    next
end
config vpn ipsec phase1-interface
    edit "vpn-1"
        set interface "port1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set wizard-type static-fortigate
        set remote-gw 172.16.200.55
        set psksecret FortinetPasswordMask
    next
end
config wireless-controller vap
    edit "ssid-1"
        set passphrase FortinetPasswordMask
        set schedule "always"
    next
end
```

### Restoring the configuration

Configurations can be restored using the GUI to your PC or a USB disk.

**To restore the FortiGate configuration using the GUI:**

**1.** Click on the admin user name in the upper right-hand corner of the screen and select *Configuration >* *Restore*. **2.** If VDOMs are enabled, indicate whether the scope of the restoration is the entire FortiGate configuration (*Global*) or only a specific VDOM configuration (*VDOM*). If restoring a VDOM configuration, select the VDOM name from the list. **3.** Select the source of the configuration file to be restored: *Local PC* or *USB Disk*.

<!-- page 4559 -->

The *USB Disk* option will not be available if no USB drive is inserted in the USB port. You can also restore from the FortiManager using the CLI. **4.** Click *Upload File*, locate the configuration file, and click *Open*. **5.** Enter the password if required.

**6.** Click *OK*. **7.** Click *OK* to confirm the restoration. Restoring a global system configuration will cause the device to reboot.

Restoring a configuration that has masked secrets will lose all password data. It is not recommended.

## Backing up and restoring configurations in the CLI

### Backing up the configuration

**To backup the configuration to a server or USB in the CLI:**

```
execute export config {standard | full | yaml} {encrypted | obfuscated | secrypt} {ftp | scp |
sftp | tftp | usb} <filename> <server>[:port] [<user>] [<passwd>] [<password>]
```

| **Parameter** | **Description** |
|---|---|
| `{standard \| full \| yaml}` | The scope and format of the configuration to export. |
| `{encrypted \| obfuscated \|` `secrypt}` | How secrets are protected in the exported file. |
| `{ftp \| scp \| sftp \| tftp \|` `usb}` | The transfer protocol for the destination server or disk. SCP support must be enabled on the FortiGate. See Secure file copy on page 4565. |
| **Parameter** | **Description** |
| `<filename>` | The file name or path on the destination server or disk. |
| `<server>[:port]` | The server address (IPv4, IPv6, or FQDN) and port (ftp, scp, and sftp only). Use square brackets when specifying a port with an IPv6 address or IPv6- resolving FQDN. |
| `[<user>]` | Server user name (ftp, scp, and sftp only). |
| `[<passwd>]` | Server password (ftp, scp, and sftp only). |
| `[<password>]` | Password to protect the backup content. Required for `encrypted` and `secrypt`, optional for `obfuscated`. |

<!-- page 4560 -->

See execute export in the FortiOS CLI Reference for more details.

**To backup the configuration to flash, a management station, or for USB mode in the CLI:**

```
execute backup config flash [<comment>]
execute backup {config | obfuscated-config} management-station [<comment>]
execute backup {config | full-config} usb-mode [<password>]
```

| **Parameter** | **Description** |
|---|---|
| `{config \| full-config \|` `obfuscated-config}` | The scope and format of the configuration to export. |
| `[<comment>]` | How secrets are protected in the exported file. |
| `[<password>]` | Password to protect the backup content. |

See execute backup in the FortiOS CLI Reference for more details.

### Examples

In these examples, the FortiGate is connected to a TFTP server at 172.16.200.55.

**To export a full configuration encrypted with a user password:**

Exports a full configuration, including default settings, with the entire file encrypted. The file can only be restored if the password is known.

```
# execute export config full encrypted tftp FGT.conf 172.16.200.55 <secure password>
Please wait...
Connect to tftp server 172.16.200.55 ...
#
Send config file to tftp server OK.
```

<!-- page 4561 -->
**To export a standard configuration with only secrets encrypted:**

Exports a standard configuration where only the secrets are encrypted with the user-provided password. The rest of the configuration remains in plaintext.

```
# execute export config standard secrypt tftp secrypt.conf 172.16.200.55 <secure password>
Please wait...
Connect to tftp server 172.16.200.55 ...
#
Send config file to tftp server OK.
```

**To export a full configuration with secrets obfuscated:**

Exports a full configuration with all secrets masked. This format cannot be restored and is intended for sharing with Fortinet support or trusted third parties.

```
# execute export config full obfuscated tftp Fortigate.conf 172.16.200.55
Please wait...
Connect to tftp server 172.16.200.55 ...
#
Send config file to tftp server OK.
```

### Restoring the configuration

**To restore the configuration in the CLI:**

```
execute restore config dhcp <port> [<vlanid>]
execute restore config {ftp | scp} <filename> <server>[:port] [<user>] [<passwd>] [<password>]
execute restore config tftp <filename> <server> [<password>]
execute restore config flash <revision>
execute restore config management-station {normal | script | template} <revision>
execute restore config usb <filename> [<password>]
execute restore config usb-mode [<password>]
```

| **Option** | **Description** |
|---|---|
| `dhcp` | Load configuration file via DHCP. |
| `ftp` | Load the configuration file from an FTP server. |
| `scp` | Load the configuration file from an SCP server. |
| `tftp` | Load the configuration file from a TFTP server. |
| **Option** | **Description** |
| `flash` | Load the configuration file from flash. |
| `management-station` | Load the configuration from a management station. |
| `usb` | Load the configuration file from an external USB disk. |
| `usb-mode` | Load the configuration file from an external USB disk and reboot. |

<!-- page 4562 -->

See execute restore in the FortiOS CLI Reference for more details.

### Troubleshooting

When restoring a configuration, errors may occur, but the solutions are usually straightforward.

| **Error message** | **Reason and Solution** |
|---|---|
| Configuration file error | This error occurs when attempting to upload a configuration file that is incompatible with the device. This may be due to the configuration file being for a different model or being saved from a different version of firmware. **Solution**: Upload a configuration file that is for the correct model of FortiGate device and the correct version of the firmware. |
| Invalid password | When the configuration file is saved, it can be protected by a password. The password entered during the upload process is not matching the one associated with the configuration file. **Solution**: Use the correct password if the file is password protected. |

## Configuration revision

Multiple versions of configuration files can be managed on a configured central management server or on FortiGate models with a disk. Typically, configuration backup to local hard drive is not available on lower-end models.

### Central management server

The central management server can either be a FortiManager unit or FortiGate Cloud.

If central management is not configured on your FortiGate, a message appears instructing you to either enable central management, or obtain a valid license.

**To enable central management from the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Central Management* card. **2.** Set the *Status* to *Enabled* and select a *Type*. **3.** Click *OK*.

<!-- page 4563 -->

**To enable central management from the CLI:**

```
config system central-management
    set type {fortimanager | fortiguard}
    set mode backup
    set fmg <IP address>
end
```

**To backup to the management server:**

```
# execute backup config management-station [<comment>]
```

**To view a backed up revision:**

```
# execute restore config management-station normal 0
```

**To restore a backed up revision:**

```
# execute restore config management-station normal <revision ID>
```

### Backing up to a local disk

Only FortiGate models with a local disk support configuration revisions. On devices without a disk, configuration revisions cannot be stored locally, and revision management features are unavailable.

When revision control is enabled and backups created, a list of saved revisions of those backed-up configurations appears.

Configuration backup occurs by default when the firmware upgrades and when administrators log out of FortiGate. You can disable configuration backup when administrators log out, if desired.

**To disable configuration backup when logging out in the GUI:**

**1.** Go to *System > Settings*, and select the *General* tab. **2.** Disable *Create a configuration revision on logout*. **3.** Click *Apply*.

**To disable configuration backup when logging out in the CLI:**

```
config system global
    set revision-backup-on-logout disable
end
```

**To manually force backup:**

```
# execute backup config flash [<comment>]
```

<!-- page 4564 -->
**To view a list of revisions backed up to the disk from the GUI:**

On the upper right-hand corner of the GUI, click the user name and select *Configuration > Revisions*.

**To view a list of revisions backed up to the disk from the CLI:**

```
# execute revision list config
```

**To restore a configuration from the CLI:**

```
# execute restore config flash <revision ID>
```

On FortiGate devices without a disk:

- The *Configuration > Revisions* page is not available.

- Automatic revision creation on logout is not available.

- The following CLI commands are unavailable:

```
# execute backup config flash
# execute restore config flash
# execute revision delete
# execute revision list config
# execute upload config
```

## Restore factory defaults

There may be a need to reset the FortiGate to its original defaults; for example, to begin with a fresh configuration. There are multiple options when restoring factory defaults. Optionally, on VM devices, add `keepvmlicense` to not reset the license when doing a factory reset.

| **Command** | **Description** |
|---|---|
| `execute factoryreset` `[<keepvmlicense>]` | Reset the device to factory default configuration. The firmware version and antivirus and IPS attack definitions are not changed. |
| `execute factoryreset2` `[<keepvmlicense>]` | Reset to factory default configuration without losing management access to the FortiGate. Interface and VDOM configurations, as well as the firmware version and antivirus and IPS attack definitions, are not changed. |
| `execute factoryreset-for-` `central-management` `[<keepvmlicense>]` | Reset to factory default configuration except for central management serial number or FortiManager settings. |
| `execute factoryreset-` `shutdown` `[<keepvmlicense>]` | Reset the device to factory default configuration and shutdown. |

<!-- page 4565 -->

## Secure file copy

Secure Copy Protocol (SCP) can be used to transfer configuration files, firmware images, certificates, and license files. SCP provides a secure alternative to FTP and TFTP for file transfers between the FortiGate and a remote server.

**To enable SCP support on the FortiGate:**

```
config system global
    set admin-scp enable
end
config system interface
    edit <interface>
        append allowaccess ssh
    next
end
```

### Backup and restore examples

**To export a standard configuration encrypted with a user password:**

```
# execute export config standard scp encrypted Fortigate.conf 172.16.200.65 root scppass
sys@qa123456
Please wait...
Elapsed time: 0.797648100 seconds
Send config file to scp server via vdom root OK.
```

**To restore an encrypted configuration:**

```
# execute restore config scp Fortigate.conf 172.16.200.65 root scppass sys@qa123456
This operation will overwrite the current setting and could possibly reboot the system!
Do you want to continue? (y/n)y
Elapsed time: 0.628775620 seconds
File check OK.
FortiGate-101F (Interim)#
System is rebooting...
The system is going down NOW !!
```

### Restore a firmware image using SCP

```
execute restore image scp <filename> <scp server>[:scp port] <user> <SCP password>
```

<!-- page 4566 -->
For example, to downgrade from version 8.0.0 to 7.6.3:

```
# execute restore
                   image
                          scp
                               FGT_101F-v7.6.3.F-build3510-FORTINET.out 172.16.200.55 root
sys@qa123456
This operation will replace the current firmware version and reboot the system!
Do you want to continue? (y/n)y
Elapsed time: 4.579736944 seconds
Verifying the signature of the firmware image.
Image verification OK!
Warning: Installing image v7.6.3 from v8.0.0 is not a recommended upgrade path. Continuing with
the upgrade may result in loss of configuration. Do you want to proceed?
Do you want to continue? (y/n)y
Warning: Downgrading to an image with Feature maturity notation.
Image file uploaded is marked as a Feature image, are you sure you want to downgrade?
Do you want to continue? (y/n)y
Please confirm again. Are you sure you want to downgrade using uploaded file?
Do you want to continue? (y/n)y
This operation will downgrade the current firmware version.
Do you want to continue? (y/n)y
Upgrade report is saved successfully.
Firmware downgrade in progress ...
Done.
The system is going down NOW !!
```

Restoring a firmware image replaces the current firmware version and reboots the FortiGate.

### Import and export a certificate using SCP

```
execute vpn certificate local import scp <scp server>[:scp port] <user> <SCP password> <filename>
<type> [password]
execute vpn certificate local export scp <name> <type> <filename> <scp server>[:scp port] <user>
<SCP password>
```

| **Options** |  |
|---|---|
| `<name>` | Local certificate name. |
| `<type>` | Certificate file type ('cer'\|'p12'\|'csr'). |
| `<filename>` | File name on the SCP server. |
| `<scp server>[:scp port]` | SCP server address (IPv4, [IPv6], or FQDN - port optional). |
| **Options** |  |
|  | Use square brackets when specifying a port with an IPv6 address or IPv6- resolving FQDN. |
| `<user>` | SCP username. |
| `<SCP password>` | SCP password. |
| `[password]` | Password for PKCS12 file. |

<!-- page 4567 -->

For example:

```
# execute vpn certificate local import scp 10.1.100.41 oliver test123
/usr/local/share/backup/FGT182-subca-san.p12 p12 123456
Elapsed time: 0.555388134 seconds
Done.
# execute vpn certificate local export scp FGT182-subca-san p12 /usr/local/share/backup/FGT182-
subca-san.p12 10.1.100.41 oliver test123
Elapsed time: 0.788176176 seconds
Done.
```

### Upload a license using SCP

```
execute restore manual-license scp <filename> <scp server>[:scp port] <user> <SCP password>
```

| **Option** | **Description** |
|---|---|
| `<filename>` | Configure file name(path) on the remote SCP server. |
| `<scp server>[:scp port]` | SCP server address (IPv4, [IPv6], or FQDN - port optional). Use square brackets when specifying a port with an IPv6 address or IPv6- resolving FQDN. |
| `<user>` | SCP username. |
| `<SCP password>` | SCP password. |

For example:

```
# execute restore
                   manual-license
                                   scp
                                        FG101FTK20000146Off-NetworkLicenseFile.lic 172.16.200.55
root sys@qa123456
Elapsed time: 0.540073900 seconds
FortiGate Manual License is updated
```

<!-- page 4568 -->
