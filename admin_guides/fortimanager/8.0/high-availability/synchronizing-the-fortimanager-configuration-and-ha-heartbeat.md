---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "High Availability"
title: "Synchronizing the FortiManager configuration and HA heartbeat"
pages: [1372, 1374]
---

# Synchronizing the FortiManager configuration and HA heartbeat

<!-- page 1372 -->

All changes to the FortiManager database are saved on the primary unit, and then these changes are synchronized to the backup units. The FortiManager configuration of the primary unit is also synchronized to the backup units, except for the following settings:

- Hostname

- System time and NTP server

- Backup schedule and backup server settings

- Network settings

- Web proxy settings

- HA settings

- Local certificates

<!-- page 1373 -->

- SNMP

- Mail server

- Syslog server

- SAML SSO settings

- Remote authentication LDAP servers

- Remote authentication LDAP admin users

- FortiCloud account associated with the FortiManager

- FortiGuard database downloaded by FortiManager

- Some FortiGuard settings (FortiManager CM database also known as CMDB)

The following FortiGuard settings **are synchronized** between primary and secondary device:

- Settings under the `config fmupdate service` command to enable or disable services provided by the built-in FDS.

- The *To Be Deployed Version* configured in *FortiGuard > Packages > Receive Status*. This means that the package version selected for deployment on the primary device will persist during a failover event. For more information on the *To Be Deployed Version* setting, see Receive status on page 1040.

Aside from these settings, the backup units always match the primary unit. So if the primary unit fails, a backup unit can be configured to take the place of the primary unit and continue functioning as a standalone FortiManager unit.

While the FortiManager cluster is operating, all backup units in the cluster exchange HA heartbeat packets with the primary unit so the primary unit can verify the status of the backup units and the backup units can verify the status of the primary unit. The HA heartbeat packets use TCP port 5199. HA heartbeat monitoring, as well as FortiManager database and configuration synchronization takes place using the connections between the FortiManager units in the cluster. As part of configuring the primary unit you add peer IPs and peer serial numbers of each of the backup FortiManager units in the cluster. You also add the peer IP of the primary unit and the primary unit serial number to each of the backup units.

Depending on the peer IPs that you use, you can isolate HA traffic to specific FortiManager interfaces and connect those interfaces together so they function as synchronization interfaces between the FortiManager units in the cluster. Communication between the units in the cluster must be maintained for the HA cluster to operate.

The interfaces used for HA heartbeat and synchronization communication can be connected to your network. However, if possible you should isolate HA heartbeat and synchronization packets from your network to save bandwidth.

<!-- page 1374 -->
