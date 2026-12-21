---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Admin"
pages: [78, 107]
---

# Admin

<!-- page 78 -->

The following topics provide information about FortiSwitch administration:

- Administrators on page 78

- Profiles on page 87

- Access control on page 89

- Monitor on page 92

- Setting the idle timeout on page 92

- Configuring system banners on page 92

- Using Wake-on-LAN packets on page 94

- Configuring automation stitches on page 94

- Using the alias commands on page 100

## Administrators

You can use the default “admin” account to configure administrator accounts, adjust system settings, upgrade firmware, create backup files, and configure security features.

This section covers the following topics:

- Setting the administrator password on page 78

- Setting the password retries and lockout time on page 80

- Using PKI on page 81

- Adding administrators on page 82

- Restricting logins from local administrator accounts when remote servers are available on page 86

### Setting the administrator password

By default, your system has an administrator account set up with the user name `admin` and no password. On your first login to the GUI or CLI of a new FortiSwitch unit, you must create an admin password. You are also forced to create an admin password after resetting the FortiSwitch configuration to the factory default settings with the `execute factory` `reset` or `execute factoryresetfull` command.

Starting in FortiSwitchOS 8.0.0, after the password of an admin is changed, all sessions being used by that admin are automatically closed. Previously, the admin could continue using active sessions after the admin’s password was changed.

<!-- page 79 -->

To set the admin password in the GUI:

1. From the admin menu in the page banner, select Change Password.

2. Enter the new password in the Password and Confirm Password fields. Passwords can be up to 64 characters in length. 3. Select Change.

### Specifying the hash algorithm

Starting in FortiSwitchOS 7.4.0, you can use the CLI to specify which hash algorithm is used to encode passwords for new administrator accounts and updated passwords. You can select the PBKDF2 (with a lower or higher iteration count), SHA1, or SHA256 hash algorithm. By default, the SHA256 hash algorithm is used. Starting in FortiSwitchOS 7.4.3, you can use the GUI to specify the hash algorithm.

Using the GUI:

1. Go to System > Admin > Settings.

2. From the Hash Algorithm dropdown list, select which hash algorithm is used to encode passwords for new administrator accounts.

3. To save your changes, click Update.

Using the CLI:

```
config system global
   set admin-password-hash {pbkdf2 | pbkdf2-high | sha1 | sha256}
end
```

<!-- page 80 -->
| Variable | Description |
|---|---|
| pbkdf2 | PBKDF2 hash algorithm with a lower iteration count. |
| pbkdf2-high | PBKDF2 hash algorithm with a higher iteration count. |
| sha1 | SHA1 hash algorithm. |
| sha256 | SHA256 hash algorithm. |

### Downgrading your FortiSwitchOS version

Before downgrading to a FortiSwitchOS version earlier than 7.0.0, you need to ensure that the administrator password is in SHA1 format. Use the `execute system admin account-convert-sha1` command to convert the administrator password to SHA1 encryption.

Before downgrading to FortiSwitchOS 7.0.0 or later, you need to ensure that the administrator password is in SHA1 or SHA256 format.

- Use the `execute system admin account-convert-sha1` command to convert the administrator password to SHA1 encryption.

Use the `execute system admin account-convert-sha256` command to convert the password for a system

- 

administrator account to SHA256 encryption.

If you do not convert the admin password before downgrading, the admin password will not work after the switch reboots with the earlier FortiSwitchOS version.

To convert the format of the admin password to SHA1 format:

1. Enter the following CLI command to convert the admin password to SHA1 encryption:

```
execute system admin account-convert-sha1 <admin_name>
```

2. Downgrade your firmware.

To convert the format of the admin password to SHA256 format:

1. Enter the following CLI command to convert the admin password to SHA256 encryption:

```
execute system admin account-convert-sha256 <admin_name>
```

2. Downgrade your firmware.

### Setting the password retries and lockout time

By default, the system includes a set number of three password retries, allowing the administrator a maximum of three attempts to log into their account before they are locked out for a set amount of time (by default, 60 seconds).

The number of attempts can be set to an alternate value, as well as the default wait time before the administrator can try to enter a password again. You can also change this value to make it more difficult to hack. Both settings are must be configured with the CLI.

To configure the lockout options:

```
config system global
   set admin-lockout-threshold <failed_attempts>
   set admin-lockout-duration <seconds>
end
```

<!-- page 81 -->
For example, to set the lockout threshold to one attempt and the duration before the administrator can try again to log in to five minutes, enter these commands:

```
config system global
   set admin-lockout-threshold 1
   set admin-lockout-duration 300
end
```

### Using PKI

You can use Public Key Infrastructure (PKI) to require administrators to provide a valid certificate when logging in with HTTPS.

To configure PKI:

1. Configure a peer user. 2. Add the peer user to a user group. 3. Configure the administrator account. 4. Configure the global settings.

To configure a peer user:

```
config user peer
   edit <peer_name>
      set ca <name_of_certificate_authority>
   next
end
```

For example:

```
config user peer
   edit pki_peer_1
      set ca Fortinet_CA
   next
end
```

To add the peer user to a user group:

```
config user group
   edit <group_name>
      set member <peer_name>
   next
end
```

For example:

```
config user group
   edit pki_group_1
      set member pki_peer_1
   next
end
```

<!-- page 82 -->
To configure the administrator account:

