---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Config"
pages: [57, 78]
---

# Config

<!-- page 57 -->

The following topics provide information about system configuration:

- SNMP on page 58

- Firmware on page 63

<!-- page 58 -->

- Backup on page 66

- Revisions on page 67

- Licenses on page 68

- Time on page 71

- SSL on page 73

- Configuring the temperature sensor on page 75

- Configuring OpenSSL on page 75

- Using the FedRAMP security mode on page 77

## SNMP

Simple Network Management Protocol (SNMP) enables you to monitor hardware on your network.

The FortiSwitch SNMP implementation is read-only. SNMP v1-compliant and v2c-compliant SNMP managers have read-only access to FortiSwitch system information through queries and can receive trap messages from the FortiSwitch unit.

To monitor FortiSwitch system information and receive FortiSwitch traps, you must first compile the Fortinet and FortiSwitch management information base (MIB) files. A MIB is a text file that describes a list of SNMP data objects that are used by the SNMP manager. These MIBs provide information that the SNMP manager needs to interpret the SNMP trap, event, and query messages sent by the FortiSwitch SNMP agent.

You can download the Fortinet and FortiSwitch MIB files from Customer Service & Support.

When MAC addresses are learned on physical ports, the OIDs represent the port number. When MAC addresses are learned on a trunk, the object identifiers (OIDs) for the port number start with 32768 (0x8000 in hexadecimal). For example, trunk IDs might be 32768 (32768 + 0), 32769 (32768 + 1), 32770 (32768 + 2), and so on.

To download the FortiSwitch MIB file from Customer Service & Support:

1. Go to https://support.fortinet.com.

2. Click Login Now.

3. Enter your email address and password and then click LOG IN.

4. Go to Support > Firmware Download.

5. From the Select Product dropdown list, select FortiSwitch.

6. Select the Download tab.

7. Select the directory for the image build that you are using.

8. Click the HTTPS link for `FORTINET-FORTISWITCH-MIB.mib` to download it.

To download the Fortinet core MIB file from Customer Service & Support:

1. Go to https://support.fortinet.com.

2. Click Login Now.

3. Enter your email address and password and then click LOG IN.

4. Go to Support > Firmware Download.

5. From the Select Product dropdown list, select FortiGate if it is not already selected.

<!-- page 59 -->

6. Select the Download tab.

7. Select the directory for the image build that you are using.

8. Click the MIB directory to open it.

9. Click the HTTPS link for `FORTINET-CORE-MIB-buildxxxx.mib` to download it.

When you use the dot1dTpFdbTable table, the index provided does not contain the dot1dTpFdbAddress as defined by the standard. Instead, the index is an increasing numerical value.

This section covers the following topics:

- SNMP access on page 59

- SNMP agent on page 59

- SNMP on page 58

- SNMP v3 user on page 62

- Configuration example on page 62

### SNMP access

Ensure that the management VLAN has SNMP added to the access-profiles.

Using the GUI:

1. Go to System > Network > Interface > Physical. 2. Select Edit for the mgmt interface. 3. Select SNMP in the access section. 4. Select Update.

Using the CLI:

```
config system interface
    edit <name>
      set allowaccess <access_types>
   end
end
```

Re-enter the existing allowed access types and add `snmp` to the list.

### SNMP agent

Create the SNMP agent.

Starting in FortiSwitchOS 8.0.0, the length of the `set location` field (under the `config system snmp sysinfo` command) in the CLI is 255 characters. Previously, it was 35 characters.

<!-- page 60 -->

Using the GUI:

1. Go to System > Config > SNMP > Settings. 2. Select Agent Enabled. 3. Enter a descriptive name for the agent. 4. Enter the location of the FortiSwitch unit. 5. Enter a contact or administrator for the SNMP agent or FortiSwitch unit. 6. Select Apply.

Using the CLI:

```
config system snmp sysinfo
   set status enable
   set contact-info <contact_information>
   set description <description_of_FortiSwitch>
   set location <FortiSwitch_location>
end
```

### SNMP community

An SNMP community is a grouping of devices for network administration purposes. Within that SNMP community, devices can communicate by sending and receiving traps and other information. One device can belong to multiple communities, such as one administrator terminal monitoring both a FortiGate SNMP and a FortiSwitch SNMP community.

