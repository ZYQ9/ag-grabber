---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Dashboard"
title: "System Information widget"
pages: [69, 83]
---

# System Information widget

<!-- page 69 -->

The information displayed in the *System Information* widget is dependent on the FortiManager model and device settings. The following information is available on this widget:

| **Host Name** | The identifying name assigned to this FortiManager unit. Click the edit host name button to change the host name. For more information, see Changing the host name on page 70. |
|---|---|
| **Serial Number** | The serial number of the FortiManager unit. The serial number is unique to the FortiManager unit and does not change with firmware upgrades. The serial number is used for identification when connecting to the FortiGuard server. |
| **Platform Type** | Displays the FortiManager platform type, for example *FMGVM64* (virtual machine). |
| **HA Status** | Displays if FortiManager unit is in High Availability mode and whether it is the Primary or Secondary unit in the HA cluster. For more information see High Availability on page 1371. |
| **System Time** | The current time on the FortiManager internal clock. Click the edit system time button to change system time settings. For more information, see Configuring the system time on page 71. |
| **Firmware Version** | The version number and build number of the firmware installed on the FortiManager unit. You can access the latest firmware version available on FortiGuard from FortiManager. Alternately you can manually download the latest firmware from the Customer Service & Support website at https://support.fortinet.com. Click the update button, then select the firmware image to load from the local hard disk or network volume. For more information, see Updating the system firmware on page 72. |
| **Security Vulnerabilities** | Displays when there are detected vulnerabilities with the current firmware version. You can select the vulnerabilities icon to open the Vulnerabilities pane which provides additional information about the vulnerabilities detected with this release of FortiManager. |
| **System Configuration** | The date of the last system configuration backup. The following actions are available: • Click the backup button to backup the system configuration to a file; see Backing up the system on page 77. • Click the restore to restore the configuration from a backup file; see Restoring the configuration on page 81. You can also migrate the configuration to a different FortiManager model by using the CLI. See Migrating the configuration on page 82. |
| **Current Administrators** | The number of administrators currently logged in. Click the current session list button to view the session details for all currently logged in administrators. |
| **Up Time** | The duration of time the FortiManager unit has been running since it was last started or restarted. |
| **Administrative Domain** | Displays whether ADOMs are enabled. Toggle the switch to change the Administrative Domain state. See Enabling and disabling the ADOM feature on page 1193. |
| **FortiAnalyzer Features** | Displays whether FortiAnalyzer features are enabled. Toggle the switch to change the FortiAnalyzer features state. *FortiAnalyzer Features* are not available on the FortiManager 100C or when FortiManager HA is enabled. See FortiAnalyzer features on page 46 for information. |

<!-- page 70 -->

## Changing the host name

The host name of the FortiManager unit is used in several places.

- It appears in the *System Information* widget on the dashboard.

- It is used in the command prompt of the CLI.

- It is used as the SNMP system name.

The *System Information* widget and the `get system status` CLI command will display the full host name. However, if the host name is longer than 16 characters, the CLI and other places display the host name in a truncated form ending with a tilde ( ~ ) to indicate that additional characters exist, but are not displayed. For example, if the host name is FortiManager1234567890, the CLI prompt would be `FortiManager123456~#`.

**To change the host name:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, click the edit host name button next to the *Host Name* field. **3.** In the *Host Name* box, type a new host name.

<!-- page 71 -->

The host name may be up to 35 characters in length. It may include US-ASCII letters, numbers, hyphens, and underscores. Spaces and special characters are not allowed. **4.** Click the checkmark to change the host name.

## Configuring the system time

You can either manually set the FortiManager system time or configure the FortiManager unit to automatically keep its system time correct by synchronizing with a Network Time Protocol (NTP) server.

For many features to work, including scheduling, logging, and SSL-dependent features, the FortiManager system time must be accurate.

**To configure the date and time:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, click the edit system time button next to the *System Time* field. **3.** Configure the following settings to either manually configure the system time, or to automatically synchronize the FortiManager unit’s clock with an NTP server:

| **System Time** | The date and time according to the FortiManager unit’s clock at the time that this pane was loaded or when you last clicked the *Refresh* button. |
|---|---|
| **Time Zone** | Select the time zone in which the FortiManager unit is located and whether or not the system automatically adjusts for daylight savings time. Time zone settings can also be for each ADOM. See Creating ADOMs on page 1200. |
| **Automatically adjust clock** **for daylight savings** **changes** | Enable to automatically adjust the clock for daylight saving changes. |
| **Set Time** | Choose to set the type using one of the following methods: • Specify • NTP Server |
| **Specify** | Manually specify the date and time settings. |

| **Select Date** | Set the date from the calendar or by manually entering it in the format: DD/MM/YYYY. |
|---|---|
| **Select Time** | Select the time. |

| **NTP Server** | Automatically synchronize the date and time using an NTP server. |
|---|---|

| **Server** | Enter the IP address or domain name of an NTP server. To find an NTP server that you can use, go to http://www.ntp.org. Click the plus icon to add more servers. |
|---|---|

<!-- page 72 -->

|  | You can configure additional NTP server settings including authentication settings using the FortiManager CLI. For more information, see the FortiManager CLI Reference. |
|---|---|
| **Min** | Minimum poll interval in seconds as power of 2 (e.g. 6 means 64 seconds, default = 6). |
| **Max** | Maximum poll interval in seconds as power of 2 (e.g. 6 means 64 seconds, default = 10). |

**4.** Click the checkmark to apply your changes.

## Updating the system firmware

To take advantage of the latest features and fixes, you can update FortiManager firmware.

From the *Dashboard* menu in FortiManager, you can access firmware images on FortiGuard and update FortiManager. Alternately you can manually download the firmware image from the Customer Service & Support site, and then upload the image to FortiManager.

FortiManager firmware can be updated immediately or scheduled for up to 30 days in the future. A notification is added to the FortiManager notification drawer when there is a firmware upgrade scheduled for the future.

For information about upgrading your FortiManager device, see the *FortiManager Upgrade Guide*, or contact Fortinet Customer Service & Support.

**Back up the system** Back up the configuration and database before changing the firmware of FortiManager. Changing the firmware to an older or incompatible version may reset the configuration and database to the default values for that firmware version, resulting in data loss. For information on backing up the configuration, see Backing up the system on page 77.

**Register FortiManager** Before you can download firmware updates for FortiManager, you must first register your FortiManager unit with Customer Service & Support. For details, go to https://support.fortinet.com/ or contact Customer Service & Support.

**Valid firmware contracts are required to upgrade major/minor versions** If the FortiManager support contract which includes the *Firmware & General Updates* entitlement has expired, you will be unable to upgrade the firmware to a higher major version, such as from FortiManager 7.0 to 8.0, or to a higher minor version, such as from FortiManager 7.4 to 7.6. However, you can upgrade the firmware of a FortiManager with an expired contract to a higher patch build, such as from FortiManager 7.4.0 to 7.4.1, to allow for security updates. See License expiration on page 89.

<!-- page 73 -->

**Network vulnerability management engine** Installing firmware replaces the current network vulnerability management engine with the version included with the firmware release that you are installing. After you install the new firmware, make sure that your vulnerability definitions are up-to-date. For more information, see FortiGuard on page 1037.

After updating FortiManager firmware, you should update the following items in the following order:

**1.** Update firmware for managed FortiGates. **2.** Upgrade the ADOM version. **3.** Upgrade the global ADOM version.

### Updating firmware from FortiGuard

**To update FortiManager firmware using FortiGuard:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, beside *Firmware Version*, click *Upgrade Firmware*. The *Firmware Management* dialog box opens.

**3.** Before upgrading your firmware, you can choose to enable or disable *Backup Configuration*. When this setting is enabled, you will automatically download a backup copy of your FortiManager configuration when performing a firmware upgrade. Type and confirm the password you want to use for encryption. The password can be a maximum of 63 characters. **4.** Select the *Upgrade Time*. You can select one of the following options:

- **Now**: Proceed with the upgrade immediately.

- **Later**: Schedule the upgrade for up to 30 days in the future. When this option is selected, an additional *Schedule Upgrade* field is displayed where you can select the date and time for the upgrade to begin. After a scheduled firmware upgrade is created, a notification will be added to the FortiManager notification drawer for administrators with information about the scheduled upgrade. Only administrators with *Super_User* permissions can cancel scheduled upgrades. **5.** From the *FortiGuard Firmware* box, select the version of FortiManager for the upgrade, and click *OK*.

