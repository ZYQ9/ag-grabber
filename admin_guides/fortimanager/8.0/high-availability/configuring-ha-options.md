---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "High Availability"
title: "Configuring HA options"
pages: [1375, 1392]
---

# Configuring HA options

<!-- page 1375 -->

To configure HA options go to *System Settings > HA*. Use the *Cluster Settings* pane to configure FortiManager units to create an HA cluster or change cluster configuration.

To configure a cluster, set the *Operation Mode* of the primary unit to *Primary* and the modes of the backup units to *Secondary*. Then add the IP addresses and serial numbers of each backup unit to primary unit peer list. The IP address and serial number of the primary unit must be added to each backup unit's HA configuration. The primary unit and all backup units must have the same *Cluster ID* and *Group Password*.

You can connect to the primary unit GUI to work with FortiManager. Using configuration synchronization, you can configure and work with the cluster in the same way as you work with a standalone FortiManager unit.

**FortiManager HA behind a NAT device**

If the FortiManager HA is behind a NAT device while using *Manual Failover Mode*, you must configure the FortiManager management address for the Primary and Secondary device. By configuring the management address setting, FortiManager knows the public IP for Primary and Secondary devices, and can configure it on FortiGate. See Configuring the FortiGate management address on page 150. This is not required when using *VRRP Failover Mode*.

Configure the following settings:

| **Cluster Status** | Monitor FortiManager HA status. See Monitoring HA status on page 1392. |
|---|---|

| **SN** | The serial number of the device. |
|---|---|
| **Mode** | The high availability mode, either *Primary* or *Secondary*. |
| **IP** | The IP address of the device. |
| **Enable** | Shows if the peer is currently enabled. |
| **Module Data** **Synchronized** | Module data synchronized in bytes. |
| **Pending Module** **Data** | Pending module data in bytes. |

> **Cluster Settings**

| **Failover Mode** | Select *Manual* to configure manual failover. When the primary unit fails, you must manually configure one of the secondary units to become the primary unit. The new primary unit will keep its IP address. FortiManager's IP address registered on FortiGate will be automatically changed when the new primary unit is selected. Select *VRRP* to configure automatic failover. When the monitored interface for the primary FortiManager is unreachable or down, HA automatic failover will occur, and the secondary FortiManager will automatically become the primary. |
|---|---|
| **Operation Mode** | Select *Primary* to configure the FortiManager unit to be the primary unit in a cluster. Select *Secondary* to configure the FortiManager unit to be a backup unit in a cluster. Select *Standalone* to stop operating in HA mode. |
| **Peer IP** | Select the peer IP version from the dropdown list, either *IPv4* or *IPv6*. Then, type the IP address of another FortiManager unit in the cluster. For the primary unit you can add up to four Peer IP addresses for up to four backup units. For a backup unit you can only add the IP address of the primary unit. Type the IP address of another FortiManager unit in the cluster. For the primary unit you can add up to four Peer IP addresses for up to four backup units. For a backup unit you can only add the IP address of the primary unit. |
| **Peer SN** | Type the serial number of the FortiManager unit corresponding to the entered IP address. |
| **Cluster ID** | A number between 1 and 64 that identifies the HA cluster. All members of the HA cluster must have the same cluster ID. If you have more than one FortiManager HA cluster on the same network, each HA cluster must have a different cluster ID. The FortiManager GUI browser window title changes to include the cluster ID when FortiManager unit is operating in HA mode. |
| **Group Password** | A password for the HA cluster. All members of the HA cluster must have the same password. If you have more than one FortiManager HA cluster on the same network, each HA cluster must have a different password. The maximum password length is 19 characters. |
| **File Quota** | Enter the file quota, from 2048 to 20480 MB (default: 4096 MB). You cannot configure the file quota for backup units. |
| **Heart Beat Interval** | The time the primary unit waits between sending heartbeat packets, in seconds. The heartbeat interval is also the amount of time that backup units waits before expecting to receive a heartbeat packet from the primary unit. The default heartbeat interval is 10 seconds. The heartbeat interval range is 1 to 255 seconds. You cannot configure the heartbeat interval on the backup units. |
| **Failover Threshold** | This is the number of consecutive missed heartbeats before a peer is considered failed. The default failover threshold is 30. The failover threshold range is 1 to 255. You cannot configure the failover threshold of the backup units. In most cases you do not have to change the heartbeat interval or failover threshold. With default settings, failure is detected after 30 (failover threshold) x 10 (heart beat interval) = 300 seconds; resulting in a failure detection time of 300 seconds or 5 minutes. If the failure detection time is too short, the HA cluster may detect a failure when none has occurred. For example, if the primary unit is very busy it may not respond to HA heartbeat packets in time. In this situation, the backup unit may assume the primary unit has failed when the primary unit is actually just busy. Increase the failure detection time to prevent the backup unit from detecting a failure when none has occurred. If the failure detection time is too long, administrators will be delayed in learning that the cluster has failed. In most cases, a relatively long failure detection time will not have a major effect on operations. But if the failure detection time is too long for your network conditions, then you can reduce the heartbeat interval or failover threshold. |
| **VIP** | Enter the VIP of the FortiManager-HA. This setting can only be configured when the *Failover Mode* is *VRRP*. |
| **VRRP Interface** | Select the VRRP interface. This setting can only be configured when the *Failover Mode* is *VRRP*. |
| **Priority** | Set the priority for this device between 1 (lowest) and 253 (highest). The device with a higher priority will operate as the primary unit when possible. This setting can only be configured when the *Failover Mode* is *VRRP*. |
| **Unicast** | Optionally, toggle this setting *ON* to use Unicast for the VRRP message. This setting can only be configured when the *Failover Mode* is *VRRP*. |
| **Monitored IP** | Configure the monitored IP and interface. You can add additional monitored IPs by clicking the add icon. This setting can only be configured when the *Failover Mode* is *VRRP*. |
| **Download Debug** **Log** | Select to download the HA debug log file to the management computer. |