Add SNMP communities to your FortiSwitch unit so that SNMP managers can connect to view system information and receive SNMP traps.

You can add up to three SNMP communities. Each community can have a different configuration for SNMP queries and traps. Each community can be configured to monitor the FortiSwitch unit for a different set of events. You can also add the IP addresses of up to eight SNMP managers for each community.

Starting in FortiSwitchOS 7.0.0, you can set up one or more SNMP v3 notifications (traps) in the CLI. The following notifications are supported:

- The CPU usage is too high.

- The configuration of an entity was changed.

- The IP address for an interface was changed.

- The available log space is low.

- The available memory is low.

Starting in FortiSwitchOS 7.0.2, you can configure an SNMP trap so that you receive a message when the MAC learning limit is exceeded.

Starting in FortiSwitchOS 7.2.0, you can configure an SNMP trap so that you receive a message when a layer-2 MAC address has been added, deleted, or moved. This SNMP trap applies only to dynamic MAC addresses learned on the port.

Starting in FortiSwitchOS 7.2.1, you can configure SNMP traps for the following:

- The fan was detected, not detected, resumed, or failed.

- There is a conflict between IP addresses.

- The status of the power supply unit has changed.

<!-- page 61 -->

- The sensor triggered an alarm.

- The sensor is faulty.

- The trunk memberʼs heart beat is unsynchronized.

Starting in FortiSwitchOS 7.4.3, you can configure SNMP traps for the following:

- There has been a change in the storm-control status.

- Custom triggers for automation stitches.

By default, all SNMP notifications are enabled, except for `l2mac`. Notifications are sent to one or more IP addresses.

### Adding an SNMP v1/v2c community

After you run the `execute factoryreset` command, FortiSwitchOS creates an SNMP community with the `name` set to `public`.

Using the GUI:

1. Go to System > Config > SNMP > Communities. 2. Select Add Community. 3. Enter a community name and identifier. 4. Select Add Host and enter the identifier, IP address and netmask, and interface for each host. 5. Select V1, V2C, or both and enter the port number that the SNMP managers in this community use for SNMP v1 and SNMP v2c queries to receive configuration information from the FortiSwitch unit. 6. Select V1, V2C, or both and enter the local and remote port numbers that the FortiSwitch unit uses to send SNMP v1 and SNMP v2c traps to the SNMP managers in this community. 7. Select which events to report. 8. Select Add.

Using the CLI:

```
config system snmp community
   edit <index_number>
      set events <cpu-high | ent-conf-change | fan-detect | fsTrapStitch1 | fsTrapStitch2 |
           fsTrapStitch3 | fsTrapStitch4 | fsTrapStitch5 | intf-ip | ip-conflict | l2mac | llv |
           log-full | mem-low | psu-status | sensor-alarm | sensor-fault | storm-control | tkmem-hb-
           oo-sync>
      set name <community_name>
      set query-v1-port <port_number>
      set query-v1-status {enable | disable}
      set query-v2c-port <port_number>
      set query-v2c-status {enable | disable}
      set status {enable | disable}
      set trap-v1-lport <port_number>
      set trap-v1-rport <port_number>
      set trap-v1-status {enable | disable}
      set trap-v2c-lport <port_number>
      set trap-v2c-rport <port_number>
      set trap-v2c-status {enable | disable}
      config hosts
         edit <host_number>
            set interface <interface_name>
            set ip <IPv4_address/mask>
            set source-ip <IPv4_address>
         end
      config hosts6
         edit <host_number>
            set interface <interface_name>
            set ip6 <IPv6_address>
            set source-ip6 <IPv6_address>
         end
      end
```

<!-- page 62 -->
### SNMP v3 user

Using the GUI:

1. Go to System > Config > SNMP > Users. 2. Select Add User. 3. Enter a user name. 4. Select a security level to specify the authentication and privacy settings. 5. Enter the port number that the SNMP managers in this community use to receive configuration information from the FortiSwitch unit. 6. Make certain that Enable Queries is enabled. 7. Select Add.

Using the CLI:

