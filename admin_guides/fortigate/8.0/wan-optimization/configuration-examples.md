---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "WAN optimization"
title: "Configuration examples"
pages: [5522, 5542]
---

# Configuration examples

<!-- page 5522 -->

The following pages are used in the WAN optimization configuration examples demonstrated in the subsequent sections:

- *WAN Opt. & Cache > Profiles*: Configure the default WAN optimization profile to optimize HTTP traffic on client side.

- *WAN Opt. & Cache > Peers*: Change the *Host ID* and add *Peer Host ID* and *IP address* on both client and server side.

- *WAN Opt. & Cache > Authentication Groups*: Add an authentication group for the authentication purpose on both client and server side. (Optional)

- *Policy & Objects > Firewall Policy*: Add a WAN optimization firewall policy on the client side or on both client and server side depending on the WAN optimization configuration. See the examples for more information.

<!-- page 5523 -->

A WAN optimization firewall policy is a firewall policy running in *Proxy-based* inspection mode with *WAN Optimization* enabled. A WAN optimization firewall policy cannot be configured with inspection mode set to *Flow-based*.

The following topics provide instructions on different WAN optimization configuration examples:

- Manual (peer-to-peer) WAN optimization configuration example on page 5523

- Active-passive WAN optimization configuration example on page 5528

- Secure tunneling configuration example on page 5533

- Testing and troubleshooting the configuration on page 5539

## Manual (peer-to-peer) WAN optimization configuration example

Please ensure that the Prerequisites on page 5506 are met before proceeding with the configuration example.

See Manual (peer to peer) configurations on page 5516 for conceptual information.

<!-- page 5524 -->

This example configuration includes a client-side FortiGate unit called Client-Fgt with a WAN IP address of 172.20.34.12. This unit is in front of a network with IP address 172.20.120.0. The server-side FortiGate unit is called Server-Fgt with a WAN IP address of 192.168.30.12. This unit is in front of a web server network with IP address 192.168.10.0.

This example customizes the default WAN optimization profile on the client-side FortiGate unit and adds it to the WAN optimization firewall policy. You can also create a new WAN optimization profile.

### General configuration steps

This section breaks down the configuration for this example into smaller procedures:

**1.** Configure the client-side FortiGate unit:

- Add peers.

- Configure the default WAN optimization profile to optimize HTTP traffic.

- Add a manual WAN optimization firewall policy. **2.** Configure the server-side FortiGate unit:

- Add peers.

- Add a WAN optimization proxy policy.

### Configuring manual WAN optimization from the GUI

Use the following steps to configure the example configuration from the GUI:

**To configure the client-side FortiGate unit:**

**1.** Go to *WAN Opt. & Cache > Peers* and change the *Host ID* of the client-side FortiGate unit: **a.** Click *Change*. The *Host ID* pane opens. **b.** Enter a new *Host ID*:

| **Host ID** | Client-Fgt |
|---|---|

**c.** Click *OK*. **2.** Create the server-side FortiGate unit peer: **a.** Select *Create New*. The *New WAN Optimization Peer* opens. **b.** Configure the following settings:

| **Peer Host ID** | Server-Fgt |
|---|---|

<!-- page 5525 -->

| **IP address** | 192.168.30.12 |
|---|---|

**c.** Click *OK*. **3.** Go to *WAN Opt. & Cache > Profiles* and edit the default profile: **a.** Select the default profile and click *Edit*. **b.** Under *Protocol Options*, edit *HTTP*. **c.** Set *Status* to *Enable* and click *Apply*. **d.** Click *OK*. **4.** Go to *Policy & Objects > Firewall Policy* to add a manual WAN optimization firewall policy to the client-side FortiGate unit that accepts traffic to be optimized: **a.** Click *Create New*. **b.** Enter a *Name* and configure the following settings:

| **Incoming Interface** | port2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**c.** Set *Inspection Mode* to *Proxy-based*. **d.** Enable *WAN Optimization* and configure the following settings:

| **WAN Optimization** | Manual |
|---|---|
| **Profiles** | default |
| **Peers** | Server-Fgt |