<!-- page 74 -->

The *FortiGuard Firmware* box displays the firmware images available for upgrade:

- When FortiManager has a valid contract, all available firmware versions are displayed for upgrading or downgrading.

- When FortiManager has no valid contract, or the contract is expired, only display the available patch upgrades.

- A green checkmark displays beside the recommended image for FortiManager upgrade.

- If you select an image without a green checkmark, a confirmation dialog box is displayed. Click *OK* to continue.

.

- FortiManager downloads the firmware image from FortiGuard.

- FortiManager uses the downloaded image to update its firmware, and then restarts.

- After FortiManager restarts, the upgrade is complete.

<!-- page 75 -->

### Updating firmware using downloaded files

**To manually update FortiManager firmware:**

**1.** Download the firmware (the `.out` file) from the Customer Service & Support website, https://support.fortinet.com/. **2.** Go to *Dashboard*. **3.** In the *System Information* widget, in the *Firmware Version* field, click *Upgrade Firmware*. The *Firmware* *Upload* dialog box opens. **4.** Before upgrading your firmware, you can choose to enable or disable *Backup Configuration*. When this setting is enabled, you will automatically download a backup copy of your FortiManager configuration when performing a firmware upgrade. Type and confirm the password you want to use for encryption. The password can be a maximum of 63 characters. **5.** Select the *Upgrade Time*. You can select one of the following options:

- **Now**: Proceed with the upgrade immediately.

- **Later**: Schedule the upgrade for up to 30 days in the future. When this option is selected, an additional *Schedule Upgrade* field is displayed where you can select the date and time for the upgrade to begin. After a scheduled firmware upgrade is created, a notification will be added to the FortiManager notification drawer for administrators with information about the scheduled upgrade. Only administrators with *Super_User* permissions can cancel scheduled upgrades. **6.** Drag and drop the file onto the dialog box, or click *Browse* to locate the firmware package (`.out` file) that you downloaded from the Customer Service & Support portal and then click *Open*. **7.** Click *OK*. Your device will upload the firmware image and you will receive a confirmation message when the upgrade was successful. Attempting to upgrade major/minor versions without a valid *Firmware & General Updates* entitlement will result in an error message, and the upgrade will not proceed.

Optionally, you can upgrade firmware stored on an FTP or TFTP server using the following CLI command:

```
execute restore image {ftp | tftp} <file path to server> <IP of server> <username
      on server> <password>
```

For more information, see the FortiManager CLI Reference.

**8.** Refresh the browser and log back into the device. **9.** Go to *Device Manager* module and make sure that all formerly added devices are still listed. **10.** Open the other functional modules and make sure they work properly.

You can also update FortiManager firmware images by using the *FortiGuard* module. For more information, see Firmware images on page 1059.

<!-- page 76 -->

### Canceling scheduled firmware updates

**To cancel a scheduled firmware update:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, in the *Firmware Version* field, click *Upgrade Firmware*. The *Firmware* *Upload* dialog box opens. **3.** Click *Cancel Upgrade*. Administrators must have Read-Write permissions to *System Settings* to cancel scheduled firmware upgrades.

### Firmware maturity levels

FortiManager 7.6.0 and later firmware images use tags to indicate the following maturity levels:

- The *Feature* tag indicates that the firmware release includes new features. It can also include bug fixes and vulnerability patches where applicable.

- The *Mature* tag indicates that the firmware release includes no new, major features. Mature firmware will contain bug fixes and vulnerability patches where applicable.

Administrators can use the tags to identify the maturity level of the current firmware in the GUI or CLI.

Administrators can view the maturity level of each firmware image that is available for upgrade on the Firmware Management dialog box. When upgrading from mature firmware to feature firmware, a warning message is displayed.

**To view maturity levels for firmware in the GUI:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, beside *Firmware Version*, click *Upgrade Firmware*. The *Firmware Management* dialog box opens. **3.** From the *FortiGuard Firmware box*, select the version of FortiManager for the upgrade. The Firmware Version displays the version with build number and either (Mature) or (Feature).

<!-- page 77 -->