```
config system snmp user
   edit <index_number>
      set queries enable
      set query-port <port_number>
      set security-level [auth-priv | auth-no-priv | no-auth-no-priv}
      set auth-proto {md5 | sha1 | sha224 | sha256 | sha384 | sha512}
      set events {cpu-high | ent-conf-change | fan-detect | fsTrapStitch1 | fsTrapStitch2 |
           fsTrapStitch3 | fsTrapStitch4 | fsTrapStitch5 | intf-ip | ip-conflict | l2mac | llv |
           log-full | mem-low | psu-status | sensor-alarm | sensor-fault | storm-control | tkmem-hb-
           oo-sync}
      set notify-hosts <IP_address>
      set auth-pwd <password>
      set priv-proto {aes128 | aes192 | aes192c | aes256 | aes256c | des}
      set priv-pwd <password>
   end
```

### Configuration example

In the following example, the SNMP trap is triggered when there is a change in the storm-control status on 1.2.3.4. When the storm-control status changes, the FortiSwitch unit generates a log message and sends the SNMP v1/v2c traps to 1.2.3.4.

<!-- page 63 -->

If you are using the mgmt interface, you must allow access to SNMP, as well as enabling SNMP.

```
config system interface
    edit mgmt
      set allowaccess ping https ssh snmp
   end
end
config system snmp sysinfo
   set status enable
end
config system snmp community
   edit 1
      set events storm-control
      config hosts
         edit 1
            set ip 1.2.3.4 255.255.255.0
         next
      end
      set name "public"
   next
end
config system snmp user
   edit "1"
      set notify-hosts 1.2.3.4
      set events storm-control
      set auth-pwd ENC y0rlV4kXyEf5/YWnFgj5B+pazUL
      set priv-pwd ENC YuyfrHV30EwgRJNscY
   next
end
```

## Firmware

Starting in FortiSwitchOS 7.4.0, the GUI provides OS image signature verification.

To see which models support this feature, refer to the FortiSwitch feature matrix.

If the BIOS version does not support OS image signature verification, the GUI displays a warning message when you log in.

- If you upload an unverified firmware image, the GUI displays a “WARNING: This firmware failed signature validation.” message.

- If you log in to a FortiSwitch unit running an unverified firmware image, the GUI displays an “Unverified Image Detected” message.

<!-- page 64 -->

- After you log in to a FortiSwitch unit running an unverified firmware image, the GUI displays a triangle with a red exclamation mark in the title bar.

This section covers the following topics:

- Upgrading the firmware on page 64

- Verifying image integrity on page 65

- Setting the boot partition on page 65

- Restoring or upgrading the BIOS on page 66

### Upgrading the firmware

Use these procedures to upgrade your FortiSwitch firmware.

Using the GUI

1. Go to System > Config > Firmware. 2. Click Choose File and then navigate to the firmware image.

3. Select Apply. 4. If the firmware image is unverified, the GUI displays a “WARNING: This firmware failed signature validation.” message. You must click Continue if you still want to upgrade to this firmware image.

Using the CLI

You can download a firmware image from a FortiManager unit or from an FTP, SFTP, or TFTP server. The FortiSwitch unit reboots and then loads the new firmware.

```
execute restore image management-station <version_int>
execute restore image ftp <filename_str> <server_ipv4_ipv6_fqdn[:port_int]> [<username_str>
      <password_str>]
execute restore image sftp <filename_str> <server_ipv4_ipv6_fqdn[:port_int]> [<username_str>
      <password_str>]
execute restore image tftp <filename_str> <server_ipv4_ipv6_fqdn> [<source_ipv4_ipv6>]
```

You can download a previously backed-up configuration file from a flash disk or from an FTP, SFTP, or TFTP server. The FortiSwitch unit reboots and then loads the new firmware.

```
execute restore config flash <revision>
execute restore config ftp <filename_str> <server_ipv4_ipv6_fqdn[:port_int]> [<username_str>
      <password_str>] [<backup_password_str>]
execute restore config sftp <filename_str> <server_ipv4_ipv6_fqdn[:port_int]> [<username_str>
      <password_str>] [<backup_password_str>]
execute restore config tftp <filename_str> <server_ipv4_ipv6_fqdn> [<backup_password_str>]
```

<!-- page 65 -->
The following example shows how to download a configuration file from a TFTP server to the FortiSwitch unit and restart the FortiSwitch unit with this configuration. The name of the configuration file on the TFTP server is `backupconfig`. The IPv4 address of the TFTP server is 192.168.1.23. The source IPv4 address is 1.2.3.4.

```
execute restore config tftp backupconfig 192.168.1.23 1.2.3.4
```