<!-- page 1376 -->

<!-- page 1377 -->

<!-- page 1378 -->

## General FortiManager HA configuration steps

**1.** Configure the FortiManager units for HA operation:

- Configure the primary unit.

- Configure the backup units. **2.** Change the network configuration so the remote backup unit and the primary unit can communicate with each other. **3.** Connect the units to their networks. **4.** Add basic configuration settings to the cluster:

- Add a password for the admin administrative account.

- Change the IP address and netmask of the port1 interface.

- Add a default route.

## GUI configuration steps

Use the following procedures to configure the FortiManager units for HA operation from the FortiManager unit GUI. It assumes you are starting with three FortiManager units with factory default configurations. The primary unit and the first backup unit are connected to the same network. The second backup unit is connected to a remote network and communicates with the primary unit over the Internet. Sample configuration settings are also shown.

**To configure the primary unit for HA operation:**

**1.** Connect to the primary unit GUI. **2.** Go to *System Settings > HA*. **3.** Configure HA settings. Example HA primary configuration:

| **Failover Mode** | Manual |
|---|---|
| **Operation Mode** | Primary |
| **Peer IP** | 172.20.120.23 |
| **Peer SN** | <serial_number> |
| **Peer IP** | 192.268.34.23 |
| **Peer SN** | <serial_number> |
| **Cluster ID** | 15 |
| **Group Password** | password |
| **File Quota** | 4096 |
| **Heartbeat Interval** | 10 (Keep the default setting.) |
| **Failover Threshold** | 30 (Keep the default setting.) |

**4.** Click *Apply*.

<!-- page 1379 -->

**To configure the backup unit on the same network for HA operation:**

**1.** Connect to the backup unit GUI. **2.** Go to *System Settings > HA*. **3.** Configure HA settings. Example local backup configuration:

| **Failover Mode** | Manual |
|---|---|
| **Operation Mode** | Secondary |
| **Priority** | 5 (Keep the default setting.) |
| **Peer IP** | 172.20.120.45 |
| **Peer SN** | <serial_number> |
| **Cluster ID** | 15 |
| **Group Password** | password |
| **File Quota** | 4096 |
| **Heartbeat Interval** | 10 (Keep the default setting.) |
| **Failover Threshold** | 30 (Keep the default setting.) |

**4.** Click *Apply*.

**To configure a remote backup unit for HA operation:**

**1.** Connect to the backup unit GUI. **2.** Go to *System Settings > HA*. **3.** Configure HA settings. Example remote backup configuration:

| **Failover Mode** | Manual |
|---|---|
| **Operation Mode** | Secondary |
| **Priority** | 5 (Keep the default setting.) |
| **Peer IP** | 192.168.20.23 |
| **Peer SN** | <serial_number> |
| **Cluster ID** | 15 |
| **Group Password** | password |
| **File Quota** | 4096 |
| **Heartbeat Interval** | 10 (Keep the default setting.) |
| **Failover Threshold** | 30 (Keep the default setting.) |

**4.** Click *Apply*.

<!-- page 1380 -->

**To change the network configuration so that the remote backup unit and the primary unit can communicate with each other:**

Configure the appropriate firewalls or routers to allow HA heartbeat and synchronization traffic to pass between the primary unit and the remote backup unit using the peer IPs added to the primary unit and remote backup unit configurations.

HA traffic uses TCP port 5199.

**To connect the cluster to the networks:**

**1.** Connect the cluster units. No special network configuration is required for the cluster. **2.** Power on the cluster units. The units start and use HA heartbeat packets to find each other, establish the cluster, and synchronize their configurations.

**To add basic configuration settings to the cluster:**

Configure the cluster to connect to your network as required.

## Configuring geo-redundant HA with VRRP failover

In the following scenario, HA with VRRP failover is configured for two FortiManager devices in different geographic areas for geo-redundancy using Layer 3.

In this example, FortiManager-A is on the `198.51.100.0/24` subnet and FortiManager-B is on the `203.0.113.0/24` subnet.

<!-- page 1381 -->

This topic includes the following sections:

- Configure geo-redundant FortiManager HA with VRRP failover on page 1381

- Verifying the HA status on page 1382

- Additional FortiManager configuration on page 1382

- Adding a managed FortiGate to the FortiManager cluster on page 1383

- Testing VRRP failover on page 1384

### Configure geo-redundant FortiManager HA with VRRP failover

**To configure geo-redundant HA with VRRP failover:**

**1.** Configure the HA settings on FortiManager-A. **a.** On FortiManager-A, go to *System Settings > HA*. **b.** Configure the *Cluster Settings* as follows, and click *Apply*.

| **Failover Mode** | *VRRP* |
|---|---|
| **Peer IP and Peer SN** | Choose the following: • **IP Type**: `IPv4` • **Peer IP**: Enter the IP address of FortiManager-B (example, `203.0.113.1`) • **Peer SN**: Enter the serial number of the peer device. |
| **VIP** | Enter the VIP address for the cluster (example, `192.0.2.1`). This is a dummy IP and will not be used for deployment or management. The VIP IP **MUST** be identical in all peers. |
| **VRRP Interface** | Choose the VRRP interface (example, `port1`). |
| **Priority** | `200` |
| **Unicast** | On. In Geo-HA it is mandatory to use Unicast as peers will not be in the same Layer2. |

**2.** Configure the HA settings on FortiManager-B. **a.** On FortiManager-B device, go to *System Settings > HA*. **b.** Configure the *Cluster Settings* as follows, and click *Apply*.

