---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "TR-069 (CWMP) and FortiGate as managed CPE"
pages: [4568, 4575]
---

# TR-069 (CWMP) and FortiGate as managed CPE

<!-- page 4568 -->

FortiGate 70F/71F supports the TR-069 CPE WAN Management Protocol (CWMP), allowing the device to function as a Customer Premises Equipment (CPE) that is managed by an Auto-Configuration Server (ACS). This feature enables remote provisioning, configuration, firmware management, and lifecycle operations of FortiGate devices from a central ACS server.

Prior to this feature, FortiGate did not support TR-069 CWMP. CPE management was not possible through an ACS server, and customers had to manage FortiGate devices individually or through FortiManager.

The implementation follows the TR-069 protocol suite defined by the Broadband Forum, using SOAP/HTTP for the communication channel between the CPE (FortiGate) and the ACS. FortiGate initiates periodic inform sessions to the ACS, and the ACS can in turn issue connection requests back to the FortiGate for push operations such as configuration or firmware image transfer, reboot, and factory reset.

## CLI syntax

The core CWMP configuration is managed under `config system cwmp`.

```
config system cwmp
    set acs-url http://172.16.200.169:7547
    set username admin
    set password ******
    set connection-request-username admin
    set connection-request-password ******
    set periodic-inform-interval 60
    set local-interface "wan1"
    set status enable
end
```

| **Parameter** | **Description** |
|---|---|
| acs-url <URL string> | URL of the Auto-Configuration Server (ACS) that manages this CPE, for example, http://<ip>:<port>. |
| username <string> | Username used to authenticate the CPE to the ACS (maps to the `ACScwmp.authcredential`). |
| password <string> | Password used to authenticate the CPE to the ACS. |
| connection-request-username <string> | Username used when the ACS sends a connection request to the CPE for push operations, such as remote management, file push, and so on. Maps to the `ACScwmp.connectionRequestAuthcredential`. |
| connection-request-password <string> | Password used when the ACS sends a connection request to the CPE. |
| periodic-inform-interval <integer> | Interval between periodic inform sessions sent from the CPE to the ACS, in seconds (60–96400, default = 300). |
| **Parameter** | **Description** |
| local-interface <interface name string> | The FortiGate interface used as the local endpoint for CWMP communication. Must be an interface with `cwmp` enabled in `allowaccess`. |
| status | Enable/disable the CWMP feature globally (default = disable). |

<!-- page 4569 -->

The CWMP service must also be permitted on an interface through the `allowaccess` setting of config system interface.

```
config system interface
    edit <interface>
        ...
        set allowaccess {... | cwmp |
...}
        ...
    next
end
```

## Scope and limitations

- This feature is initially available on FortiGate 70F and 71F models.

- The CWMP feature is disabled by default and must be manually enabled.

- Only interfaces with `cwmp` present in `allowaccess` can be selected as the `local-interface`.

- The ACS username and password pair (for CPE to ACS authentication) and the connection-request username and password pair (for ACS to CPE push operations) are separate credentials and must each match the corresponding setting on the ACS server.

## Example 1: Configuring FortiGate as CPE managed by GenieACS

This example demonstrates a FortiGate-71F acting as a CPE managed by a GenieACS server. The FortiGate connects to the ACS, authenticates, and participates in periodic inform sessions, allowing the ACS to reboot, factory-reset, push configuration, or push firmware images to the device.

Prerequisites:

- A reachable ACS server (GenieACS in this example) listening on the configured URL and port.

- Network reachability between the FortiGate local-interface and the ACS server.

<!-- page 4570 -->

**To configure FortiGate as CPE for an ACS server:**

**1.** Enable CWMP access on the WAN interface:

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.16.200.16 255.255.255.0
        set allowaccess ping https ssh http telnet cwmp
        set type physical
        set role wan
        set snmp-index 1
    next
end
```

**2.** Configure and enable CWMP to allow FortiGate to connect to the GenieACS server:

```
config system cwmp
    set acs-url http://172.16.200.169:7547
    set username admin
    set password ******
    set connection-request-username admin
    set connection-request-password ******
    set periodic-inform-interval 60
    set local-interface "wan1"
    set status enable