The following example shows how to download a configuration file from an SFTP server to the FortiSwitch unit and restart the FortiSwitch unit with this configuration. The name of the configuration file on the SFTP server is `backupconfig`. The IPv6 address of the SFTP server is 6001:7:7:7::2, and the port number is 2222. To access the SFTP server, you need to add the user name, `admin`, and the password, `adminpassword`.

```
execute restore config sftp backupconfig [6001:7:7:7::2]:2222 admin adminpassword
```

You can also download a firmware image from an FTP, SFTP, or TFTP server and stage it without restarting the FortiSwitch unit:

```
execute stage image ftp <file_name> <ftp server>[:ftp port] [<FTP_user_name> <FTP password>]
execute stage image sftp <file_name> <sftp server>[:sftp port] <SFTP_user_name> <SFTP password>
execute stage image tftp <file_name> <tftp server> [<source_IPv4_IPv6_address>]
```

### Verifying image integrity

To check if the firmware image is verified:

```
get system status
```

To verify the integrity of the images in the primary and secondary (if applicable) flash partitions, use the following commands:

```
execute verify image primary
execute verify image secondary
```

If the image is corrupted or missing, the command fails with a return code of -1.

For example:

```
execute verify image primary
Verifying the image in flash......100%
No issue found!
execute verify image secondary
Verifying the image in flash......100%
Bad/corrupted image found in flash!
Command fail. Return code -1
```

### Setting the boot partition

You can specify the flash partition for the next reboot. The system can use the boot image from either the primary or the secondary flash partition:

```
execute reboot-to {primary | secondary}
```

<!-- page 66 -->
You must disable image rotation before you can use the `execute reboot-to` command.

If your FortiSwitch model has dual flash memory, you can use the primary and backup partitions for image rotation. By default, this feature is enabled.

```
config system global
   set image-rotation <enable | disable>
end
```

To list all of the flash partitions:

```
diagnose sys flash list
```

### Restoring or upgrading the BIOS

You can restore or upgrade the basic input/output system (BIOS) if needed. After a BIOS upgrade, passwords for all FortiSwitch local users must be reconfigured using the `config user local` setting.

Only restore or upgrade the BIOS if Customer Support recommends it.

To upgrade or restore the BIOS from the CLI:

```
execute restore bios tftp <filename_str> <server_ipv4_ipv6_fqdn>
```

For example:

```
execute restore bios tftp PPC/FS-3032D/04000009/FS3D323Z14000004.bin 10.105.2.201
```

The example downloads the BIOS file from the TFTP server at the specified IPv4 address.

If the BIOS upgrade fails, do not restart the FortiSwitch unit. Instead, try the CLI command again. If repeating the CLI command does not work, the FortiSwitch unit might require a return merchandise authorization (RMA).

## Backup

To set preferences for saving configuration files:

1. Go to System > Config > Backup. 2. Select one of the Configuration Save options:

- Automatically Save—The system automatically saves the configuration after each change.

- Manually Save—You must manually save configuration changes from the Backup link on the System > Dashboard.

<!-- page 67 -->

- Manually Save and Revert Upon Timeout—You must manually save configuration changes. The FortiSwitch unit reboots and reverts to the saved configuration after the timeout and a restart. You can set the timeout using the CLI: `config system global` `set cfg-revert-timeout <integer>` 3. If you select Revision Backup on Logout, the FortiSwitch unit creates a configuration file each time a user logs out. 4. If you select Revision Backup on Upgrade, the FortiSwitch unit creates a configuration file before starting a system upgrade. 5. Select Update.

Starting in FortiSwitchOS 8.0.0, configuration files backed up from the FortiSwitch unit are signed by the FortiSwitch unit. When you restore the configuration file, the FortiSwitch unit verifies that the configuration file was generated on the same FortiSwitch unit and that the configuration file has not been changed since it was generated. You can select in the CLI whether the FortiSwitch unit rejects an unverified file or accepts it and logs a warning. By default, unverified files are accepted, and a warning is logged.

To select what happens to an unverified configuration file:

```
config system global
   set verify-config {log | reject}
end
```

## Revisions

You can revert your FortiSwitch configuration to a previous revision.

The following are the maximum numbers of saved configuration revisions:

| FortiSwitch models | Maximum number of saved configuration revisions |
|---|---|
| FS-1xx to FS-3xx | 20 revisions |
| FS-4xx to FS-6xx | 40 revisions |
| FS-1xxx to FS-4xxx | 80 revisions |

Using the GUI:

1. Go to System > Config > Revisions. The system displays a new page with an entry for each configuration file revision. 2. Select a revision and then click Revert to revert the system configuration to the selected revision. 3. In the Confirm Revert dialog, click Revert.

Using the CLI to revert to the last saved configuration:

```
config system global
   set cfg-save revert
   set cfg-revert-timeout <10-2147483647 seconds>
end
```

For example:

```
config system global
   set cfg-save revert
   set cfg-revert-timeout 20
end
```

<!-- page 68 -->
This example saves the current configuration, waits 20 seconds, restarts the FortiSwitch unit, and reverts to the last saved configuration if the configuration was not manually saved within the timeout period. Before FortiSwitchOS 7.2.1, there was no restart before the configuration was reverted.

Using the CLI to check the configuration file revisions:

Use the following command to display the list of configuration file revisions:

```
execute revision list config
```

The FortiSwitch unit assigns a numerical ID to each configuration file. To display a particular configuration file contents, use the following command and specify the ID of the configuration file:

```
execute revision show config id <ID number>
```

The following example displays the list of configuration file revisions:

```
# execute revision list config
ID TIME ADMIN FIRMWARE VERSION COMMENT
1 2015-08-31 11:11:00 admin V3.0.0-build117-REL0 Automatic backup (session expired)
2 1969-12-31 16:06:29 admin V3.0.0-build150-REL0 baseline
3 2015-08-31 15:19:31 admin V3.0.0-build150-REL0 baseline
4 2015-08-31 15:28:00 admin V3.0.0-build150-REL0 with admin timeout
```

The following example displays the configuration file contents for revision ID 62:

```
# execute revision show config id 62
#config-version=FS1D24-3.04-FW-build171-160201:opmode=0:vdom=0:user=admin
#conf_file_ver=1784779075679102577
#buildno=0171
#global_vdom=1
config system global
   set admin-concurrent enable
       ...
   (output truncated)
```

## Licenses

Advanced features (such as dynamic routing protocols) require a feature license.

Each feature license is tied to the serial number of the FortiSwitch unit. Therefore, a feature license is valid on one system.

This section covers the following topics:

- Checking the license status on page 69

- Adding a license on page 69

- Uploading a license file on page 69

- Removing a license on page 71

<!-- page 69 -->

### Checking the license status

Using the GUI:

Go to System > Config > Licenses.

Using the CLI:

```
execute license status
```

### Adding a license

Adding license keys causes the system to log you out.

Using the GUI:

1. Go to https://support.fortinet.com. 2. Click LOGIN. 3. Enter your login credentials. 4. Click LOG IN. 5. Go to Products > My Assets. 6. Select a switch. 7. Click License File Download.

Using the CLI:

```
execute license add <license_key>
```

### Uploading a license file

Starting in FortiSwitchOS 7.4.3, the advanced features license is a text file signed by the Fortinet certificate authority (CA) for better security and includes the license key. The licensing SKUs remain the same. The updated license file is backwards compatible if FortiSwitchOS is downgraded.

<!-- page 70 -->

Starting in FortiSwitchOS 7.4.3, FortiSwitchOS requires the license file to be uploaded using the CLI, instead of requiring the license key. You can download the license file from an FTP , SFTP, or TFTP server to the FortiSwitch unit. You can use an IPv4 address, IPv6 address, or FQDN to specify the FTP, SFTP, or TFTP server.

Starting in FortiSwitchOS 7.6.0, you can use the GUI to upload the advanced features license.

If you already have an advanced features license, you can get the new license file from the FortiCare team. The new license key in the updated license file will not match the previous license key but will still be accepted by older versions of FortiSwitchOS.

Using the GUI:

1. Go to System > Config > Licenses.

2. Click Restore License.

3. Click Choose File. 4. Select a valid license file and then click Open. 5. Click Restore.

Using the CLI:

```
execute restore license ftp <filename_str> <server_ipv4_ipv6_fqdn[:port_int]> [<username_str>
      <password_str>]
execute restore license sftp <filename_str> <server_ipv4_ipv6_fqdn[:port_int]> [<username_str>
      <password_str>]
execute restore license tftp <filename_str> <server_ipv4_ipv6_fqdn>
```