```
config system admin
   edit <admin_name>
      set peer-auth enable
      set peer-group <group_name>
   next
end
```

For example:

```
config system admin
   edit pki_admin_1
      set peer-auth enable
      set peer-group pki_group_1
   next
end
```

To configure the global settings:

```
config system global
   set clt-cert-req enable
end
config system web
   set https-pki-required enable
end
```

### Adding administrators

Only the default “admin” account can create a new administrator account. If required, you can add an additional account with read-write access control to add new administrator accounts.

If you log in with an administrator account that does not have the super_admin admin profile, the administrators list will show only the administrators for the current virtual domain.

When adding administrators, you are setting up the administrator’s user account. An administrator account comprises an administrator’s basic settings as well as their access profile. The access profile is a definition of what the administrator is capable of viewing and editing.

You can add regular or remote administrators in both the CLI and GUI.

### Adding a regular administrator

Using the GUI:

1. Go to System > Admin > Administrators. 2. Click Add Administrator.

<!-- page 83 -->

3. In the Name field, enter the administrator name. 4. Click Regular for the type of administrator. 5. In the Password field and the Confirm Password field, enter the password for the administrator. Passwords can be up to 64 characters in length.

6. Select the Force Password Change checkbox to force the administrator to change the password when next logging in. 7. Select an admin profile from the Admin Profile dropdown list. Admin profiles control administrator access to FortiSwitch features. To create an admin profile, see Profiles on page 87.

8. Select the Restrict this Admin Login from Trusted Hosts Only checkbox if you want to specify which hosts that the administrator can use to connect to the system.

You can specify up to 10 IPv4 addresses or subnet addresses and netmasks in the Trusted Host fields. If you want the administrator to be able to access the system from any address, set the trusted hosts to 0.0.0.0 and the netmask to 0.0.0.0.

9. Optional. You can enter the public key strings of up to three SSH clients in the Key 1, Key 2, and Key 3 fields. These clients are authenticated without being asked for the administrator password.

NOTE: You must create the public-private key pair in the SSH client application

10. Click Add.

<!-- page 84 -->

Using the CLI:

```
config system admin
   edit <admin_name>
      set remote-auth disable
      set password <admin_password>
      set force-password-change{enable | disable}
      set accprofile <profile-name>
      set {trusthost1 | trusthost2 | trusthost3 | trusthost4 |
      trusthost5 | trusthost6 | trusthost7 | trusthost8 | trusthost9
      | trusthost10} <address_ipv4mask>
      set ssh-public-key1 "<key-type> <key-value>"
      set ssh-public-key2 "<key-type> <key-value>"
      set ssh-public-key3 "<key-type> <key-value>"
   next
end
```

### Adding a remote administrator

You can configure the RADIUS server to set the access profile. This process uses RADIUS vendor-specific attributes (VSAs) passed to the FortiSwitch unit for authorization. The RADIUS access profile override is mainly used for administrative logins.

Starting in FortiSwitchOS 7.4.0, you can add multiple remote administrators with wildcards in their names. When there is a wildcard in the administrator name, FortiSwitchOS examines possible matches based on their order in the Configuration Management Database (CMDB) and allows the first match to log in.

Starting in FortiSwitchOS 7.4.0, you can enable `wildcard-fallback` when `set remote-auth` is enabled and `set` `wildcard` is disabled. When `wildcard-fallback` is enabled, FortiSwitchOS first tries to match the login name; if the login name matches the system administratorʼs credentials, the login is successful. If FortiSwitchOS cannot match the login name with the system administratorʼs credentials, it will try to match the login name with wildcard system administrator names based on their order in the CMDB and allows the first match to log in.

Using the GUI:

1. Go to System > Admin > Administrators. 2. Click Add Administrator.

<!-- page 85 -->

3. Click Remote for the type of administrator. .

4. In the Name field, enter a name for the RADIUS system administrator. 5. Select the user group from the User Group dropdown list. To add a user group to the list, see User groups on page 111.

6. Select the Wildcard checkbox if you want to use wildcard characters in the name of the RADIUS system administrator. 7. Select the Accprofile Override checkbox if you want the remote authentication server to be able to override the access profile. 8. In the Backup Password field and the Confirm Password field, enter the password for the administrator. Passwords can be up to 64 characters in length.

9. Select an admin profile from the Admin Profile dropdown list. Admin profiles control administrator access to FortiSwitch features. To create an admin profile, see Profiles on page 87.

10. Select the Restrict this Admin Login from Trusted Hosts Only checkbox if you want to specify which hosts that the administrator can use to connect to the system.

You can specify up to 10 IPv4 addresses or subnet addresses and netmasks in the Trusted Host fields. If you want the administrator to be able to access the system from any address, set the trusted hosts to 0.0.0.0 and the netmask to 0.0.0.0.

11. Optional. You can enter the public key strings of up to three SSH clients in the Key 1, Key 2, and Key 3 fields. These clients are authenticated without being asked for the administrator password.

NOTE: You must create the public-private key pair in the SSH client application

12. Click Add.

<!-- page 86 -->

Using the CLI:

```
config system admin
   edit <admin_name>
      set remote-auth enable
      set remote-group <name>
      set wildcard {enable | disable}
      set wildcard-fallback {enable | disable}
      set accprofile-override {enable | disable}
      set password <admin_password>
      set accprofile <profile-name>
      set {trusthost1 | trusthost2 | trusthost3 | trusthost4 |
      trusthost5 | trusthost6 | trusthost7 | trusthost8 | trusthost9
      | trusthost10} <address_ipv4mask>
      set ssh-public-key1 "<key-type> <key-value>"
      set ssh-public-key2 "<key-type> <key-value>"
      set ssh-public-key3 "<key-type> <key-value>"
   next
end
```

For example, the following commands create a RADIUS-system admin group with accprofile-override enabled:

```
config system admin
   edit "RADIUS_Admins"
      set remote-auth enable
      set accprofile no_access
      set wildcard enable
      set remote-group "RADIUS_Admins"
      set accprofile-override enable
   next
end
```

Ensure that the RADIUS server is configured to send the appropriate VSA.

To send an appropriate group membership and access profile, set VSA 1 and VSA 6, as in the following example:

```
VENDOR fortinet 12356
ATTRIBUTE Fortinet-Group-Name 1 <admin profile>
ATTRIBUTE Fortinet-Access-Profile 6 <access profile>
```

The value of VSA 1 must match the remote group, and VSA 6 must match a valid access profile.

### Restricting logins from local administrator accounts when remote servers are available

You can restrict logins from local administrator accounts when remote servers (such as TACACS+, LDAP, or RADIUS) are available. When the CLI command is enabled, FortiSwitchOS checks if all of the remote servers used by administrators are down before allowing a local administrator to log in. This option is applied globally; it is disabled by default.

To restrict local administrator authentication when a remote authentication server available:

```
config system global
   set admin-restrict-local enable
end
```

<!-- page 87 -->
## Profiles

In addition to the default “admin” account, you might want to set up other administrators with different levels of system access.

Administer profiles define what the administrator user can do when logged into the FortiSwitch unit. When you set up an administrator user account, you also assign an administrator profile, which dictates what the administrator user will see. Depending on the nature of the administrator’s work, access level, or seniority, you can allow them to view and configure as much, or as little, as required.

The super_admin administrator is the administrative account that the primary administrator should have to log into the FortiSwitch unit. The profile cannot be deleted or modified to ensure there is always a method to administer the FortiSwitch unit. This user profile has access to all components of the system, including the ability to add and remove other system administrators. For some administrative functions, such as backing up and restoring the configuration using SCP, super_admin access is required.

To configure administrator profiles, go to System > Admin > Profiles. You can only assign one profile to each administrator user.

On the Add Profile page, you define the components of the FortiSwitch unit that will be available to view and/or edit. For example, if you configure a profile so that the administrator can only access system configuration, this admin will not be able to change the network configuration. For more detail about what is covered by each access control, see Access control on page 89.

Using the GUI:

1. Go to System > Admin > Profiles and select Add Profile.

<!-- page 88 -->

2. Give the profile an appropriate name. 3. Set Access Control as required, selecting None, Read Only, or Read-Write for each line. 4. Select Add.

Using the CLI:

```
config system accprofile
   edit <name>
      set admingrp {none | read | read-write}
      set alias-commands {all | group} <alias-command>
      set exec-alias-grp {none | read | read-write}
      set loggrp {none | read | read-write}
      set mntgrp {none | read | read-write}
      set netgrp {none | read | read-write}
      set pktmongrp {none | read | read-write}
      set routegrp {none | read | read-write}
      set swcoregrp {none | read | read-write}
      set swmonguardgrp {none | read | read-write}
      set sysgrp {none | read | read-write}
      set utilgrp {none | read | read-write}
   next
end
```

<!-- page 89 -->
## Access control

The Management access control applies to following menus:

- System > Dashboard

- System > Config > Firmware

- System > Revisions

- System > Licenses

The Admin access control applies to the following menus:

- System > Dashboard

- System > Admin > Administrators

- System > Admin > Profiles

- System > Admin > Monitor

- System > Authentication > LDAP

- System > Authentication > RADIUS

- System > Authentication > TACACS

The Switch Core access control applies to the following menus:

- System > Dashboard

- Switch > Physical Ports

- Switch > Trunks

- Switch > Interfaces

- Switch > Port Security

- Switch > STP > Settings

- Switch > STP > Instances

- Switch > Flap Guard

- Switch > MAC Limit

- Switch > ACL > Ingress

- Switch > ACL > Egress

- Switch > ACL > Prelookup

- Switch > ACL > Policer

- Switch > ACL > Service

- Switch > POE

- Switch > VLAN

- Switch > Virtual Wires

- Switch > MAC Entries

- Switch > QoS > 802.1p

- Switch > QoS > IP/DSCP

- Switch > QoS > Egress Policy

- Switch > Monitor > ACL Counters

<!-- page 90 -->

- Switch > Monitor > Forwarding Table

- Switch > Monitor > Trunks

- Switch > Monitor > Port Stats

- Switch > Monitor > Spanning Tree

- Switch > Monitor > Modules

- Switch > Monitor > 802.1x Status

- Switch > Monitor > IGMP Snooping

The Packet Monitor access control applies to the following menus:

- System > Dashboard

- System > Flow Export > Configure

- System > Flow Export > Monitor

- System > Packet Capture

- Switch > sFlow

- Switch > Mirror

The System Configuration access control applies to the following menus:

- System > Dashboard

- System > Network > Settings

- System > Config > Backup

- System > Config > Hostname