**To view maturity levels for firmware in the CLI:**

In this example, the *Version* field includes `.F` to indicate that the maturity level is feature:

```
# get system status
    Platform Type
                                    : FMG-3000G
    Platform Full Name
                                    : FortiManager-3000G
    Version
                                    : vx.x.x0-buildxxxx 240620 (GA.F)
```

In this example, the *Version* field includes `.M` to indicate that the maturity level is mature:

```
# get system status
    Platform Type
                                    : FMG-3000G
    Platform Full Name
                                    : FortiManager-3000G
    Version
                                    : vx.x.x-buildxxxx 240620 (GA.M)
```

## Backing up the system

Fortinet recommends that you back up your FortiManager configuration to your management computer on a regular basis to ensure that, should the system fail, you can quickly get the system back to its original state with minimal affect to the network. You should also back up your configuration after making any changes to the FortiManager configuration or settings that affect connected devices.

If any management extensions are enabled, the backup file includes the configuration for each enabled management extension.

You can perform backups manually or at scheduled intervals. You can use *ADOM Revisions* in *Policy & Objects* to maintain a revision of your FortiManager configurations in an ADOM. See ADOM revisions on page 650.

Fortinet recommends backing up all configuration settings from your FortiManager unit before upgrading the FortiManager firmware. See Updating the system firmware on page 72.

Only one backup can be performed at a time. If a backup is started while another backup is already ongoing, a message is displayed indicating that the backup has failed and an event is added to the Event Log with the message: *Backup all settings fail (backup in progress)*.

An MD5 checksum is automatically generated in the event log when backing up the configuration. You can verify a backup by comparing the checksum in the log entry with that of the backup file. The filename is also included in the event log for reference.

FortiManager uses AES-256-GCM encryption which is quantum-resistant and designed to resist quantum decryption.

<!-- page 78 -->

### Perform a system backup

**To back up the FortiManager configuration:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, click the backup button next to *System Configuration*. The *Backup* *System* dialog box opens. **3.** Select the *Backup Now* tab. **4.** Enter and confirm the password you want to use for encryption. The password can be a maximum of 63 characters.

**Escape characters**

The character " `\`" is used in the FortiManager CLI as an escape character. If your encryption password contains the `\` character, you must either escape it (by adding an additional `\`) or use single quotes around the password when referring to it in the CLI. For example:

- `execute backup all-settings ftp 10.0.0.1 backup/backup1.dat admin admin1234` `~jFeS.Z/i\\ilA~gnAaq=8c1n`gCabc`

- `execute backup all-settings ftp 10.0.0.1 backup/backup1.dat admin admin1234` `'~jFeS.Z/i\ilA~gnAaq=8c1n`gCabc'`

**5.** Select *OK* and save the backup file on your management computer.

### Scheduling automatic backups

You can configure FortiManager to automatically backup your configuration on a set schedule.

**To schedule automatic backup in the GUI:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, click the backup button next to *System Configuration*. The *Backup* *System* dialog box opens. **3.** Select the *Schedule Backup* tab. **4.** Enable the *Enable Schedule Backup* option, and configure the options including the backup location, backup frequency, and an encryption password. **5.** Click *OK*.

**To schedule automatic backup in the CLI:**

**1.** In the FortiManager CLI, enter the following command:

```
config system backup all-settings
```

<!-- page 79 -->
**2.** Configure the backup settings:

```
set status {enable | disable}
set server {<ipv4_address>|<fqdn_str>}
set user <username>
set directory <string>
set week_days {monday tuesday wednesday thursday friday saturday sunday}
set time <hh:mm:ss>
set protocol {ftp | scp | sftp}
set passwd <passwd>
set crptpasswd <passwd>
end
```

For example, the following configuration uses the FTP protocol to backup the configuration to server `172.20.120.11` in the `/usr/local/backup` directory every Monday at 1:00pm.

```
config system backup all-settings
    set status enable
    set server 172.20.120.11
    set user admin
    set directory /usr/local/backup
    set week_days monday
    set time 13:00:00
    set protocol ftp
end
```

For more information, see the FortiManager CLI Reference Guide on the Fortinet Documents Library.

### View backup history