The following example shows how to download a license file from a TFTP server to the FortiSwitch unit. The name of the license file on the TFTP server is `newlicense`. The IP address of the TFTP server is 192.168.1.23.

```
execute restore license tftp newlicense 192.168.1.23
```

The following example shows how to download a license file from an SFTP server to the FortiSwitch unit. The name of the license file on the SFTP server is `newlicense`. The IPv6 address of the SFTP server is 6001:7:7:7::2, and the port

<!-- page 71 -->

number is 2222. To access the SFTP server, you need to add the user name, `admin`, and the password, `adminpassword`.

```
execute restore license sftp newlicense 6001:7:7:7::2]:2222 admin adminpassword
```

### Removing a license

Using the GUI:

1. Go to System > Config > Licenses.

2. Click Delete for the license to remove. 3. Click Delete to acknowledge the warning.

NOTE: Deleting license keys causes the system to log you out before rebooting. You will lose all configurations related to the license.

Using the CLI:

```
execute license type <type> clear
```

## Time

For effective scheduling and logging, the system date and time must be accurate. You can either manually set the system date and time or configure the system to automatically keep its time correct by synchronizing with a Network Time Protocol (NTP) server.

Some FortiSwitch models do not have a battery-backup real-time clock. For FortiSwitch models without a real-time clock, the time is reset when the switch is rebooted. These models must be connected to an NTP server if you want to maintain the correct system date and time.

The Network Time Protocol enables you to keep the system time synchronized with other network systems. This will also ensure that logs and other time-sensitive settings are correct.

When the system time is synchronized, polling occurs every 2 minutes. When the system time is not synchronized but the NTP server can be reached, polling is attempted every 2 seconds to synchronize quickly. If the NTP server cannot be reached, polling occurs up to every 64 seconds. If DNS cannot resolve the host name, polling occurs up to every 60 seconds. If you are using the Precision Time Protocol (PTP) to synchronize your system clock, the system clock synchronizes with the PTP clock every 1 second by default; this value cannot be changed.

<!-- page 72 -->

Starting in FortiSwitchOS 6.4.0, the default Sync Interval is 10 minutes. The polling interval is one-fifth of the configured Sync Interval.

Starting in FortiSwitchOS 7.6.2, you can use the FortiSwitch unit as an NTP server. Use the CLI to enable this feature and then specify which FortiSwitch interface that other devices on your network can contact to synchronize the system time. You can specify more than one FortiSwitch interface. This feature is supported with both IPv4 and IPv6 addresses.

Starting in FortiSwitchOS 7.6.2, you can use PTP to synchronize your system clock. If you are not using NTP, you can manually set the difference in time between your system clock and the Coordinated Universal Time (UTC) or automatically set the difference in time between your system clock and UTC using the time source.

Starting in FortiSwitchOS 8.0.0, you can now specify that FortiSwitchOS automatically selects the best source for the system clock. If multiple values are valid, the priority is PTP, then an NTP server, and finally a manual setting.

To specify the system time in the GUI:

1. Go to Config > Time.

2. From the Time Zone dropdown list, select your time zone.

3. If you want the system clock to be automatically updated for the start and end of daylight saving time, select the Automatically adjust clock for daylight saving changes checkbox.

4. Select how the system time is set:

- If you want to specify the system time, select Set Manually and select the system date and time in the Date and Time field.

- If you want to use NTP to automatically update the system time, select Synchronize with NTP Server, enter the domain name or IP address in the NTP Server field, and enter how often you want the system time synchronized in the Sync Interval (Minutes) field.

5. Click Update.

To specify an NTP server using the CLI:

If you use an NTP server, you can identify the IPv4 or IPv6 address for this self-originating traffic with the `set source-ip` or `set source-ip6` command. For example, you can set the source IPv4 address of the NTP server to be on the DMZ1 port with an IP of 192.168.4.5:

```
config system ntp
   set authentication enable
   set ntpsyn enable
   set syncinterval 5
   set source-ip 192.168.4.5
end
```

<!-- page 73 -->
To use the FortiSwitch unit as an NTP server:

```
config system ntp
    set server-mode enable
   set interface {internal | <interface_name>}
end
```

For example:

```
config system ntp
   set server-mode enable
   set interface "svi.100" "svi.200" "rvi.port1"
end
```