**e.** Click *OK* to save the policy.

**To configure the server-side FortiGate unit:**

**1.** Go to *WAN Opt. & Cache > Peers* and change the *Host ID* of the server-side FortiGate unit: **a.** Click *Change*. The *Host ID* pane opens. **b.** Enter a new *Host ID*:

| **Host ID** | Server-Fgt |
|---|---|

**c.** Click *OK*. **2.** Create the client-side FortiGate unit peer: **a.** Select *Create New*. The *New WAN Optimization Peer* opens. **b.** Configure the following settings:

<!-- page 5526 -->

| **Peer Host ID** | Client-Fgt |
|---|---|
| **IP address** | 172.20.34.12 |

**c.** Click *OK*. **3.** Enter the following CLI command to add a WAN optimization proxy policy to accept WAN optimization tunnel connections:

```
config firewall proxy-policy
    edit 0
        set proxy wanopt
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

### Configuring basic WAN optimization from the CLI

Use the following steps to configure the example configuration from the CLI.

**To configure the client-side FortiGate unit:**

**1.** Change the Host ID of the client-side FortiGate:

```
config wanopt settings
    set host-id Client-Fgt
end
```

**2.** Add the Host ID of the server-side FortiGate:

```
config wanopt peer
    edit Server-Fgt
        set ip 192.168.30.12
    next
end
```

**3.** Edit the *default* WAN optimization profile and enable HTTP WAN optimization:

```
config wanopt profile
    edit default
        config http
            set status enable
        end
    next
end
```

**4.** Add a WAN optimization firewall policy to accept the traffic to be optimized:

<!-- page 5527 -->

```
config firewall policy
    edit 0
        set srcintf port2
        set dstintf port3
        set srcaddr all
        set dstaddr all
        set action accept
        set service ALL
        set schedule always
        set inspection-mode proxy
        set wanopt enable
        set wanopt-profile default
        set wanopt-detection off
        set wanopt-peer Server-Fgt
    next
end
```

When you set the detection mode to off, the policy becomes a manual mode WAN optimization firewall, which is reflected on the GUI.

**To configure the server-side FortiGate unit:**

**1.** Change the Host ID of the server-side FortiGate:

```
config wanopt settings
    set host-id Server-Fgt
end
```

**2.** Add the Host ID of the client-side FortiGate:

```
config wanopt peer
    edit Client-Fgt
        set ip 172.20.34.12
    next
end
```

**3.** Add a WAN optimization proxy policy:

```
config firewall proxy-policy
    edit 0
        set proxy wanopt
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

<!-- page 5528 -->
## Active-passive WAN optimization configuration example

Please ensure that the Prerequisites on page 5506 are met before proceeding with the configuration example.

See Active-passive configurations on page 5516 for conceptual information.

This example configuration includes a client-side FortiGate unit called Client-Fgt with a WAN IP address of 172.30.120.1. This unit is in front of a network with IP address 172.20.120.0. The server-side FortiGate unit is called Server-Fgt and has a WAN IP address of 192.168.20.1. This unit is in front of a web server network with IP address 192.168.10.0.

### General configuration steps

This section breaks down the configuration for this example into smaller procedures:

**1.** Configure the client-side FortiGate unit:

- Add peers.

- Add a WAN optimization profile to optimize CIFS, FTP, and HTTP traffic.

- Add an active WAN optimization firewall policy. **2.** Configure the server-side FortiGate unit:

- Add peers.

- Add a passive WAN optimization firewall policy.

- Add a WAN optimization proxy policy.

### Configuring active-passive WAN optimization from the GUI

Use the following steps to configure the example configuration from the GUI.

**To configure the client-side FortiGate unit:**

**1.** Go to *WAN Opt. & Cache > Peers* and change the *Host ID* of the client-side FortiGate unit: **a.** Click *Change*. The *Host ID* pane opens. **b.** Enter a new *Host ID*:

| **Host ID** | Client-Fgt |
|---|---|

<!-- page 5529 -->

**c.** Click *OK*. **2.** Create the server-side FortiGate unit peer: **a.** Select *Create New*. The *New WAN Optimization Peer* opens. **b.** Configure the following settings:

| **Peer Host ID** | Server-Fgt |
|---|---|
| **IP address** | 192.168.20.1 |

**c.** Click *OK*. **3.** Go to *WAN Opt & Cache > Profiles* to add a WAN optimization profile to optimize CIFS, HTTP, and FTP traffic: **a.** Select *Create New*. **b.** Enter the profile name:

| **Name** | Custom-wan-opt-pro |
|---|---|

**c.** In the *Protocol Options* section: **i.** Edit *CIFS*. **ii.** Set *Status* to *Enable*. **iii.** Click *Apply*. **iv.** Repeat these steps to edit and enable *FTP* and *HTTP*. **d.** Click *OK*. **4.** Go to *Policy & Objects > Firewall Policy* to add an active WAN optimization firewall policy: **a.** Click *Create New*. **b.** Enter a *Name* and configure the following settings:

| **Incoming Interface** | port2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | HTTP FTP SMB |
| **Action** | ACCEPT |

**c.** Set *Inspection Mode* to *Proxy-based*. **d.** Enable WAN optimization and configure the following settings:

| **WAN Optimization** | Active |
|---|---|
| **Profile** | Custom-wan-opt-pro |

**e.** Click *OK*.

<!-- page 5530 -->

**To configure the server-side FortiGate unit:**

**1.** Go to *WAN Opt. & Cache > Peers* and change the *Host ID* of the server-side FortiGate unit: **a.** Click *Change*. The *Host ID* pane opens. **b.** Enter a new *Host ID*:

| **Host ID** | Server-Fgt |
|---|---|

**c.** Click *OK*. **2.** Create the client-side FortiGate unit peer: **a.** Select *Create New*. The *New WAN Optimization Peer* opens. **b.** Configure the following settings:

| **Peer Host ID** | Client-Fgt |
|---|---|
| **IP address** | 172.30.120.1 |

**c.** Click *OK*. **3.** Go to *Policy & Objects > Firewall Policy* to add a passive WAN optimization firewall policy: **a.** Click *Create New*. **b.** Enter a *Name* and configure the following settings:

| **Incoming Interface** | port4 |
|---|---|
| **Outgoing Interface** | port5 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**c.** Set *Inspection Mode* to *Proxy-based*. **d.** Enable *WAN Optimization* and configure the following settings:

| **WAN Optimization** | Passive |
|---|---|
| **Passive Option** | Default |

**e.** Click *OK*. **4.** Add a WAN optimization proxy policy from the CLI:

```
config firewall proxy-policy
    edit 0
        set proxy wanopt
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

<!-- page 5531 -->
### Configuring basic active-passive WAN optimization from the CLI

Use the following steps to configure the example configuration from the CLI.

**To configure the client-side FortiGate unit:**

**1.** Change the Host ID of the client-side FortiGate:

```
config wanopt settings
    set host-id Client-Fgt
end
```

**2.** Add the Host ID of the server-side FortiGate:

```
config wanopt peer
    edit Server-Fgt
        set ip 192.168.20.1
    next
end
```

**3.** Add a WAN optimization profile to optimize CIFS, HTTP, and FTP traffic:

```
config wanopt profile
    edit Custom-wan-opt-pro
        config cifs
            set status enable
        end
        config http
            set status enable
        end
        config ftp
            set status enable
        end
    next
end
```

**4.** Add an active WAN optimization firewall policy:

```
config firewall policy
    edit 0
        set srcintf port2
        set dstintf port3
        set srcaddr all
        set dstaddr all
        set action accept
        set service HTTP FTP SMB
        set schedule always
        set inspection-mode proxy
        set wanopt enable
        set wanopt-detection active
        set wanopt-profile Custom-wan-opt-pro
    next
end
```

<!-- page 5532 -->
**To configure the server-side FortiGate unit:**

**1.** Change the Host ID of the server-side FortiGate:

```
config wanopt settings
    set host-id Server-Fgt
end
```

**2.** Add the Host ID of the client-side FortiGate:

```
config wanopt peer
    edit Client-Fgt
        set ip 172.30.120.1
    next