- System > Config > Time

- System > Config > SSL

- System > Admin > Settings

- System > User > Definition

- System > User > Group

- System > Certificate > Local

- System > Certificate > Remote

- System > Certificate > Authorities

- System > Certificate > CRLs

- System > Link Monitor

- System > FortiLAN Cloud

- System > Locations

- Switch > DHCP Snooping

- Router > Config > Link Probes

The Network Configuration access control applies to the follow menus:

- System > Dashboard

- System > Network > Interface > Physical

- System > Network > Interface > VLAN

- System > Network > Interface > Loopback

- System > Network > DNS

- System > DHCP

- Router > Config > Interface

<!-- page 91 -->

- Router > ARP Table

The Log & Report access control applies to the follow menus:

- System > Dashboard

- System > Config > SNMP > Communities

- System > Config > SNMP > Users

- System > Config > SNMP > Settings

- Log > Entries

- Log > Config

The Router Configuration access control applies to the following menus:

- System > Dashboard

- Router > Config > OSPF > Settings

- Router > Config > OSPF > Areas

- Router > Config > OSPF > Networks

- Router > Config > OSPF > Interfaces

- Router > Config > RIP > Settings

- Router > Config > RIP > Distances

- Router > Config > RIP > Networks

- Router > Config > RIP > Interfaces

- Router > Config > Multicast > Settings

- Router > Config > Multicast > Interfaces

- Router > Config > Multicast > Flows

- Router > Config > Access Lists

- Router > Config > Static

- Router > Config > IPv6 Static

- Router > Config > VRF

- Router > Monitor > Routing

- Router > Monitor > IPv6 Routing

- Router > Monitor > BFD Neighbor

- Router > Monitor > VRRP

The Switch Monitor Guard access control applies to the following menus:

- System > Dashboard

- Switch > LLDP-MED > Profiles

- Switch > LLDP-MED > Settings

- Switch > Storm Control

- Switch > IP-MAC Binding

- Switch > Monitor > DHCP Snooping > Clients

- Switch > Monitor > DHCP Snooping > Servers

- Switch > Monitor > LLDP

- Switch > Monitor > Loop Guard

- Switch > Monitor > Flap Guard

- Switch > Monitor > BPDU Guard

<!-- page 92 -->

The Utility access control applies to the following menus:

- GUI CLI

- System > Dashboard

- System > Debug Report

- Router > Diagnostic

The Exec Alias access control applies to the following menus:

- System > Dashboard

## Monitor

You can find out which administrators are logged in by looking at the System Information section of the Dashboard. The Admin Sessions row shows how many administrators are logged in.

Clicking on the number of sessions goes to Admin > Monitor for details about which admins are logged in, when they logged in, the connection type, and the IP address.

You can select an administrator and click Disconnect to log out the administrator.

## Setting the idle timeout

By default, the GUI disconnects administrative sessions if no activity occurs for five minutes. This prevents someone from using the GUI if the management PC is left unattended.

To change the idle timeout:

1. Go to System > Admin > Settings. 2. Enter the time in minutes in the Idle Timeout (Minutes) field. 3. Update other settings as required: o TCP/UDP port values for HTTP, HTTPS, Telnet, SSH o Display language 4. Select Update.

## Configuring system banners

You can specify system banner messages in the CLI that will appear when users log in using either the CLI or the GUI.

You can enter up to 2,048 characters for each system banner. Currently, only text is supported. By default, no system banners are displayed.

<!-- page 93 -->

The GUI displays the pre-login banner before you enter your user name or password:

The GUI displays the post-login banner after you enter your user name and password and select Log In:

You cannot finish logging in until you select I Agree.

The CLI displays the pre-login banner before you enter your user name. The CLI displays the post-login banner after you enter your password; you cannot finish logging in until you press `a` to accept the message.

To configure system banners:

```
config system global
   set pre-login-banner "<string>"
   set post-login-banner "<string>"
end
```

For example:

```
# config system global
# set pre-login-banner "All systems will be unavailable,
> starting at midnight. Please exit all applications by then."
# set post-login-banner "Remember to exit before midnight."
# end
```

For multi-line messages, just press the Return key between lines.

<!-- page 94 -->

## Using Wake-on-LAN packets

You can use the CLI to send Wake-on-LAN (WoL) packets to a specific MAC address to remotely turn on a computer. You can either use a system interface or a switch port to send the WoL packets. The WoL packets are sent by UDP by default, but you can use the WoL protocol to send the WoL packets instead. You can also specify a password if the remote computer is protected by SecureOn.

To send WoL packets:

```
execute wake-on-lan <interface_type> <interface_or_port> <host_MAC_address> <protocol> <port> <IP_
      address> <password>
```

| Variable | Description |
|---|---|
| <interface_type> | Select the interface type that will send the WoL packets. Select 1 if to use the system interface or 2 to use the switch port. The default is 1. |
| <interface_or_port> | If you selected 1 for the interface type, specify which system interface to use (required). If you selected 2 for the interface type, specify which switch port to use (optional). |
| <host_MAC_address> | Required. Enter the MAC address (XX:XX:XX:XX:XX:XX) of the computer that needs to be turned on. |
| <protocol> | Optional. Select which protocol to use to send the WoL packets. Select 1 for WoL or 2 for UDP. The default is 2. |
| <port> | Optional. If you selected 2 for the protocol, select which port the WoL packets will use. You can select 0, 7, or 9. The default is 9. |
| <IP_address> | Optional. If you selected 2 for the protocol, enter the broadcast IP address used by the WoL packets. |
| <password> | Optional. Enter the password if a 6-byte SecureOn password is enabled on the destination host. The password can be a string or 0x plus a hexadecimal value. |