After performing backups, you can view the backup history to see all backups performed on the FortiManager. Only successful backups are displayed in the Backup History table. An entry is added to the Event Log when the backup fails, for example when there is already a backup in progress.

**To see backup history:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, click the backup button next to *System Configuration*. The *Backup* *System* dialog box opens. **3.** Select the *Backup History* tab. The backup history displays the *Date & Time*, *Admin*, *Size* and *Status* of each backup.

### MD5 checksum

**To find the MD5 checksum generated with the backup:**

**1.** In the GUI, go to *System Settings > Event Log*. **2.** In the *Changes* column for the event log, note the MD5 checksum.

<!-- page 80 -->

### Perform backups using SCP

You can use secure copy protocol (SCP) with a SSH certificate to back up the FortiManager system configuration.

The following is an example of SSH certificate generation to be used with SCP for configuration backup. This example uses RSA but can also be applied to ED25519 keys.

**To configure a SSH certificate for backup using SCP:**

**1.** Create a SSH CA user key pair.

```
ssh-keygen -t rsa -b 4096 -f ~/.ssh/ssh_user_ca
```

**2.** Create a SSH CA host key pair.

```
ssh-keygen -t rsa -b 4096 -f ~/.ssh/ssh_host_ca
```

**3.** Copy the CA host `ssh_host_ca*` to `/etc/ssh/`. **4.** Sign the user's public key using the host CA key.

```
ssh-keygen -s ~/.ssh/ssh_host_ca -I qa -n qa -V +52w ~/.ssh/ssh_user_ca.pub
ssh-keygen -Lf ~/.ssh/ssh_user_ca-cert.pub
    /root/.ssh/ssh_user_ca-cert.pub:
    Type: ssh-rsa-cert-v01@openssh.com host certificate
    Public key: RSA-CERT SHA256:/Ue4vx5n2oUp+XhwLuAkadsfa0YTt7dpuZgbZ8TBNuw
    Signing CA: RSA SHA256:/Ue4vx5n2oUp+XhwLuAkIkvadfadTt7dpuZgbZ8TBNuw (using rsa-sha2-512)
    Key ID: "qa"
    Serial: 0
    Valid: from 2023-09-25T14:24:00 to 2024-09-23T14:25:08
    Principals: qa
    Critical Options: (none)
    Extensions: (none)
```

In the example command `ssh-keygen -s ~/.ssh/ssh_host_ca -I qa -n qa -V +52w` `~/.ssh/ssh_user_ca.pub`, the `-n qa` option specifies the username (*qa*) that will be allowed to authenticate using the signed certificate. This should match the username used to log in to the FortiManager device when transferring backups via SCP.

**5.** Edit the SSH server config file at `/etc/ssh/sshd_config` and make the *TrustedUserCAKeys* directive to point to the user CA public key.

```
TrustedUserCAKeys /etc/ssh/ssh_host_ca.pub
```

**6.** Restart the sshd process to make the configuration change take effect.

```
systemctl restart sshd
```

<!-- page 81 -->
**7.** On FortiManager, configure the SSH certificate.

```
config sys certificate ssh
    edit ssh_cert_1
        set certificate "ssh_user_ca-cert.pub"
        set private "ssh_user_ca"
end
```

**8.** Configure backup of all settings using SCP .

```
execute backup all-settings scp <server IP> <path and file name> <username> <ssh-cert>
```

For more information on configuration of backup settings in the FortiManager CLI, see the FortiManager CLI Reference.

## Restoring the configuration

You can use the following procedure to restore your FortiManager configuration from a backup file on your management computer.

If your FortiManager unit is in HA mode, switch each FortiManager unit to *Standalone* mode before restoring the configuration. See Restoring the configuration for HA Clusters on page 82.

The restore operation will temporarily disable the communication channel between FortiManager and all managed devices. This is a safety measure, in case any devices are being managed by another FortiManager. To re-enable the communication, please go to *System Settings > Advanced >* *Miscellaneous Settings* and disable *Offline Mode*.

**To restore the FortiManager configuration:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, click the restore button next to *System Configuration*. The *Restore* *System* dialog box opens. **3.** Configure the following settings then select *OK*.