end
```

**3.** Add a passive WAN optimization firewall policy:

```
config firewall policy
    edit 0
        set srcintf port4
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set service ALL
        set schedule always
        set inspection-mode proxy
        set wanopt enable
        set wanopt-detection passive
        set wanopt-passive-opt default
    next
end
```

**4.** Add a WAN optimization proxy policy:

```
config firewall proxy-policy
    edit 0
        set proxy wanopt
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

<!-- page 5533 -->
## Secure tunneling configuration example

Please ensure that the Prerequisites on page 5506 are met before proceeding with the configuration example.

See Secure tunneling on page 5511 for conceptual information.

This example configuration includes a client-side FortiGate unit called Client-Fgt with a WAN IP address of 172.30.120.1. This unit is in front of a network with IP address 172.20.120.0. The server-side FortiGate unit is called Server-Fgt and has a WAN IP address of 192.168.20.1. This unit is in front of a web server network with IP address 192.168.10.0.

### General configuration steps

This section breaks down the configuration for this example into smaller procedures:

**1.** Configure the client-side FortiGate unit:

- Add peers.

- Add an authentication group.

- Add an active WAN optimization firewall policy. **2.** Configure the server-side FortiGate unit:

- Add peers.

- Add the same authentication group.

- Add a passive WAN optimization firewall policy.

- Add a WAN optimization proxy policy.

### Configuring WAN optimization with secure tunneling from the GUI

Use the following steps to configure the example configuration from the GUI.

<!-- page 5534 -->

**To configure the client-side FortiGate unit:**

**1.** Go to *WAN Opt. & Cache > Peers* and change the *Host ID* of the client-side FortiGate unit: **a.** Click *Change*. The *Host ID* pane opens. **b.** Enter a new *Host ID*:

| **Host ID** | Client-Fgt |
|---|---|

**c.** Click *OK*. **2.** Create the server-side FortiGate unit peer: **a.** Select *Create New*. The *New WAN Optimization Peer* opens. **b.** Configure the following settings:

| **Peer Host ID** | Server-Fgt |
|---|---|
| **IP address** | 192.168.20.1 |

**c.** Click *OK*. **3.** Go to *WAN Opt. & Cache > Authentication Groups* to add the authentication group to be used for secure tunneling: **a.** Click *Create New* and configure the following settings:

| **Name** | Auth-Secure-Tunnel |
|---|---|
| **Authentication Method** | Pre-shared key |
| **Pre-shared key** | ******** |
| **Accept peer(s)** | Defined Peers Only |

**b.** Click *OK*. **4.** Go to *WAN Opt. & Cache > Profiles* to add a WAN optimization profile that enables secure tunneling and includes the authentication group: **a.** Click *Create New*. **b.** Enter a *Name*:

| **Name** | Secure-wan-opt-pro |
|---|---|

**c.** Enable *Authentication group*:

| **Authentication group** | Auth-Secure-Tunnel |
|---|---|

**d.** In the *Protocol Options* section, edit *HTTP*: **i.** Set *Status* to *Enable*. **ii.** Click *Apply*. **iii.** Set *SSL Secure Tunneling* to *Enable*. **iv.** Click *Apply*. **e.** Click *OK*. **5.** Go to *Policy & Objects > Firewall Policy* to add an active WAN optimization firewall policy: **a.** Click *Create New*. **b.** Enter a *Name* and configure the following settings:

<!-- page 5535 -->

| **Incoming Interface** | port2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | HTTP |
| **Action** | ACCEPT |

**c.** Set *Inspection Mode* to *Proxy-based*. **d.** Enable *WAN Optimization* and configure the following settings:

| **WAN Optimization** | Active |
|---|---|
| **Profile** | Secure-wan-opt-pro |

**e.** Click *OK*.

**To configure the server-side FortiGate unit:**

**1.** Go to *WAN Opt. & Cache > Peers* and change the *Host ID* of the server-side FortiGate unit: **a.** Click *Change*. The *Host ID* pane opens. **b.** Enter a new *Host ID*:

| **Host ID** | Server-Fgt |
|---|---|

**c.** Click *OK*. **2.** Create the client-side FortiGate unit peer: **a.** Select *Create New*. The *New WAN Optimization Peer* opens. **b.** Configure the following settings:

| **Peer Host ID** | Client-Fgt |
|---|---|
| **IP address** | 172.30.120.1 |

**c.** Click *OK*. **3.** Go to *WAN Opt. & Cache > Authentication Groups* to add the authentication group to be used for secure tunneling: **a.** Click *Create New* and configure the following settings:

| **Name** | Auth-Secure-Tunnel |
|---|---|
| **Authentication Method** | Pre-shared key |
| **Pre-shared key** | ******** |
| **Accept peer(s)** | Defined Peers Only |

**b.** Click *OK*. **4.** Go to *Policy & Objects > Firewall Policy* to add an passive WAN optimization firewall policy:

<!-- page 5536 -->

**a.** Click *Create New*. **b.** Enter a *Name* and configure the following settings:

| **Incoming Interface** | port4 |
|---|---|
| **Outgoing Interface** | port5 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**c.** Set *Inspection Mode* to *Proxy-based*. **d.** Enable *WAN Optimization* and configure the following settings:

| **WAN Optimization** | Passive |
|---|---|
| **Passive Option** | Default |

**e.** Click *OK*. **5.** Add a WAN optimization proxy policy from the CLI:

```
config firewall proxy-policy
    edit 0
        set proxy wanopt
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

### Configuring WAN optimization with secure tunneling from the CLI

Use the following steps to configure the example configuration from the CLI.

**To configure the client-side FortiGate unit:**

**1.** Change the Host ID of the client-side FortiGate:

```
config wanopt settings
    set host-id Client-Fgt
end
```

**2.** Add the Host ID of the server-side FortiGate:

<!-- page 5537 -->

```
config wanopt peer
    edit Server-Fgt
        set ip 192.168.20.1
    next
end
```

**3.** Add a new authentication group to be used for secure tunneling:

```
config wanopt auth-group
    edit Auth-Secure-Tunnel
        set auth-method psk
        set peer-accept defined
        set psk ********
    next
end
```

**4.** Add a WAN optimization profile that enabled secure tunneling and includes the authentication group, enables HTTP protocol optimization, and enables secure tunneling for HTTP traffic:

```
config wanopt profile
    edit Secure-wan-opt-pro
        set auth-group Auth-Secure-Tunnel
        config http
            set status enable
            set secure-tunnel enable
        end
    next
end
```

**5.** Add an active WAN optimization firewall policy that enables secure tunneling:

```
config firewall policy
    edit 0
        set srcintf port2
        set dstintf port3
        set srcaddr all
        set dstaddr all
        set action accept
        set service HTTP
        set schedule always
        set inspection-mode proxy
        set wanopt enable
        set wanopt-detection active
        set wanopt-profile Secure-wan-opt-pro
    next
end
```

<!-- page 5538 -->
**To configure the server-side FortiGate unit:**

**1.** Change the Host ID of the server-side FortiGate:

```
config wanopt settings
    set host-id Server-Fgt
end
```

**2.** Add the Host ID of the client-side FortiGate:

```
config wanopt peer
    edit Client-Fgt
        set ip 172.30.120.1
    next
end
```

**3.** Add an authentication group to be used for secure tunneling:

```
config wanopt auth-group
    edit Auth-Secure-Tunnel
        set auth-method psk
        set peer-accept defined
        set psk ********
    next
end
```

**4.** Add a passive WAN optimization firewall policy:

```
config firewall policy
    edit 0
        set srcintf port4
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set service ALL
        set schedule always
        set inspection-mode proxy
        set wanopt enable
        set wanopt-detection passive
        set wanopt-passive-opt default
    next
end
```

**5.** Add a WAN optimization proxy policy:

```
config firewall proxy-policy
    edit 0
        set proxy wanopt
        set dstintf port5
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

<!-- page 5539 -->
## Testing and troubleshooting the configuration