If you are sending the WoL packets by UDP from the FortiSwitch port3 to a MAC address of aa:bb:cc:00:11:22:

```
execute wake-on-lan 2 port3 aa:bb:cc:00:11:22 2 9 1.2.3.4
```

If you are sending the WoL packets by UDP from the FortiSwitch port10 to a MAC address of 10:20:30:40:50:60 and the destination host is protected by a SecureOn password:

```
execute wake-on-lan 2 port10 10:20:30:40:50:60 2 9 10.10.10.10 passwd
```

## Configuring automation stitches

To configure an automation stitch, you specify a trigger and the action that is performed when the trigger occurs and then set the status to `enable`.

<!-- page 95 -->

You can specify one of the following triggers:

- The configuration changed.

- There was a warm or cold reboot of the switch.

- The scheduled time occurred.

- An event was logged.

NOTE: When you specify the log ID, the range of values is 1-65535. If you use the full 10-digit entry, the first four digits are truncated.

You can specify one of the following actions:

- Run a CLI script.

- Send an email message.

- Display an alert in the console.

- Generate an SNMP trap.

- Send data to a uniform resource identifier (URI), such as an IP address or URL.

Starting in FortiSwitchOS 7.2.2, you can use the following wildcard characters in the `set value` command for the automation trigger:

- Use an asterisk to match any character string of any length, including 0-characters long. For example, use `set` `value "*1567*"` to match values of `81567` and `156789`.

- Use square brackets to match one of the multiple characters. For example, use `set value "[aA]dmin"` to match values of `admin` and `Admin`.

Starting in FortiSwitchOS 7.2.2, you can configure multiple fields for the automation trigger when the `event-type` is `event-log` and the `logid` is set. The action is only performed if all conditions are valid (using AND logic). For example, the following automation trigger requires both the log message to include `VRRP` and the interface to be `svi777` before the action is performed.

```
config system automation-trigger
   edit "VRRPlogtrigger"
      set event-type event-log
      set logid 102003209
      config fields
         edit 1
            set name "msg"
            set value "*VRRP*"
         next
         edit 2
            set name "interface"
            set value "svi777"
         next
      end
   next
end
```

Starting in FortiSwitchOS 7.4.3, you can use an automation stitch to shut down a port when the storm-control dropped-packet rate is too high and bring up the port when the dropped-packet rate is below the specified threshold.

Starting in FortiSwitchOS 7.4.3, you can use five custom SNMP traps (`fsStitchTrap1`, `fsStitchTrap2`, `fsStitchTrap3`, `fsStitchTrap4`, and `fsStitchTrap5`) for automation actions.

<!-- page 96 -->

To configure an automation stitch:

1.

```
config system automation-trigger
   edit <trigger_name>
      set trigger-type {event-based | scheduled}
      set event-type {config-change | event-log | reboot}
      set logid <log_ID>
      set trigger-frequency {daily | hourly | monthly | weekly}
      set trigger-hour <0-23>
      set trigger-minute <0-59>
      set trigger-day <1-31>
      set trigger-weekday <friday | monday | saturday | sunday | thursday | tuesday | wednesday>
      config fields
         edit <entry_ID>
            set name <string>
            set value <string>
         next
      end
   next
end
```

2. Create an automation action.

```
config system automation-action
   edit <name>
      set action-type {alert | cli-script | email | snmp-trap | webhook}
      set accprofile <string>
      set email-body <string>
      set email-from <string>
      set email-subject <string>
      set email-to <email_address>
      set headers <request_headers>
      set http-body <request_body>
      set method {delete | get | patch | post | put}
      set minimum-interval <0-2592000>
      set port <1-65535>
      set protocol {http | https}
      set script <string>
      set snmp-trap {fsStitchTrap1 | fsStitchTrap2 | fsStitchTrap3 | fsStitchTrap4 |
           fsStitchTrap5}
      set uri <request_API_URI>
   next
end
```

3. Create the automation stitch.

```
config system automation-stitch
   edit <name>
      set status {enable | disable}
      set trigger <trigger_name>
      set action <action_name>
   next
end
```

4. Test the automation stitch.

```
diagnose automation test <automation-stitch-name> [<log_ID>]
```

Example 1

The following example shows how to create an automation stitch that will display an alert in the console every hour.

<!-- page 97 -->

```
config system automation-trigger
   edit testtrigger
      set trigger-type scheduled
      set trigger-frequency hourly
      set trigger-minute 30
   next
end
config system automation-action
   edit testaction
      set action-type alert
      set minimum-interval 1200
   next
end
config system automation-stitch
   edit teststitch
      set status enable
      set trigger testtrigger
      set action testaction
   next
end
diagnose automation test teststitch 0
```

Example 2

In the following example, the specified log identifier (32002) causes the FortiSwitch unit to send the log message to the server.