| **Failover Mode** | *VRRP* |
|---|---|
| **Peer IP and Peer SN** | Choose the following: • **IP Type**: `IPv4` • **Peer IP**: Enter the IP address of FortiManager-A (example, `198.51.100.1`). • **Peer SN**: Enter the serial number of the peer device. |
| **VIP** | Enter the VIP address for the cluster (example, `192.0.2.1`). |
|  | This is a dummy IP and will not be used for deployment or management. The VIP IP **MUST** be identical in all peers. |
| **VRRP Interface** | Choose the VRRP interface (example, `port1)`. |
| **Priority** | `100` |
| **Unicast** | On. In Geo-HA it is mandatory to use Unicast as peers will not be in the same Layer2. |

<!-- page 1382 -->

### Verifying the HA status

**To verify the HA status:**

**1.** Access both FortiManager-A and FortiManager-B. **2.** Using the GUI, you can view the *HA Status* on the top-right corner of each FortiManager and from *System* *Settings > HA*. **3.** Using the CLI, you can run the following commands to get additional information about the HA status:

| **Command** | **Description** |
|---|---|
| `get system ha-status` | Print the HA status. |
| `diagnose ha stats` | Diagnose the HA status. |
| `diagnose sniffer packet` `<interface> "vrrp"` | Perform a packet sniffer on the port used by the VRRP protocol using "vrrp" as a filter. This command can be used to verify that the advertisements are sent using the preferred method when *Unicast* mode is disabled/enabled. |

### Additional FortiManager configuration

In this scenario, FortiManager is using 2 IP addresses (`198.51.100.1` and `203.0.113.1`) to manage FortiGates. It is a best practice to define all FortiManager IPs that will be used to manage FortiGates so that it is reflected in the FortiGate `config system central-management` settings if FortiGate is added from FortiManager.

**Defining FortiManager IPs:**

- Using the FortiManager CLI, you can run the following configuration:

```
config system admin setting
    set mgmt-fqdn <FQDN_1 | IP_1> <FQDN_2 | IP_2> ... <FQDN_N | IP_N>
end
```

You can add up to a total of 10 IP addresses or FQDNs to the `mgmt-fqdn` attribute.

- For example, in this scenario it will be as follows:

<!-- page 1383 -->

```
config system admin setting
    set mgmt-fqdn 198.51.100.1 203.0.113.1
end
```

### Adding a managed FortiGate to the FortiManager cluster

**To onboard using the FortiManager Device Manager:**

**1.** On FortiManager-A, go to *Device Manager > Device  & Groups > Managed FortiGate*. **2.** Click *Add Device > Discover Device*. **3.** Enable Use Legacy Device Login and enter the device IP Address, User Name, and Password. **4.** Click *Next*, *Next*, and *Import Later*. **5.** Run the `show system central-management` command in the FortiGate CLI to check the management IP addresses:

```
show system central-management
    config system central-management
        set type fortimanager
        set fmg "198.51.100.1" "203.0.113.1"
    end
```

The IP addresses shown should reflect the IP addresses and FQDNs configured in FortiManager under `config system admin setting` as explained in the previous section.

**To onboard using the Central Management connector on FortiGate:**

**1.** On FortiGate, go to *Security Fabric > Fabric Connectors > Central Management*. **2.** Under *IP/Domain*, click the *+* button to add more IP addresses. **3.** Enter all of the FortiManager IP addresses and click *OK*. For example, in this scenario the IPs are `198.51.100.1` and `203.0.113.1`. **4.** You can authorize the device using the dialog from the FortiGate or from the Device Manager on the Primary FortiManager. **5.** Run `show system central-management` in the FortiGate CLI to check the management IP addresses. For example:

```
show system central-management
    config system central-management
        set type fortimanager
        set fmg "198.51.100.1" "203.0.113.1"
    end
```

The IP addresses displayed should match those configured in step 2. **6.** The FortiGate must have the serial number for all FortiManager cluster devices. The FortiGate will attempt to automatically retrieve the serial number of Primary device by establishing a connection based on the specified IP address. You must manually configure the serial number of the secondary FortiManager using the `set serial-number` command on FortiGate. Specifying the IP address of the secondary device is required to prevent interruption of central management in the event of failover.

<!-- page 1384 -->

```
config system central-management
    set serial-number <"FMG_SN_A" "FMG_SN_B">
end
```

### Testing VRRP failover

**To test the failover configuration:**

**1.** On the FortiGate, run the following command in the CLI:

```
get system central-management
```

In the serial-number field, the serial numbers for both FortiManager-A and FortiManager-B are listed. FortiManager-A is listed first because it is currently acting as the Primary device. **2.** In the CLI for FortiManager-A, run `diagnose ha force-vrrp-election` which will trigger failover to the FortiManager with the next highest priority. **3.** Refresh the page and you will notice that the HA status of FortiManager-A becomes Secondary. **4.** Go to FortiManager-B, and confirm that the HA status has changed to Primary. **5.** Enter the following command in the CLI to confirm the status of FortiManager-A. FortiManager-A continues to act as the Secondary device until the next VRRP election occurs.

```
diagnose ha stats
```

**6.** On the FortiGate, run the following command in the CLI.

```
get system central-management
```

In the serial-number field, the serial numbers for both FortiManager-A and FortiManager-B are listed. FortiManager-B will be listed first because it is now acting as the Primary device.

## Configuring geo-redundant HA with VRRP failover with NAT

In the following scenario, HA with VRRP failover is configured for two FortiManager devices in different geographic areas for geo-redundancy using Layer 3.

In this example, FortiManager-A is on the `192.0.2.160/28` subnet and FortiManager-B is on the `192.0.2.176/28` subnet. FortiManager-A has a static NAT to public IP `198.51.100.1`, and FortiManager-B has static NAT to public IP `203.0.113.1`.

The internal FortiGates have internal routing to both FortiManagers using the private IPs `192.0.2.161` and `192.0.2.177` for FortiManager-A and FortiManager-B respectively. External FortiGates can reach the public IPs `198.51.100.1` and `203.0.113.1` for FortiManager-A and FortiManager-B respectively.

<!-- page 1385 -->

This topic includes the following sections:

- Configure geo-redundant FortiManager HA with VRRP failover on page 1385

- Verifying the HA status on page 1386

- Additional FortiManager configuration on page 1387

- Adding a managed FortiGate to the FortiManager cluster on page 1387

- Testing VRRP failover on page 1388

### Configure geo-redundant FortiManager HA with VRRP failover

**To configure geo-redundant HA with VRRP failover:**

**1.** Configure the HA settings on FortiManager-A. **a.** On FortiManager-A, go to *System Settings > HA*. **b.** Configure the *Cluster Settings* as follows, and click *Apply*.

| **Failover Mode** | *VRRP* |
|---|---|
| **Peer IP and Peer SN** | Choose the following: • **IP Type**: `IPv4` • **Peer IP**: Enter the IP address of FortiManager-B (example, `192.0.2.177`) • **Peer SN**: Enter the serial number of the peer device. |
| **VIP** | Enter the VIP address for the cluster (example, `192.0.2.1`). This is a dummy IP and will not be used for deployment or management. The VIP **MUST** be identical in all peers. |
| **VRRP Interface** | Choose the VRRP interface (example, `port1`). |
| **Priority** | `200` |
| **Unicast** | On. In Geo-HA it is mandatory to use Unicast as peers will not be in the same Layer2. |

<!-- page 1386 -->

**2.** Configure the HA settings on FortiManager-B. **a.** On FortiManager-B device, go to *System Settings > HA*. **b.** Configure the *Cluster Settings* as follows, and click *Apply*.

| **Failover Mode** | *VRRP* |
|---|---|
| **Peer IP and Peer SN** | Choose the following: • **IP Type**: `IPv4` • **Peer IP**: Enter the IP address of FortiManager-A (example, `192.0.2.161`). • **Peer SN**: Enter the serial number of the peer device. |
| **VIP** | Enter the VIP address for the cluster (example, `192.0.2.1`). This is a dummy IP and will not be used for deployment or management. The VIP **MUST** be identical in all peers. |
| **VRRP Interface** | Choose the VRRP interface (example, `port1)`. |
| **Priority** | `100` |
| **Unicast** | On. In Geo-HA it is mandatory to use Unicast as peers will not be in the same Layer2. |

### Verifying the HA status

**To verify the HA status:**

**1.** Access both FortiManager-A and FortiManager-B. **2.** Using the GUI, you can view the *HA Status* on the top-right corner of each FortiManager and from *System* *Settings > HA*. **3.** Using the CLI, you can run the following commands to get additional information about the HA status:

| **Command** | **Description** |
|---|---|
| `get system ha-status` | Print the HA status. |
| `diagnose ha stats` | Diagnose the HA status. |
| `diagnose sniffer packet` `<interface> "vrrp"` | Perform a packet sniffer on the port used by the VRRP protocol using "vrrp" as a filter. This command can be used to verify that the advertisements are sent using the preferred method when *Unicast* mode is disabled/enabled. |

<!-- page 1387 -->

### Additional FortiManager configuration

Depending on the scenario, FortiManager can be using either 2 or 4 IP addresses (`192.0.2.161` and `192.0.2.177` for internal FortiGates and `198.51.100.1` and `203.0.133.1` for external FortiGates). It is a best practice to define all FortiManager IPs that will be used to manage FortiGates so that it is reflected in the FortiGate `config system central-management` settings if FortiGate is added from FortiManager.

**Defining FortiManager IPs:**

- Using the FortiManager CLI, you can run the following configuration:

```
config system admin setting
    set mgmt-fqdn <FQDN_1 | IP_1> <FQDN_2 | IP_2> ... <FQDN_N | IP_N>
end
```

You can add up to a total of 10 IP addresses or FQDNs to the `mgmt-fqdn` attribute.

- For example, in this scenario it will be as follows:

```
config system admin setting
    set mgmt-fqdn 192.0.2.161 192.0.2.177 198.51.100.1 203.0.113.1
end
```

### Adding a managed FortiGate to the FortiManager cluster

**To onboard using the FortiManager Device Manager:**

**1.** On FortiManager-A, go to *Device Manager > Device  & Groups > Managed FortiGate*. **2.** Click *Add Device > Discover Device*. **3.** Enable Use Legacy Device Login and enter the device IP Address, User Name, and Password. **4.** Click *Next*, *Next*, and *Import Later*. **5.** Run the `show system central-management` command in the FortiGate CLI to check the management IP addresses:

```
show system central-management
    config system central-management
                set type fortimanager
        set fmg "192.0.2.161" "192.0.2.177" "198.51.100.1" "203.0.113.1"
    end
```

The IP addresses shown should reflect the IP addresses and FQDNs configured in FortiManager under `config system admin setting` as explained in the previous section.

In case of failover, FortiGate will try to reach out to **all IP addresses** configured under `system` `central management` and only the Primary FortiManager will respond.

<!-- page 1388 -->

**To onboard using the Central Management connector on FortiGate:**

**1.** On FortiGate, go to *Security Fabric > Fabric Connectors > Central Management*. **2.** Under *IP/Domain*, click the *+* button to add more IP addresses. **3.** Enter all of the FortiManager IP addresses and click *OK*. For example, in this scenario the external FortiGate devices will use the public IPs `198.51.100.1` and `203.0.113.1`. **4.** You can authorize the device using the dialog from the FortiGate or from the Device Manager on the Primary FortiManager in the root ADOM. **5.** Run `show system central-management` in the FortiGate CLI to check the management IP addresses. For example:

```
show system central-management
    config system central-management
        set type fortimanager
        set fmg "198.51.100.1" "203.0.113.1"
end
```

The IP addresses displayed should match those configured in step 2. **6.** The FortiGate must have the serial number for all FortiManager cluster devices. The FortiGate will attempt to automatically retrieve the serial number of Primary device by establishing a connection based on the specified IP address. You must manually configure the serial number of the secondary FortiManager using the `set serial-number` command on FortiGate. Specifying the IP address of the secondary device is required to prevent interruption of central management in the event of failover.

```
config system central-management
    set serial-number <"FMG_SN_A" "FMG_SN_B">
end
```

### Testing VRRP failover

**To test the failover configuration:**

**1.** On the FortiGate, run the following command in the CLI:

```
get system central-management
```

In the serial-number field, the serial numbers for both FortiManager-A and FortiManager-B are listed. FortiManager-A is listed first because it is currently acting as the Primary device. **2.** In the CLI for FortiManager-A, run `diagnose ha force-vrrp-election` which will trigger failover to the FortiManager with the next highest priority. **3.** Refresh the page and you will notice that the HA status of FortiManager-A becomes Secondary. **4.** Go to FortiManager-B, and confirm that the HA status has changed to Primary. **5.** Enter the following command in the CLI to confirm the status of FortiManager-A. FortiManager-A continues to act as the Secondary device until the next VRRP election occurs.

```
diagnose ha stats
```

**6.** On the FortiGate, run the following command in the CLI.

<!-- page 1389 -->

```
get system central-management
```

In the serial-number field, the serial numbers for both FortiManager-A and FortiManager-B are listed. FortiManager-B will be listed first because it is now acting as the Primary device.

## Certificate best practices for FortiManager HA with VRRP

Modern web browsers no longer use the *Common Name (CN)* field for hostname verification. Instead, they rely exclusively on the Subject Alternative Name (SAN) extension.

This document outlines best practices for deploying GUI certificates in a High Availability (HA) setup using Virtual Router Redundancy Protocol (VRRP), ensuring secure and seamless communication with your FortiManager HA environment.

For steps on configuring and uploading local certificates, refer to the following:

- Local certificates on page 1229

- How to upload and set local certificate to be used in FortiManager.

### Recommended certificate configuration approaches

There are two primary options for configuring certificates for your FortiManager HA with VRRP deployment.

**1.** Option 1: Use a single certificate with comprehensive SAN entries on page 1389. **2.** Option 2: Use distinct certificates for each FortiManager on page 1390.

To illustrate the certificate configurations, the examples below use the following FortiManager HA VRRP setup details:

| **Component** | **IP Type** | **IP Address** | **FQDN** |
|---|---|---|---|
| **FMG1** | Dedicated IP | 10.0.0.1/24 | fmg1.example.com |
| **FMG2** | Dedicated IP | 10.0.0.2/24 | fmg2.example.com |
| **FortiManager HA VRRP** | VIP (Virtual IP) | 10.0.0.100 | fmg_vip.example.com |

### Option 1: Use a single certificate with comprehensive SAN entries

This approach uses one certificate that includes all relevant identities in its SAN extension.

The certificate must contain the following in its SAN entries:

- The FQDN and/or IP address of the VRRP Virtual IP (VIP) address.

- This is required to trust the certificate when you access the FortiManager HA setup using the VRRP VIP address.

- The FQDN and/or IP address of your primary FortiManager.

- In some scenarios, you may need to access the primary FortiManager directly. Including its FQDN and/or IP address here ensures the certificate is trusted for direct access.

- The FQDN and/or IP address of your secondary FortiManager.

<!-- page 1390 -->

- Similarly, you may need to access the secondary FortiManager directly in certain situations. Adding its FQDN and/or IP address ensures the certificate is trusted for direct access.

Since the CN is no longer used for the hostname verification by modern browsers, you can use any name for this field, or simply use the VRRP VIP address.

An example of the certificate configuration would look as follows:

- Shared certificate:

| **Field** | **Value** |
|---|---|
| **CN** | fmg_vip.example.com |
| **SAN** | DNS: fmg_vip.example.com, DNS: fmg1.example.com, DNS: fmg2.example.com |

The certificate configuration can also include the IP addresses in the SAN for broader access if required.

### Option 2: Use distinct certificates for each FortiManager

If your organization's security policies require each FortiManager in the HA setup to have its own unique certificate, you can configure them as follows:

- Primary FortiManager's Certificate SAN

- The FQDN and/or IP address of the primary FortiManager.

- The FQDN and/or IP address of the VRRP VIP address. The CN for this certificate can be set to the FQDN or IP address of the primary FortiManager.

- Secondary FortiManager's Certificate SAN:

- The FQDN and/or IP address of the secondary FortiManager.

- The FQDN and/or IP address of the VRRP VIP address. The CN for this certificate can be set to the FQDN or IP address of the secondary FortiManager.

An example of the certificate configuration would look as follows:

- FMG1 certificate:

| **Field** | **Value** |
|---|---|
| **CN** | fmg1.example.com |
| **SAN** | DNS: fmg_vip.example.com, DNS: fmg1.example.com |

- FMG2 certificate:

| **Field** | **Value** |
|---|---|
| **CN** | fmg2.example.com |
| **SAN** | DNS: fmg_vip.example.com, DNS: fmg2.example.com |

The certificate configuration can also include the FMG2 and FortiManager HA VRRP IP addresses in the SAN for broader access if required.

<!-- page 1391 -->

### Example - Demonstrating CN versus SAN behavior

This example scenario demonstrates that a certificate with the primary FortiManager's FQDN in the CN and the VRRP VIP FQDN in the SAN is only valid for the VIP FQDN. It's not trusted for direct access to the primary FortiManager FQDN. This further emphasizes the need to include all relevant FQDNs and/or IP addresses in the SAN extension for the certificate to be trusted across all access points.

In this example scenario, a certificate is configured as follows:

| **Field** | **Value** |
|---|---|
| **CN** | Primary FortiManager's FQDN |
| **SAN** | VRRP VIP address's FQDN |

Result:

- The certificate is trusted when accessing the FortiManager using:

- The VRRP VIP FQDN (for instance `https://<vip_fqdn>`)

- The certificate is not trusted when accessing the primary FortiManager directly using its FQDN:

- The Primary FortiManager's FQDN (for instance `https://primary_fqdn>`)

<!-- page 1392 -->

Note that in this case, the certificate isn't trusted even though the URL used matches the certificate's CN.

### Additional resources

- Safari: About trusted certificates

- Chrome: Deprecations and removals

- Firefox: Remove commonName matching from certificate hostname verification

- RFC 2818: HTTP Over TLS
