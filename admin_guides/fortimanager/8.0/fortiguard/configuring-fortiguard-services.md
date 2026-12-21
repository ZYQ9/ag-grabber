---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiGuard"
title: "Configuring FortiGuard services"
pages: [1089, 1095]
---

# Configuring FortiGuard services

<!-- page 1089 -->

FortiGuard Management provides a central location for configuring how the FortiManager system accesses the FDN and FDS, including push updates. The following procedures explain how to configure FortiGuard services and configuring override and web proxy servers, if applicable.

If you need to host a custom URL list that are rated by the FortiGate unit, you can import a list using the CLI.

- Enabling push updates

- Enabling updates through a web proxy

- Overriding default IP addresses and ports

- Scheduling updates

- Accessing public FortiGuard web and email filter servers

- Preloading FortiGuard services on page 1094

<!-- page 1090 -->

## Enabling push updates

When an urgent or critical FortiGuard antivirus or IPS signature update becomes available, the FDN can push update notifications to the FortiManager system’s built-in FDS. The FortiManager system then immediately downloads the update.

To use push updates, you must enable both the built-in FDS and push updates. Push update notifications will be ignored if the FortiManager system is not configured to receive them. If TCP port 443 downloads must occur through a web proxy, you must also configure the web proxy connection. See Enabling updates through a web proxy on page 1091.

If push updates must occur through a firewall or NAT device, you may also need to override the default push IP address and port.

For example, overriding the push IP address can be useful when the FortiManager system has a private IP address, and push connections to a FortiManager system must traverse NAT. Normally, when push updates are enabled, the FortiManager system sends its IP address to the FDN; this IP address is used by the FDN as the destination for push messages; however, if the FortiManager system is on a private network, this IP address may be a private IP address, which is not routable from the FDN – causing push updates to fail.

To enable push through NAT, type a push IP address override, replacing the default IP address with an IP address of your choice, such as the NAT device’s external or virtual IP address. This causes the FDN to send push packets to the override IP address, rather than the FortiManager system’s private IP address. The NAT device can then forward the connection to the FortiManager system’s private IP address.

The built-in FDS may not receive push updates if the external IP address of any intermediary NAT device is dynamic (such as an IP address from PPPoE or DHCP). When the NAT device’s external IP address changes, the FortiManager system’s push IP address configuration becomes out-of-date.

**To enable push updates to the FortiManager system:**

**1.** Go to *FortiGuard > Settings*. **2.** Click the arrow to expand *FortiGuard Antivirus and IPS Settings*. See FortiGuard antivirus and IPS settings on page 1065. **3.** Toggle *ON* beside *Allow Push Update*. **4.** If there is a NAT device or firewall between the FortiManager system and the FDN which denies push packets to the FortiManager system’s IP address on UDP port 9443, type the IP Address and/or Port number on the NAT device which will forward push packets to the FortiManager system. The FortiManager system will notify the FDN to send push updates to this IP address and port number.

- *IP Address* is the external or virtual IP address on the NAT device for which you will configure a static NAT or port forwarding.

- *Port* is the external port on the NAT device for which you will configure port forwarding. **5.** Click *Apply*. **6.** If you performed step 4, also configure the device to direct that IP address and/or port to the FortiManager system.

- If you entered a virtual IP address, configure the virtual IP address and port forwarding, and use static NAT mapping.

- If you entered a port number, configure port forwarding; the destination port must be UDP port 9443, the FortiManager system’s listening port for updates.

<!-- page 1091 -->

**To enable push through NAT in the CLI:**

Enter the following commands:

```
config fmupdate fds-setting
       config push-override-to-client
               set status enable
               config announce-ip
                       edit 1
                               set ip <override IP that FortiGate uses to download updates from FortiManager>
                               set port <port that FortiManager uses to send the update announcement>
                       end
               end
       end
```

## Enabling updates through a web proxy