```
config system automation-action
   edit "Send log to server"
      set action-type webhook
      set uri "172.16.200.44"
      set http-body "%%log%%"
      set port 80
      set headers "Header:1st Action"
   next
end
config system automation-trigger
   edit "badLogin"
      set event-type event-log
      set logid 32002
   next
end
config system automation-stitch
   edit "webhookstitch"
      set trigger "badLogin"
      set action "Send log to server"
   next
end
```

<!-- page 98 -->
Example 3

The log message with ID 103042599 is generated when the storm-control dropped-packet rate is too high. The log message with ID 103042600 is generated when the storm-control dropped-packet rate goes below the threshold.

In the following example, log ID 103042599 triggers a CLI script that shuts down the affected port, and log ID 103042600 triggers another CLI script that waits 5 miniutes and then brings up the affected port.

```
config system automation-trigger
   edit "PortStormControlDrop"
      set event-type event-log
      set logid 103042599
   next
   edit "PortStormControlClear"
      set event-type event-log
      set logid 103042600
   next
end
config system automation-action
   edit "ShutdownPort"
      set action-type cli-script
      set script "config switch physical-port
         edit %%log.switch.physical-port%%
            set status down
         next
      end"
      set accprofile "super_admin"
   next
   edit "BringupPort"
      set action-type cli-script
      set script "sleep 300
         config switch physical-port
            edit %%log.switch.physical-port%%
              set status up
            next
         end"
      set accprofile "super_admin"
   next
end
config system automation-stitch
   edit "DisablePortOnStormControlDrop"
      set trigger "PortStormControlDrop"
      set action "ShutdownPort"
   next
   edit "EnablePortOnStormControlClear"
      set trigger "PortStormControlClear"
      set action "BringupPort"
   next
end
```

Example 4

The following example shows how to use a custom automation action.

<!-- page 99 -->

1. Create an automation trigger.

There are two triggers in this example, one trigger for the switch restarting and one trigger for a specific log message.

```
config system automation-trigger
   edit "trigger-reboot"
      set event-type reboot
   next
   edit "trigger-log"
      set event-type event-log
      set logid 103032003
   next
end
```

2. Create the automation action.

There are two actions in this example, one action to send the custom trap fsStitchTrap1 and one action to send the custom trap fsStitchTrap2.

```
config system automation-action
   edit "action-trap1"
      set action-type snmp-trap
      set snmp-trap fsStitchTrap1
   next
   edit "action-trap2"
      set action-type snmp-trap
      set snmp-trap fsStitchTrap2
   next
end
```

3. Create the automation stitch.

For the first automation stitch, when the switch restarts, custom trap fsStitchTrap1 is sent. For the second automation stitch, when a specific log message is generated, custom trap fsStitchTrap2 is sent.

```
config system automation-stitch
   edit "stitch1"
      set trigger "trigger-reboot"
      set action "action-trap1"
   next
   edit "stitch2"
      set trigger "trigger-log"
      set action "action-trap2"
   next
end
```

4. Configure the SNMP user if your SNMP trap receiver is expecting SNMP v3 traps. By default, all SNMP notifications are enabled, except for `l2mac`.

In this example, the SNMP v3 notifications are sent to 1.2.3.4. If your SNMP trap receiver is expecting SNMP v1 or v2c traps, configure the SNMP community with the `config system snmp community` command.

```
config system snmp user
   edit "1"
      set notify-hosts 1.2.3.4
      set events fsStitchTrap1 fsStitchTrap2
   next
end
```

<!-- page 100 -->
## Using the alias commands

Previously, you could use the Add Profile page or the `config system accprofile` command to control the view access, edit access, and no access to groups of menu commands for an administrator account. Starting in FortiSwitchOS 7.0.0, you can use the alias CLI commands to grant an administrator access to individual configuration attributes or CLI commands, instead of having to grant access to large groups of CLI commands and configuration attributes.

Notes:

- Configuration-type aliases cannot create or delete table entries. For example, under the `config switch` `interface` command, you cannot create a new interface name with the `edit <interface_name>` command.

- Configuration-type aliases cannot act on child tables or child objects. For example, the configuration-type alias for `config system interface` can affect attributes (`set` commands) under `config system interface` but not `config ipv6` under `config system interface` or attributes (`set` commands) under both `config ipv6` and `config system interface`.

- The super_admin administrator profile has access to all command aliases.

- You can use the `sleep <1-172800 seconds>` command to add a delay in a script.

### Procedure

1. Do one of the following:

- Specify a configuration-type alias for each configuration attribute you want to control access to.

- Specify a script-type alias for CLI commands or groups of CLI commands that you want to control access to.

- Specify alias groups to bundle different alias commands together for easy assignment. 2. Create an access profile that uses the aliases and alias groups that you created. 3. Create an administrator account and assign the access profile that you created. 4. Run the alias command or script.

### Step 1: Create a configuration-type alias or script-type alias

To specify a configuration-type alias for a command that you want to control access to:

```
config system alias command
   edit <alias_name>
      set description <string>
      set type configuration
      set path <path>
      set attribute <attribute-name>
      set table-listing {allow | deny}
      set permission {read | read-write}
      set limit-shown-attributes {disable | enable}
      set read-only-attributes <attribute-name>
      set table-ids-allowed <table-ID-value>
   end
```