To use PTP to synchronize your system clock:

```
config system global
   set system-time-mode ptp
   set utc-offset-mode auto
end
```

To specify that FortiSwitchOS automatically selects the best source for the system clock:

```
config system global
   set system-time-mode auto
end
```

To specify the difference in time between your system clock and UTC:

```
config system global
   set utc-offset-mode {auto | override}
   set utc-offset <integer>
end
```

## SSL

You can set strong cryptography and select which certificates are used by the FortiSwitch unit.

When you enable strong cryptography, the following ciphers and algorithms are supported:

- Ciphers (encryption algorithms):

- chacha20-poly1305@openssh.com

- aes128-ctr

- aes192-ctr

- aes256-ctr

- aes128-gcm@openssh.com

- aes256-gcm@openssh.com

- Key-exchange algorithms:

<!-- page 74 -->

- curve25519-sha256@libssh.org

- diffie-hellman-group-exchange-sha256

- Host-key algorithm:

- ssh-ed25519

- Message authentication code algorithms:

- umac-128-etm@openssh.com

- hmac-sha2-256-etm@openssh.com

- hmac-sha2-512-etm@openssh.com

Using the GUI:

1. Go to System > Config > SSL. 2. By default, the Strong Crypto checkbox is selected so that FortiSwitchOS uses strong cryptography for HTTPS and SSH access.

If you clear the Strong Crypto checkbox, FortiSwitchOS displays a warning that the switch will reboot and then requires you to confirm before rebooting the switch.

3. Select one of the 802.1X certificate options:

- Entrust_802.1x—This certificate is embedded in the firmware and is the same on every unit (not unique). It has been signed by a public CA. This is the default certificate for 802.1X authentication.

- Fortinet_Factory—This certificate is embedded in the hardware at the factory and is unique to this unit. It has been signed by a proper CA.

- Fortinet_Factory2—This certificate is embedded in the hardware at the factory and is unique to this unit. It has been signed by a proper CA.

- Fortinet_Firmware—This certificate is embedded in the firmware and is the same on every unit (not unique). It has been signed by a proper CA. It is not recommended to use it for server-type functionality since any other unit could use this same certificate to spoof the identity of this unit. 4. Select one of the 802.1X certificate authority (CA) options:

- Entrust_802.1x_CA—Select this CA if you are using 802.1X authentication.

- Entrust_802.1x_G2_CA—Select this CA if you want to use the Google Internet Authority G2.

- Entrust_802.1x_L1K_CA—Select this CA if you want to use http://ocsp.entrust.net.

- Fortinet_CA—Select this CA if you want to use the factory-installed certificate.

- Fortinet_CA2—Select this CA if you want to use the factory-installed certificate. 5. Select one of the GUI HTTPS certificate options:

- Entrust_802.1x—This certificate is embedded in the firmware and is the same on every unit (not unique). It has been signed by a public CA.

- Fortinet_Factory—This certificate is embedded in the hardware at the factory and is unique to this unit. It has been signed by a proper CA.

- Fortinet_Factory2—This certificate is embedded in the hardware at the factory and is unique to this unit. It has been signed by a proper CA.

- Fortinet_Firmware—This certificate is embedded in the firmware and is the same on every unit (not unique). It has been signed by a proper CA. It is not recommended to use it for server-type functionality since any other unit could use this same certificate to spoof the identity of this unit. 6. Select Update.

Using the CLI:

```
config system global
   set strong-crypto {enable | disable}
   set 802.1x-certificate {Entrust_802.1x | Fortinet_Factory | Fortinet_Factory2 | Fortinet_
         Firmware}
   set 802.1x-ca-certificate {Entrust_802.1x_CA | Entrust_802.1x_G2_CA | Entrust_802.1x_L1K_CA |
         Fortinet_CA | Fortinet_CA2}
   set admin-server-cert {self-sign | Entrust_802.1x | Fortinet_Factory | Fortinet_Factory2 |
         Fortinet_Firmware}
end
```

<!-- page 75 -->
## Configuring the temperature sensor

If your FortiSwitch unit has a temperature sensor, you can set a warning and an alarm for when the system temperature reaches specified temperatures. When these thresholds are exceeded, a log message and SNMP trap are generated. The warning threshold must be lower than the alarm threshold.