To test the configuration attempt, start a web browsing session between the client network and the web server network. For example, from a PC on the client network browse to the IP address of a web server on the web server network, for example http://192.168.10.13. Even though this address is not on the client network, you should be able to connect to this web server over the WAN optimization tunnel.

If you can connect, the *WAN Opt. Monitor* widget should show the protocol that has been optimized (in this case HTTP) and the *Peer Monitor* widget displays the *Peer* information. To add the *WAN Opt. Monitor* and the *Peer* *Monitor*, go to *Dashboard > Status > Add Widget > WAN Opt. & Cache* and add *WAN Opt. Monitor* and *Peer* *Monitor*. See Monitoring performance on page 5517 for more information.

If you cannot connect, try the following to diagnose the problem:

- Review your configuration and make sure all details such as address ranges, peer names, and IP addresses are correct.

- Check routing on the FortiGate units and on the client and web server networks to make sure packets can be forwarded as required. The FortiGate units must be able to communicate with each other, routing on the client network must allow packets destined for the web server network to be received by the client-side FortiGate unit, and packets from the server-side FortiGate unit must be able to reach the web servers. See Routing concepts on page 644 for more information.

You can use `get` and `diagnose` commands to display information about how WAN optimization is operating.

### Example output

The command output for the client-side FortiGate unit shows 10 tunnels all created by the manual WAN optimization configuration:

```
# diagnose wad tunnel list
Tunnel: id=100 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=100 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=348 bytes_out=384
Tunnel: id=99 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=99 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=348 bytes_out=384
Tunnel: id=98 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=98 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=348 bytes_out=384
Tunnel: id=39 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=39 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=1068 bytes_out=1104
Tunnel: id=7 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=7 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=1228 bytes_out=1264
Tunnel: id=8 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=8 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=1228 bytes_out=1264
Tunnel: id=5 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=5 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=1228 bytes_out=1264
Tunnel: id=4 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=4 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=1228 bytes_out=1264
Tunnel: id=1 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=1 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=1228 bytes_out=1264
Tunnel: id=2 type=manual
vd=0 shared=no uses=0 state=2
peer name=Server-Fgt id=2 ip=192.168.30.12
SSL-secured-tunnel=no auth-grp=
bytes_in=1228 bytes_out=1264
Tunnels total=10 manual=10 auto=0
```

<!-- page 5540 -->
The command output shows three tunnels all created by the active-passive WAN optimization configuration:

```
# diagnose wad tunnel list
Tunnel: id=22 type=auto
    vd=0 shared=no uses=1 state=2
    peer name=Server-Fgt id=42 ip=192.168.20.1 (best guess)
    SSL-secured-tunnel=no auth-grp=
    bytes_in=56693 bytes_out=10831
Tunnel: id=24 type=auto
    vd=0 shared=no uses=1 state=2
    peer name=Server-Fgt id=44 ip=192.168.20.1 (best guess)
    SSL-secured-tunnel=no auth-grp=
    bytes_in=14833 bytes_out=3896
Tunnel: id=26 type=auto
    vd=0 shared=no uses=1 state=2
    peer name=Server-Fgt id=46 ip=192.168.20.1 (best guess)
    SSL-secured-tunnel=no auth-grp=
    bytes_in=481 bytes_out=176
Tunnels total=3 manual=0 auto=3
```

<!-- page 5541 -->
The command output shows a tunnel created by active passive WAN optimization configuration with secure tunneling:

```
# diagnose wad tunnel list
Tunnel: id=3 type=auto
    vd=0 shared=no uses=1 state=2
    peer name=Server-Fgt id=49 ip=192.168.20.1 (best guess)
    SSL-secured-tunnel=yes auth-grp=Auth-Secure-Tunnel
    bytes_in=95810 bytes_out=39597
Tunnels total=1 manual=0 auto=1
```

Unlike manual mode, for active-passive configurations, each session will negotiate an active-passive tunnel so an open session is required the display the corresponding output above. For example, continuous data transfer such as uploading or downloading will display tunnel output in the active-passive configuration, which is in contrast to manual mode where tunnels are always open and ready to use.

<!-- page 5542 -->