<!-- page 101 -->
| Variable | Description | Default |
|---|---|---|
| <alias_name> | Enter an alias name for the command in this configuration. The alias name cannot be `all` or match an alias group name. | No default |
| description <string> | Enter a description of the command or a help message. It can be up to 80-characters long. The description is displayed with the alias name when you enter `execute alias configure` `{get \| show \| show-full-configuration \| set \|` `unset} ?`. | No default |
| type configuration | The `configuration` type provides configuration-specific functionality to control `get`, `show`, `show-full-` `configuration`, `set`, and `unset` commands. You can also use the `configuration` type to limit accessible table entries and limit displayed attributes. | configuration |
| path <path> | Required. Enter the period-separated path to the CLI command. For example, enter `set path switch.lldp.profile` to apply the configuration to the `config switch lldp profile` command. Enter `set path system.interface` to apply the configuration to the `config system interface` command. You can specify only top-level objects, such as `system.interface`, `router.bgp`, or `system.snmp.settings`. If you specify child objects or child tables (such as `system.interface.ipv6`, `router.bgp.neighbor`, or `switch.lldp.profile.custom-` `tlv`), FortiSwitch returns an error. | No default |
| attribute <attibute-name> | Required. Enter the attribute that can be retrieved or modified. Enter `set attribute ?` to see the list of valid attributes. If you enter an invalid value, FortiSwitchOS returns an error. This option is available only when `path` has been set. | No default |
| permission {read \| read-write} | Select `read` to allow this alias to be used by the `execute` `alias configure {get \| show \| show-full-` `configuration}` command. Select `read-write` to allow this alias to be used by the `execute alias configure {get \|` `show \| show-full-configuration \| set \| unset}` command. | read |
| table-listing {allow \| deny} | Allow or prevent the listing of all entries by the `execute alias` `configure {get \| show \| show-full-configuration}` command commands. • Select `allow` to permit all entries to be listed. • Select `deny` to prevent the entries from being listed except for the entries specified in the `table-ids-allowed` setting. If `table-ids-allowed` is empty, a valid entry must be provided for listing. This option is available only when `path` has been set. | deny |
| Variable | Description | Default |
| limit-shown-attributes {disable \| enable} | Enable or disable whether to limit the attributes displayed with the `show` and `get` commands. Selecting `disable` displays all attributes for the show and get commands. Selecting `enable` displays only the attributes listed in `attributes` and `read-` `only-attributes`. | enable |
| read-only-attributes <attribute- name> | When `limit-shown-attributes` is enabled, you can enter additional attributes to display with the `show` and `get` commands. When you enter `read-only-attributes ?` to see a list of valid attributes, more attributes are available than when you enter `set attribute ?`. Read-only attributes can include child tables, child objects, and get-only attributes. You can list up to 31 attributes. | No default |
| table-ids-allowed <table-ID- value> | Specify which entries can be accepted by the `execute alias` `configure {get \| show \| show-full-configuration \|` `set \| unset}` command. Enter `set table-ids-allowed ?` to see a list of valid entries. You can specify entries that do not currently exist; they can be created later. If `table-listing` is set to `deny`, the `table-ids-allowed` entries are displayed when the user runs the `execute alias` `configure {get \| show \| show-full-configuration}` command without specifying any entry. This option is available only when `path` has been set. | No default |

<!-- page 102 -->

The following example creates two aliases for the `config switch physical-port` command.

- The `port-description` alias allows an administrator to change the `set description` value; when running a `get` or `show` command, the administrator will see only the description configuration.

- The `port-status` alias allows an administrator to change the `set status` value; the administrator will see both the description and port status configuration when running `get` or `show` commands.

```
config system alias command
   edit "port-status"
      set description "View or change the port status."
      set type configuration
      set path "switch.physical-port"
      set attribute "status"
      set permission read-write
      set limit-shown-attributes enable
      set read-only-attributes "description"
   next
   edit "port-description"
      set description "View or change the port description."
      set type configuration
      set path "switch.physical-port"
      set attribute "description"
      set permission read-write
      set limit-shown-attributes enable
   next
end
```

<!-- page 103 -->
To create a script:

```
config system alias command
   edit <script_name>
      set description <string>
      set type script
      set command <string>
      set table-entry-create {allow | deny}
      config script-arguments
         edit <argument_ID>
            set type {integer | string | table-id}
            set name <string>
            set help <string>
            set optional {enable | disable}
            set range {enable | disable}
            set range-delay <0-172800>
            set allowed-values <string>
         next
      end
   next
end
```

| Variable | Description | Default |
|---|---|---|
| <script_name> | Enter a script name. The script name cannot be `all` or match an alias group name. | No default |
| description <string> | Enter a description of the script. It can be up to 80-characters long. The description is displayed with the script name when you enter `execute alias script ?`. | No default |
| type script | The `script` type allows the administrator to create a list of CLI commands to run. | configuration |
| command <string> | Enter the script command (within quotation marks) to be run. You can use the Enter key to separate command lines. Enter `set command ?` for formatting details. This option is available only when `type` has been set to `script`. | No default |
| table-entry-create {allow \| deny} | Allow or deny the creation of new table (or sub-table) entries. This option is available only when `type` has been set to `script`. When `type` has been set to `configuration`, you cannot create any new table entries. | deny |

> config script-arguments