Use the following commands to set warning and alarm thresholds:

```
config system snmp sysinfo
   set status enable
   set trap-temp-warning-threshold <temperature in degrees Celsius>
   set trap-temp-alarm-threshold <temperature in degrees Celsius>
end
```

By default, the FortiSwitch unit generates an alert (in the form of an SNMP trap and a SYSLOG entry) every 30 minutes when the temperature sensor exceeds its set threshold. You can change this interval with the following commands:

```
config system global
   set alertd-relog enable
   set alert-interval <1-1440 minutes>
end
```

## Configuring OpenSSL

Before FortiSwitchOS 8.0.0, the security level for OpenSSL was set to 0 by default. Starting in FortiSwitchOS 8.0.0, the security level for OpenSSL is set to 2 by default to increase network security.

Starting in FortiSwitchOS 8.0.0, you can configure the OpenSSL security level in the CLI for the following FortiSwitch applications:

| • alertd • autod • cmdbsvr • ctrld • cu_swtpd • dhcpcd • dhcpd • dhcprd • dhcp6c • dnsproxy | • miglogd • newcli • ntpd • pyfcgid • python • radius_das • radvd • raguard • router_launcher • rtmon |
|---|---|

<!-- page 76 -->

| • eap_proxy • flan_mgrd • forticron • fortilinkd • getty • gvrpd • httpclid • httpsd • igmpsnoopingd • ipconflictd • lfgd • lldpmedd • lnkmtd • lpgd • l2d • l2dbg • macsec_srv • merged_daemons | • rvid • scp • sflowd • sftp • smit • snifferd • snmpd • softflowd • sshd • ssh • ssh-keygen • stpd • telnetd • tftp • trunkd • vrrpd • vxland • wiredapd • wpa_supp |
|---|---|

By default, all applications are set to 2. You can change the OpenSSL security level from 0 to 5, with 0 being the least secure and 5 being the most secure. To change the OpenSSL security level for all applications, set the level for `default`.

Also, when you set the `tunnel-mode` to `compatible` (under the `config switch-controller global` command), the OpenSSL security level is overridden and changes to 0 on the switch that the command is executed on. If you set the `tunnel-mode` to `strict`, the OpenSSL security level is defined by the level set for each FortiSwitch application.

You must configure the OpenSSL security level from the console or SSH.

To change the OpenSSL security level:

```
config system security
       config app-security
               edit {default | <application>}
                       set security-level <0-5>
               next
       end
end
```

<!-- page 77 -->
## Using the FedRAMP security mode

Starting in FortiSwitchOS 8.0.0, FortiSwitchOS supports the Federal Risk and Authorization Management Program (FedRAMP). It is the set of criteria cloud service providers (CSPs) must meet to secure contracts with the U.S. government. FedRAMP was developed under the auspices of FISMA, or the Federal Information Security Management Act, a federal law whose purpose is to protect the government's sensitive information.

The FedRAMP security mode uses FIPS-validated cryptographic modules.

FortiSwitchOS gets an entropy seed when it starts in FedRAMP mode. You can change the number of minutes before FortiSwitchOS gets a new entropy seed. Be default, a new seed is obtained every 1,440 minutes.

In FedRAMP mode, FortiSwitchOS performs self-tests after the switch starts and then every specified number of minutes. You can configure the self-test interval from 0 to 1,440 minutes. By deafult, the interval is set to 0, which disables self-tests.

Back up your FortiSwitch configuration before enabling FedRAMP mode. When you change to the FedRAMP security mode, most settings are reset to factory defaults.

To enable the FedRAMP security mode:

- You must use the console or SSH.

- You must enter the admin user password.

- You must answer a prompt to confirm that you want to change the security mode.

When you first go to `config system security`, only the `set mode` command is visible; the other commands are visible after the FortiSwitch unit restarts in FedRAMP mode.

To configure the FedRAMP security mode:

```
config system security
       set mode fedramp
       set reseed-interval <0-1440 minutes>
       set self-test-interval <0-1440 minutes>
end
```

For example, to enable FedRAMP mode, get a new entropy seed every 12 hours, and enable self-tests every 12 hours:

```
config system security
       set mode fedramp
       set reseed-interval 720
       set self-test-interval 720
end
```

To disable the FedRAMP security mode:

```
config system security
       set mode none
end
```

<!-- page 78 -->