| **Choose Backup File** | Select *Browse* to find the configuration backup file you want to restore, or drag and drop the file onto the dialog box. |
|---|---|
| **Password** | Type the encryption password. |
| **Overwrite current IP,** **routing and HA settings** | Select the checkbox to overwrite the current IP, routing, and HA settings. |
| **Restore in Offline Mode** | Informational checkbox. Hover over the help icon for more information. |
| **Migrate from a different** **platform** | Enable this option to migrate the uploaded database from a different version or platform. See Migrating the configuration on page 82. • When this option is disabled, the default operation of FortiManager is to restore the database based on the uploaded file. • When the option is enabled, the FortiManager migrates the database |

<!-- page 82 -->

> of the uploaded file.

### Restoring the configuration for HA Clusters

Use the following procedure to restore the configuration when FortiManager is deployed in HA mode. Unless otherwise stated, access each FortiManager unit from its own URL instead of the cluster URL that points to the VRRP IP address.

**To restore the configuration for an HA cluster:**

**1.** Take screenshots of the *System Settings > HA* page on both FortiManager units. **2.** Go to *System Settings > HA*, and set both FortiManager units to *Standalone* mode. **3.** On the FortiManager unit that you want to make the initial primary unit, restore the database from the GUI. **a.** Go to *Dashboard*. **b.** In the *System Information* widget, click the restore button next to *System Configuration*. The *Restore* *System* dialog box opens. **c.** Enable *Overwrite current IP, routing and HA settings* in the restore dialog. **d.** Choose the backup file for this FortiManager unit and enter the corresponding backup file password. **e.** Click *OK*. **4.** After the restore is complete, log in to the restored FortiManager unit from its own URL and verify that the database content is restored as expected. HA is expected to be down at this stage. **5.** Log in to the secondary FortiManager unit and enable HA with the same settings that it used previously. This triggers the secondary FortiManager unit to copy its database content from the restored FortiManager unit. **6.** Wait until HA is synchronized, then verify that you can log in by using the cluster URL and that the database content is correct. **7.** Go to *System Settings > Advanced > Miscellaneous Settings* and disable *Offline Mode*, which is enabled automatically by the restore operation.

## Migrating the configuration

You can back up the configuration of one FortiManager and then use the GUI or CLI to migrate the settings to another FortiManager on the same or different platform or version.

If you encrypted the FortiManager configuration file when you created it, you need the password to decrypt the configuration file when you migrate the file to another FortiManager model.

When migrating the database from another platform, all configurations except the system settings are migrated. These system settings must be manually copied from the original FortiManager model to the other FortiManager model.

<!-- page 83 -->

**To migrate the FortiManager configuration using the GUI:**

**1.** In one FortiManager model, go to *Dashboard*. **2.** Back up the system. See Backing up the system on page 77. **3.** In the other FortiManager model, go to *Dashboard*. **4.** If the configuration file is for multiple ADOMs, enable *Administrative Domains* in the *System Information* widget before migrating. **5.** Click on the *Restore* option next to *System Configuration*. The *Restore System* dialog appears. **6.** Enable the option to *Migrate from a different platform*. **7.** Upload the backup file from the migrating platform, and click *OK*. **8.** After migrating, update the system settings, as needed. **9.** Re-establish the FGFM tunnels. See Appendix E - VM license migration on page 1400.

**To migrate the FortiManager configuration using the CLI:**

**1.** In one FortiManager model, go to *Dashboard*. **2.** Back up the system. See Backing up the system on page 77. **3.** In the other FortiManager model, go to *Dashboard*. **4.** If the configuration file is for multiple ADOMs, enable *Administrative Domains* in the *System Information* widget before migrating. **5.** Open the CLI Console, and enter the following command:

```
execute migrate all-settings <ftp | scp | sftp> <server> <filepath> <user> <password>
      <cryptpasswd>
```

**6.** After migrating, update the system settings, as needed. **7.** Re-establish the FGFM tunnels. See Appendix E - VM license migration on page 1400.

**Migrating FortiGuard Packages**

If the original FortiManager has databases from FortiGuard (antivirus, antispam, webfilter, etc.), they will not be included in the configuration file. After migrating, export the packages from the original FortiManager and import them to the other FortiManager. For example, see Exporting query databases on page 1053 and Importing query databases on page 1054.