end
```

The `username` and `password` pair authenticates FortiGate to the ACS (matching the ACS `cwmp.auth` credential). The `connection-request-username` and `connection-request-password` are used when the ACS sends a connection request back to the FortiGate for push operations (matching the ACS `cwmp.connectionRequestAuth` credential). Once enabled, the FortiGate automatically connects to the ACS. The ACS GUI displays the FortiGate IP, serial number, product name, and manufacturer correctly:

- IP: 172.16.200.16

- Serial Number: FGT71FTK22002240

- Product Class: FortiGate-71F

- Manufacturer: Fortinet

<!-- page 4571 -->

**Results / output**

With CWMP enabled and the periodic inform interval set to 60 seconds, the FortiGate initiates periodic inform sessions to the ACS. The debug output confirms the CPE registering with the ACS, reporting device identity (manufacturer, OUI, product class, serial number), and the connection request URL:

```
13:50:06-cwmp_event_add[50]:EVENT: added '2 PERIODIC' (id=120, cmd_key='')
13:50:06-start_cwmp_session[390]:SESSION: pending event[0] = '2 PERIODIC' (id=120)
13:50:06-start_cwmp_session[393]:SESSION: starting with 1 pending event(s)
13:50:06-cwmp_get_parameter_values[308]:FortiOS GPV request: 'Device.DeviceInfo.SoftwareVersion'
13:50:06-cwmp_get_parameter_values[328]:FortiOS GPV: Device.DeviceInfo.SoftwareVersion =
'FortiGte-71f v8.0.1,build0222b0222,260725 (interim) (Debug)'
13:50:06-cwmp_get_parameter_values[308]:FortiOS GPV request: 'Device.DeviceInfo.ProvisioningCode'
13:50:06-cwmp_get_parameter_values[328]:FortiOS GPV: Device.DeviceInfo.ProvisioningCode = ''
13:50:06-start_cwmp_session[431]:Start session
13:50:06-icwmp_http_client_init[113]:ACS url: http://172.16.200.169:7547
13:50:06-cwmp_schedule_rpc[166]:cwmp_schedule_rpc: processing rpc type 1
13:50:06-cwmp_schedule_rpc[175]:Preparing the Inform RPC message to send to the ACS
13:50:06-cwmp_rpc_acs_prepare_message_inform[491]:INFORM: event[0] = '2 PERIODIC' (id=120, cmd_
key='')
13:50:06-cwmp_rpc_acs_prepare_message_inform[495]:INFORM: preparing Inform with 1 event(s)
13:50:06-get_connection_request_url[132]:ConnectionRequestURL using CMDB IP 172.16.200.16 for wan1
13:50:06-get_connection_request_url[172]:ConnectionRequestURL built: http://172.16.200.16:7547/
(iface=wan1, ioctl_ip=172.16.200.16)
13:50:06-cwmp_schedule_rpc[182]:Send the Inform RPC message to the ACS
```

## Example 2: Verifying CWMP status and available local interfaces

This example shows how to verify the default CWMP state, enable the feature, and list the interfaces that have CWMP access enabled so they can be selected as the local-interface.

**To verify CWMP status and available local interfaces:**

**1.** Verify the CWMP status:

- With CWMP in its default, disabled state, the configuration is empty:

```
FGT71F (Interim)# show system cwmp
config system cwmp
end
```

- The full default configuration shows all parameters including masked defaults:

```
FGT71F (Interim)# show full-configuration system cwmp
config system cwmp
    set password ******
    set connection-request-password ******
    set periodic-inform-interval 300
    set local-interface ''
    set status disable
end
```

<!-- page 4572 -->
- The runtime status confirms CWMP is disabled by default:

```
FGT71F (Interim)# get system cwmp
acs-url
                            :
username
                            :
password
                            : *
connection-request-username :
connection-request-password: *
periodic-inform-interval
                            : 300
local-interface
                            :
status
                            : disable
```

**2.** Enable CWMP:

```
config system cwmp
    set status enable
end
```

**3.** Enable CWMP in `allowaccess` on the interfaces you want to use. This example shows cwmp enabled on wan1.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.16.200.16 255.255.255.0
        set allowaccess ping https ssh http telnet cwmp
        set type physical
        set role wan
        set snmp-index 1
    next
end
```

**4.** List the interfaces available for selection as the local-interface:

```
FGT71F (cwmp) (Interim)# set local-interface
<string>
            please input string value
internal2
                interface
internal3
                interface
wan1
        interface
```

Any of the listed interfaces (internal2, internal3, wan1) can be used because they have `cwmp` enabled in their `allowaccess`. For example, internal3:

```
FGT71F (Interim)# show system interface internal3
config system interface
    edit "internal3"
        set vdom "root"
        set allowaccess ping cwmp
        set status down
        set type physical
        set snmp-index 6
    next
end
```

<!-- page 4573 -->
## Example 3: Adjusting the periodic inform interval

This example shows how to change the periodic inform interval from its default of 300 seconds to 60 seconds and verify the change in the debug output.

**To adjust the periodic inform interval:**

```
config system cwmp
    set acs-url http://172.16.200.169:7547
    set periodic-inform-interval 60
    set local-interface "wan1"
    set status enable
end
```

**Results / output**

With debug enabled, the periodic inform interval can be observed in the cwmpd debug output. Before the change, the interval is the default 300 seconds:

```
10:51:50-initiate_cwmp_periodic_session_feature[650]:Init periodic inform: periodic_inform time =
      44034, interval = 300
```

After applying the `set periodic-inform-interval 60` change, the new interval takes effect on the next session:

```
10:53:22-get_global_config[1008]:CWMP CONFIG (CMDB) - acs url: http://172.16.200.169:7547
10:53:22-get_global_config[1014]:CWMP CONFIG (CMDB) - acs username: admin
10:53:22-get_global_config[1020]:CWMP CONFIG (CMDB) - acs password: ***
10:53:22-get_global_config[1025]:CWMP CONFIG (CMDB) - periodic interval: 60
10:53:22-get_global_config[1029]:CWMP CONFIG (CMDB) - periodic enable: 1
10:53:22-get_global_config[1032]:CWMP CONFIG (CMDB) - cpe enable: 1
10:53:22-get_global_config[1049]:CWMP CONFIG (CMDB) - connection request username: fortios
10:53:22-get_global_config[1057]:CWMP CONFIG (CMDB) - connection request password: ***
10:53:22-initiate_cwmp_periodic_session_feature[650]:Init periodic inform: periodic_inform time =
44034, interval = 60
```

## Troubleshooting

**To enable CWMP debug:**

```
diagnose debug application cwmpd -1
```

<!-- page 4574 -->
Debug messages remain active for 30 minutes by default.

**Example output: successful periodic session**

A healthy periodic inform session with the ACS shows the event being added, the session starting, parameter values being queried, the Inform RPC being prepared and sent, and the InformResponse being received:

```
13:50:06-cwmp_event_add[50]:EVENT: added '2 PERIODIC' (id=120, cmd_key='')
13:50:06-start_cwmp_session[390]:SESSION: pending event[0] = '2 PERIODIC' (id=120)
13:50:06-start_cwmp_session[393]:SESSION: starting with 1 pending event(s)
13:50:06-cwmp_get_parameter_values[308]:FortiOS GPV request: 'Device.DeviceInfo.SoftwareVersion'
13:50:06-cwmp_get_parameter_values[328]:FortiOS GPV: Device.DeviceInfo.SoftwareVersion =
'FortiGte-71f v8.0.1,build0222b0222,260725 (interim) (Debug)'
13:50:06-start_cwmp_session[431]:Start session
13:50:06-icwmp_http_client_init[113]:ACS url: http://172.16.200.169:7547
13:50:06-cwmp_schedule_rpc[166]:cwmp_schedule_rpc: processing rpc type 1
13:50:06-cwmp_schedule_rpc[175]:Preparing the Inform RPC message to send to the ACS
13:50:06-cwmp_rpc_acs_prepare_message_inform[491]:INFORM: event[0] = '2 PERIODIC' (id=120, cmd_
key='')
13:50:06-cwmp_rpc_acs_prepare_message_inform[495]:INFORM: preparing Inform with 1 event(s)
13:50:06-get_connection_request_url[132]:ConnectionRequestURL using CMDB IP 172.16.200.16 for wan1
13:50:06-get_connection_request_url[172]:ConnectionRequestURL built: http://172.16.200.16:7547/
(iface=wan1, ioctl_ip=172.16.200.16)
13:50:06-cwmp_schedule_rpc[182]:Send the Inform RPC message to the ACS
13:50:06-cwmp_schedule_rpc[186]:Get the InformResponse message from the ACS
13:50:06-cwmp_schedule_rpc[166]:cwmp_schedule_rpc: processing rpc type 2
13:50:06-cwmp_schedule_rpc[175]:Preparing the GetRPCMethods RPC message to send to the ACS
13:50:06-cwmp_schedule_rpc[182]:Send the GetRPCMethods RPC message to the ACS
```

**Example output: CPE cannot connect to the ACS server**

If the FortiGate cannot reach the ACS, the debug output shows a connection failure with a libcurl error, the session ending in error, and a scheduled retry:

```
14:25:49-icwmp_http_send_message[374]:libcurl: (7) Failed to connect to 172.16.200.168 port 7547
after 2997 ms: Could not connect to server
14:25:49-cwmp_schedule_rpc[242]:RPC Failed
14:25:49-start_cwmp_session[447]:CWMP session error: 3
14:25:49-start_cwmp_session[453]:End session
14:25:49-schedule_session_retry[371]:Retry session, retry count = 4, retry in 58s
14:25:49-run_session_end_func[739]:Handling end session with: (0)
14:25:49-get_global_config[1008]:CWMP CONFIG (CMDB) - acs url: http://172.16.200.168:7547
14:25:49-get_global_config[1025]:CWMP CONFIG (CMDB) - periodic interval: 300
14:25:49-get_global_config[1029]:CWMP CONFIG (CMDB) - periodic enable: 1
14:25:49-get_global_config[1032]:CWMP CONFIG (CMDB) - cpe enable: 1
14:25:49-cwmp_root_cause_event_bootstrap[126]:EVENT: triggering 0 BOOTSTRAP (ACS URL changed,
old=http://172.16.200.169:7547, new=http://172.16.200.168:7547)
14:25:49-start_cwmp_session[524]:Waiting the next session
```

<!-- page 4575 -->