| <argument_ID> | Enter an identifier for the argument. The identifier must match the identifier used in the script. | No default |
|---|---|---|
| type {integer \| string \| table-id} | Enter the data type that the argument accepts. | string |
| Variable | Description | Default |
| name <string> | Enter the display name for the argument. You can use uppercase and lowercase letters, numbers, and hyphens. The display name is shown when the user runs the `execute alias` `script` command. | No default |
| help <string> | Enter a help message for the argument. You can use uppercase and lowercase letters, numbers, slashes, parentheses, brackets, commas, underscores, and hyphens. The help message is displayed when the user runs the `execute alias script` command. | No default |
| optional {enable \| disable} | Enable this option to allow the user to omit entering a value for this argument. Disable this option to force the user to specify a value for this argument. | disable |
| range {enable \| disable} | Enable this option to allow a range of integers, a range of table identifiers, or a comma-separated list of strings. Disable this option to allow only a single value for this argument. | disable |
| range-delay <0-172800> | Enter the number of seconds to delay between values when executing. This option is available only when `range` has been set to `enable`. | 0 |
| allowed-values <string> | Enter the values allowed for this argument. • If `type` is set to `string`, separate values with a space. For example: `set allowed-values port1 port3 port7` • If `type` is set to `integer`, you can use ranges and comma- separated values, such as “1-10” or “1-10,3,11,55”. • If `type` is set to `table-id` and the table identifiers are integers, you can use both ranges and comma-separated values, such as “1-10” or “1-10,3,11,55”. | No default |

<!-- page 104 -->

The following example creates two scripts. Both scripts list the switch mac-address table.

- The `mac-list` script is more flexible because it requires that the user specify the VLANs to list the MAC addresses from.

- The `list-mac-by-port-and-vlan-customer-AAA` script is more controlled because it allows the user to see the MAC addresses learned on the specified VLANs.

```
config system alias command
   edit "list-mac-by-port-and-vlan-customer-AAA"
      set description "List MAC addresses on your VLANs and ports."
      set type script
      set command "diag switch mac-address filter clear
diag switch mac-address filter port-id-map 3-8
diag switch mac-address filter vlan-map 1000-1010
diag switch mac-address list
diag switch mac-address filter clear"
   next
   edit "mac-list"
      set description "List MAC addresses learned on the provided VLANs"
      set type script
      set command "diag switch mac-address filter clear
diag switch mac-address filter vlan-map $1
diag switch mac-address list | grep -i mac
diag switch mac-address filter clear"
      config script-arguments
         edit 1
            set name "VLAN-ID-map"
            set help "List of VLANs to check"
         next
      end
   next
end
```

<!-- page 105 -->
To create a group of configuration-type aliases:

```
config system alias group
   edit <alias_group_name>
      set description <string>
      set commands <alias_command_list>
   end
```

| Variable | Description | Default |
|---|---|---|
| <alias_group_name> | Enter a name for the alias group. The name cannot be `all` or match an alias name. | No default |
| description <string> | Enter a description of the command alias group. It can be up to 80-characters long. | No default |
| commands <alias_command_ name> | Enter a list of command aliases. Use a space to separate them. | No default |

The following example creates a group of two command aliases.

```
config system alias group
   edit aliasgroup1
      set description "Alias group for config switch physical-port."
      set commands port-status port-description
   end
```

### Step 2: Create the access profile

To create an access profile for aliases or alias groups:

```
config system accprofile
   edit <profile_name>
      set alias-commands {all | <list>}
      set exec-alias-grp {none | read | read-write}
   end
```

The following example creates an access profile with read-write access to all the `execute alias` commands for the alias commands from the `aliasgroup1` alias group and for the `list-mac-by-port-and-vlan-customer-AAA` script:

```
config system accprofile
   edit newaccprofile
      set alias-commands list-mac-by-port-and-vlan-customer-AAA
      set exec-alias-grp read-write
   end
```

<!-- page 106 -->
### Step 3: Create the administrator account

Using the GUI:

Go to System > Admin > Administrators, click Add Administrator, and select the access profile that you created.

Using the CLI:

```
config system admin
   edit <admin_name>
      set password <password>
      set accprofile <profile_name>
   end
```

For example:

```
config system admin
   edit newadmin
      set password newpassword
      set accprofile newaccprofile
   end
```

### Step 4: Run the alias command or script

To run an alias command:

```
execute alias configure set <alias_name> <table-entry-id-if-needed> <attribute-value>
```

Note: If the alias has a multi-value attribute (for example, `set allowaccess` under the `config system interface` command or `set members` under the `config switch trunk` command), you can enter up to 31 values for it. If the alias does not reference a table and no table entry ID is needed, you can enter up to 32 values.

The following example changes the value for the `port2` table entry to `up`.

```
# execute alias configure set port-status port2 up
Command to be run:
------------------------------------------------------------------------------
config switch physical-port
edit "port2"
set status "up"
next
end
------------------------------------------------------------------------------
Do you want to continue? (y/n)y
```

To run a script:

```
execute alias script <script_name> <values…>
```

The following example shows how to run the `mac-list` script for VLAN 4092.

```
# execute alias script mac-list 4092
Command to be run:
------------------------------------------------------------------------------
diag switch mac-address filter clear
diag switch mac-address filter vlan-map "4092"
diag switch mac-address list | grep -i mac
diag switch mac-address filter clear
------------------------------------------------------------------------------
Do you want to continue? (y/n)y
MAC: 08:5b:0e:f1:95:e5 VLAN: 4092 Port: internal(port-id 31)
```

<!-- page 107 -->