FortiManager supports retrieving FortiGuard updates through a web proxy.

FortiGuard updates through a web proxy are supported only in Tunnel mode. Proxy mode is not supported for FortiGuard updates.

If the proxy requires authentication, you can also specify a user name and password.

FortiManager can only have one proxy server configuration.

**To configure FortiManager web proxy settings using the GUI:**

**1.** Go to *System Settings > Advanced > Miscellaneous Settings*. **2.** Enable *Use Web Proxy*. **3.** Configure the following settings:

| **Proxy Mode** | FortiManager supports web proxy using Tunnel mode. • **Tunnel mode**: Sets up an encapsulated path and forwards packets through it. The FortiManager issues a CONNECT request to the proxy, and the proxy relays the TCP session without terminating it. FDS connections use TLS over TCP/443, but tunnel mode itself is not limited to port 443. • **Proxy mode**: Terminates the connection at the proxy and re- originates it on behalf of the client. This mode does not work for FDS connections because the FortiGuard servers require TCP/443. Proxy mode is not supported for FortiGuard updates. |
|---|---|

> Proxy mode is not supported for FortiGuard updates.

| **Address** | Enter the address of the proxy server, for example `proxy.example.com`. |
|---|---|

<!-- page 1092 -->

| **Port** | Enter the port the proxy server listens on (default = 1080). This is not the destination port used to reach FortiGuard. |
|---|---|
| **User Name** | If authentication is required by the proxy server, provide a user name. |
| **Password** | If authentication is required by the proxy server, provide a password. |

**4.** Click *Apply*.

**To configure FortiManager web proxy settings using the CLI:**

Use the following command in the FortiManager CLI:

```
config system web-proxy
   set status enable
   set mode tunnel
   set address <proxy address>
   set password <passwd>
   set port <integer>
   set username <string>
end
```

For more information about the variables, see the FortiManager CLI Reference.

## Overriding default IP addresses and ports

The FortiManager device’s built-in FDS connects to the FDN servers using default IP addresses and ports. You can override these defaults if you want to use a port or specific FDN server that differs from the default.

**To override default IP addresses and ports:**

**1.** Go to *FortiGuard > Settings*. **2.** If you need to override the default IP address or port for synchronizing with available FortiGuard antivirus and IPS updates, click the arrow to expand *FortiGuard Antivirus and IPS Settings*, then toggle *ON* beside *Use Override Server Address for FortiGate/FortiMail*, *Use Override Server Address for FortiClient*, and/or *Use Override Server Address for FortiNDR*. **3.** If you need to override the FortiManager system’s default IP address or port for synchronizing with available FortiGuard web and email filtering updates, click the arrow to expand *FortiGuard Web Filter and Email Filter* *Settings*, then toggle *ON* beside *Use Override Server Address for FortiClient*, *Use Override Server Address* *for FortiGate/FortiMail*, and/or *Use Override Server Address for GeoIP DB*. **4.** Enter the IP address and/or port number. **5.** Click *Apply*. **6.** (Optional) You can specify the *Server Override Mode* behavior to determine what occurs when FortiManager is unable to reach the specified override server. For more information, see Settings on page 1062.

<!-- page 1093 -->

### FDN port numbers and protocols

Both the built-in FDS and devices use certain protocols and ports to successfully request and receive updates from the FDN or override server. Any intermediary proxies or firewalls must allow these protocols and ports, or the connection will fail.

After connecting to the FDS, you can verify connection status on the FortiGuard Management page. For more information about connection status, see Connecting the built-in FDS to the FDN on page 1082.

## Scheduling updates

Keeping the built-in FDS up-to-date is important to provide current FortiGuard update packages and rating lookups to requesting devices. This is especially true as new viruses, malware, and spam sources pop-up frequently. By configuring a scheduled update, you are guaranteed to have a recent version of database updates.

A FortiManager system acting as an FDS synchronizes its local copies of FortiGuard update packages with the FDN when:

- you manually initiate an update request by selecting *Update Now*

- it is scheduled to poll or update its local copies of update packages

- if push updates are enabled, it receives an update notification from the FDN.

If the network is interrupted when the FortiManager system is downloading a large file, it downloads all files again when the network resumes.

**To schedule antivirus and IPS updates:**

**1.** Go to *FortiGuard > Settings*. **2.** Click the arrow to expand *FortiGuard Antivirus and IPS Settings*; see FortiGuard antivirus and IPS settings on page 1065. **3.** In *Regular Update Schedule*, select the number of hours and minutes of the polling interval. **4.** Click *Apply*.

**To schedule Web Filtering and Email Filter polling:**

**1.** Go to *FortiGuard > Settings*. **2.** Click the arrow to expand *FortiGuard Web Filter and Email Filter Settings*. **3.** In *Regular Update Schedule*, select the number of hours and minutes of the polling interval. **4.** Click *Apply*.

If you have formatted your FortiManager system’s hard disk, polling and lookups will fail until you restore the URL and email filter databases. For more information, see Restoring the URL or antispam database on page 1096.

<!-- page 1094 -->

## Accessing public FortiGuard web and email filter servers

You can configure FortiManager to allow the managed FortiGate units to access public FortiGuard web filter or email filter network servers in the event local FortiGuard web filter or email filter server URL lookups fail. You can specify private servers where the FortiGate units can send URL queries.

**To access public FortiGuard web and email filter servers:**

**1.** Go to *FortiGuard > Settings*. **2.** Click the arrow beside *Override FortiGuard Server (Local FortiManager)*. **3.** Click the add icon next to *Additional number of private FortiGuard servers (excluding this one)*. Select the delete icon to remove entries. **4.** Type the *IP Address* for the server and select its *Time Zone*. **5.** Repeat step 4 as often as required. You can include up to ten additional servers. **6.** Select the additional options to set where the FDS updates come from, and if the managed FortiGate units can access these servers if the local FDS is not available.

- Toggle *ON* beside *Enable Antivirus and IPS update Service for Private Server* if you want the FDS updates to come from a private server.

- Toggle *ON* beside *Enable Web Filter and Email Filter Service for Private Server* if you want the updates to come from a private server.

- Toggle *ON* beside *Allow FortiGates to Access Public FortiGuard Servers when Private Servers are* *Unavailable* if you want the updates to come from public servers in case the private servers are unavailable. **7.** Click *Apply*.

## Preloading FortiGuard services

To ensure that the hosted FortiGuard server can respond quickly to rating queries, and to preserve sufficient disk I/O and CPU resources for management functions, the enabled databases can be preloaded into RAM. Enabling preload results in a significantly higher memory requirement.

When preload is disabled, the rating services use less memory but rely heavily on disk I/O to serve requests. This can result in high I/O wait times, increased CPU usage, and degraded FortiManager performance.

Preload behavior can be controlled individually for each rating service using the following CLI commands:

```
    config fmupdate fgd-setting
    set
      as-preload --- Enable/disable preloading antispam database to memory (default = disable).
      av-preload --- Enable/disable preloading antivirus database to memory (default = disable).
      av2-preload -- Enable/disable preloading outbreak prevention database to memory (default =
  disable).
      fq-preload --- Enable/disable preloading file query database to memory (default = disable).
      iot-preload -- Enable/disable preloading IoT database to memory (default = disable).
      iotv-preload - Enable/disable preloading IoT-Vulnerability database to memory (default =
  disable).
     wf-preload --- Enable/disable preloading the web filter database into memory (default =
disable).
```

<!-- page 1095 -->
Even with all services enabled, it may not always be necessary to preload all databases into memory. This depends on the number of requests from the devices, the specifics of the inspected traffic, and the available storage IOPS.

Preload is enabled by default for WebFilter when memory exceeds 60GB.
