---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "VPN Manager"
title: "IPsec VPN"
pages: [819, 836]
---

# IPsec VPN

<!-- page 819 -->

IPsec VPN includes the following topics:

- IPsec VPN Communities on page 819

- IPsec VPN gateways on page 828

- Using Map View on page 834

- Monitoring IPsec VPN tunnels on page 836

## IPsec VPN Communities

In the *VPN Management > IPsec VPN Communities* pane, you can create and monitor full-meshed, star, and dial-up IPsec VPN communities. IPsec VPN communities are also sometimes called VPN topologies.

Select *All Communities* from the dropdown in the toolbar to view the community list or select a specific community for the details page for that community.

### Managing IPsec VPN communities

Go to *VPN Manager > IPsec VPN > VPN Communities*.

The following options are available:

| **Install Wizard** | Launch the Install Wizard to install IPsec VPN settings to devices. |
|---|---|
| **Create New** | Create a new VPN community. See Creating IPsec VPN communities on page 820 |
| **Edit** | Edit the selected VPN community. See Editing an IPsec VPN community on page 827. |
| **Clone** | Clone the selected VPN community. |
| **Delete** | Delete the selected VPN community or communities. See Deleting VPN communities on page 827. |
| **Column Settings** | Configure which columns are displayed, or click *Reset to Default* to reset the display to the default columns. |
| **Search** | Enter a search term to search the communities list. |
| **Configure Gateways** | Go to the gateway list for the community. This option is only available from the right-click menu. See IPsec VPN gateways on page 828. |
| **Add Managed Gateway** | Start the *VPN Gateway Setup Wizard*. This option is only available from the right-click menu. See Creating managed gateways on page 828. |

<!-- page 820 -->

### Creating IPsec VPN communities

You can create one or more IPsec VPN communities. An IPsec VPN community is also sometimes called a VPN topology. A *VPN Topology Setup Wizard* is available to help you set up topologies.

After you create the IPsec VPN community, you can create the VPN gateway. See IPsec VPN gateways on page 828.

**To create a new IPsec VPN community:**

**1.** Go to *VPN Manager > IPsec VPN Communities* and click the *All Communities*. **2.** Click *Create New* in the content pane toolbar. The *VPN Topology Setup Wizard* is displayed.

**3.** Enter a name for the topology in the *Name* field. **4.** Optionally, enter a brief description of the topology in the *Description* field. **5.** Choose a topology type: *Full Meshed*, *Star*, or *Dial up*.

- *Full Meshed*: Each gateway has a tunnel to every other gateway.

- *Star*: Each gateway has one tunnel to a central hub gateway.

- *Dial up*: Some gateways, often mobile users, have dynamic IP addresses and contact the gateway to establish a tunnel.

<!-- page 821 -->

**6.** Click *Next*.

**7.** Configure the *Authentication* and *Encryption* information for the topology **8.** Click *Next*. **9.** Configure the *VPN Zone*, *IKE Security Phase 1 Advanced Properties*, *IPsec Security Phase 2 Advanced* *Properties*, and *Advanced Options*. **10.** Click *Next*. **11.** Review the topology information on the *Summary* page, then click *OK* to create the topology. After you have created the VPN topology, you can create managed and external gateways for the topology.

For descriptions of the options in the wizard, see VPN community settings on page 821.

### VPN community settings

The following table describes the options available in the *VPN Topology Setup Wizard* and on the *Edit VPN* *Community* page.

| **Name** | Type a name for the VPN topology. |
|---|---|
| **Description** | Type an optional description. |
| **Choose VPN Topology** | Choose a topology type. Select one of: • *Full Meshed*: Each gateway has a tunnel to every other gateway. • *Star*: Each gateway has one tunnel to a central hub gateway. • *Dial up*: Some gateways, often mobile users, have dynamic IP addresses and contact the gateway to establish a tunnel. |
| **Authentication** | Select *Certificates* or *Pre-shared Key*. When you select *Pre-shared Key*, FortiGate implements the Encapsulated Security Payload (ESP) protocol. Internet Key Exchange (IKE) is performed automatically based on pre-shared keys or X.509 digital certificates. |

| **Certificates** | If you selected *Certificates*, select a certificate template. Fortinet provides several default certificate templates. You can also create certificate templates on the *Device Manager > Provisioning* *Templates > Certificate Templates* pane. |
|---|---|
| **Pre-shared Key** | If you selected *Pre-shared Key*, select *Generate* or *Specify*. When you select *Specify*, type the pre-shared key that the FortiGate unit will use to authenticate itself to the remote peer or dialup client during phase 1 negotiations. You must define the same key at the remote peer or client. The key must contain at least 6 printable characters. For optimum protection against currently known attacks, the key must consist of a minimum of 16 randomly chosen alphanumeric characters. Alternatively, you can select to generate a random pre-shared key. |

| **Encryption** | Define the IKE Profile. Configure IKE Phase 1 and IKE Phase 2 settings. |
|---|---|

| **IKE Security (Phase 1)** **Properties** | Define the Phase 1 proposal settings. |
|---|---|

| **IKE Version** | Select IKE version 1 or 2 (default = 2). For more information about IKE v2, refer to RFC 4306. |
|---|---|
| **Encryption** **Authentication** | Select the encryption and authentication algorithms used to generate keys for protecting negotiations and add encryption and authentication algorithms as required. You need to select at least one combination. The remote peer or client must be configured to use at least one of the proposals that you define. Select one of the following symmetric-key encryption algorithms: • 3DES: Triple-DES, in which plain text is encrypted three times by three keys. • AES128: A 128-bit block Cipher Block Chaining (CBC) algorithm that uses a 128-bit key. • AES128GCM: AES128 Galois/Counter Mode (GCM). • AES192: A 128-bit block Cipher Block Chaining (CBC) algorithm |
|  | that uses a 192-bit key. • AES256: A 128-bit block Cipher Block Chaining (CBC) algorithm that uses a 256-bit key. • AES256GCM • ARIA128: A 128-bit block size that uses a 128-bit key. • ARIA192: A 128-bit block size that uses a 192- bit key. • ARIA256: A 128-bit block size that uses a 256-bit key. • CHACHA20POLY1305: Arbitrary length, 96-bit nonce, and 256- bit key. • DES: Digital Encryption Standard, a 64-bit block algorithm that uses a 56-bit key. • SEED: A 16-round Feistel network with 128-bit blocks and a 128-bit key. Select either of the following authentication message digests to check the authenticity of messages during phase 1 negotiations: • MD5: Message Digest 5, the hash algorithm developed by RSA Data Security. • SHA1: Secure Hash Algorithm 1, which produces a 160-bit message digest. • SHA256: Secure Hash Algorithm 2, which produces a 256-bit message digest. • SHA384: Secure Hash Algorithm 3, which produces a 384-bit message digest. • SHA512: Secure Hash Algorithm 3, which produces a 512-bit message digest. Note: If the encryption is GCM or CHACHA20POLY1305, the authentication options are PRFSHA1, PRFSHA256, PRFSHA384, and PRFSHA512. To specify more combinations, use the *Add* button beside any of the table rows. |
| **Network Overlay** | When network overlay is enabled, FOS allows the creation of VPN IPsec Phase 1 interfaces with the same remote gateway and interface. You can specify the VPN gateway network ID in the *Network* *Overlay ID* field. This setting is only available if the IKE version is set to 2. |

| **IPsec Security (Phase 2)** **Properties** | Define the Phase 2 proposal settings. When you define phase 2 parameters, you can choose any set of phase 1 parameters to set up a secure connection for the tunnel and authenticate the remote peer. Auto Key configuration applies to both tunnel-mode and interface-mode VPNs. |
|---|---|

| **Encryption** **Authentication** | Select the encryption and authentication algorithms used to generate keys for protecting negotiations and add encryption and authentication algorithms as required. |
|---|---|
> You need to select at least one combination. The remote peer or client must be configured to use at least one of the proposals that you define. It is invalid to set both Encryption and Authentication to NULL. Select one of the following symmetric-key encryption algorithms: • 3DES: Triple-DES, in which plain text is encrypted three times by three keys. • AES128: A 128-bit block Cipher Block Chaining (CBC) algorithm that uses a 128-bit key. • AES128GCM: AES128 Galois/Counter Mode (GCM). • AES192: A 128-bit block Cipher Block Chaining (CBC) algorithm that uses a 192-bit key. • AES256: A 128-bit block Cipher Block Chaining (CBC) algorithm that uses a 256-bit key. • AES256GCM • ARIA128: A 128-bit block size that uses a 128-bit key. • ARIA192: A 128-bit block size that uses a 192- bit key. • ARIA256: A 128-bit block size that uses a 256-bit key. • CHACHA20POLY1305: Arbitrary length, 96-bit nonce, and 256- bit key. • DES: Digital Encryption Standard, a 64-bit block algorithm that uses a 56-bit key. • NULL: Do not use an encryption algorithm. • SEED: A 16-round Feistel network with 128-bit blocks and a 128-bit key. Select either of the following authentication message digests to check the authenticity of messages during phase 1 negotiations: • NULL: Do not use a message digest. • MD5: Message Digest 5, the hash algorithm developed by RSA Data Security. • SHA1: Secure Hash Algorithm 1, which produces a 160-bit message digest. • SHA256: Secure Hash Algorithm 2, which produces a 256-bit message digest. • SHA384: Secure Hash Algorithm 3, which produces a 384-bit message digest. • SHA512: Secure Hash Algorithm 3, which produces a 512-bit message digest. Note: If the encryption is GCM or CHACHA20POLY1305, no authentication options can be selected. To specify more combinations, use the Add button beside any of the table rows.
| **VPN Zone** | Select to create VPN zones. When enabled, you can select to create default or custom zones. When disabled, no VPN zones are created. |
|---|---|
| **Create Default Zones** | Select to have default zones created for you. |
| **Use Custom Zone** | Select to choose what zones to create. |

> **IKE Security Phase 1 Advanced Properties**

| **Diffie Hellman** **Group(s)** | Select one or more of the following Diffie-Hellman (DH) groups: *1*, *2*, *5*, *14*, *15*, *16*, *17*, *18*, *19*, *20*, *21*, *27*, *28*, *29*, *30*, *31*. At least one of the DH group settings on the remote peer or client must match one the selections on the FortiGate unit. Failure to match one or more DH groups will result in failed negotiations. Only one DH group is allowed for static and dynamic DNS gateways in aggressive mode. |
|---|---|
| **Exchange Mode** | Select either *Aggressive* or *Main (ID Protection)*. The FortiGate unit and the remote peer or dialup client exchange phase 1 parameters in either *Main (ID Protection)* or *Aggressive* mode. This choice does not apply if you use IKE version 2, which is available only for route-based configurations. • In Main mode, the Phase 1 parameters are exchanged in multiple rounds with encrypted authentication information • In Aggressive mode, the Phase 1 parameters are exchanged in single message with authentication information that is not encrypted. Although Main mode is more secure, you must select Aggressive mode if there is more than one dialup Phase 1 configuration for the interface IP address, and the remote VPN peer or client is authenticated using an identifier local ID). Descriptions of the peer options in this guide indicate whether Main or Aggressive mode is required. |
| **Key Life** | Type the time (in seconds) that must pass before the IKE encryption key expires. When the key expires, a new key is generated without interrupting service. The keylife can be from 120 to 172800 seconds. |
| **Dead Peer** **Detection** | Select this checkbox to reestablish VPN tunnels on idle connections and clean up dead IKE peers if required. You can use this option to receive notification whenever a tunnel goes up or down, or to keep the tunnel connection open when no traffic is being generated inside the tunnel. For example, in scenarios where a dialup client or dynamic DNS peer connects from an IP address that changes periodically, traffic may be suspended while the IP address changes. |

> **IPsec Security Phase 2 Advanced Properties**

| **Diffie Hellman** **Group(s)** | Select one or more of the following Diffie-Hellman (DH) groups: *1*, *2*, *5*, *14*, *15*, *16*, *17*, *18*, *19*, *20*, *21*, *27*, *28*, *29*, *30*, *31*. At least one of the DH group settings on the remote peer or client must match one the selections on the FortiGate unit. Failure to match one or more DH groups will result in failed negotiations. |
|---|---|

<!-- page 822 -->

<!-- page 823 -->

<!-- page 824 -->

<!-- page 825 -->

<!-- page 826 -->

|  | Only one DH group is allowed for static and dynamic DNS gateways in aggressive mode. |
|---|---|
| **Replay detection** | Select to enable or disable replay detection. Replay attacks occur when an unauthorized party intercepts a series of IPsec packets and replays them back into the tunnel. |
| **Perfect forward** **secrecy (PFS)** | Select to enable or disable perfect forward secrecy (PFS). Perfect forward secrecy (PFS) improves security by forcing a new Diffie-Hellman exchange whenever keylife expires. |
| **Key Life** | Select the PFS key life. Select *Second*, *Kbytes*, or *Both* from the dropdown list and type the value in the text field. |
| **Autokey Keep** **Alive** | Select to enable or disable autokey keep alive. The phase 2 SA has a fixed duration. If there is traffic on the VPN as the SA nears expiry, a new SA is negotiated and the VPN switches to the new SA without interruption. If there is no traffic, the SA expires and the VPN tunnel goes down. A new SA will not be generated until there is traffic. The Autokey Keep Alive option ensures that a new SA is negotiated even if there is no traffic so that the VPN tunnel stays up. |
| **Auto-Negotiate** | Select to enable or disable auto-negotiation. |

| **NAT Traversal** | Select the checkbox if a NAT device exists between the local FortiGate unit and the VPN peer or client. The local FortiGate unit and the VPN peer or client must have the same NAT traversal setting (both selected or both cleared) to connect reliably. |
|---|---|
| **Keep-alive Frequency** | If NAT traversal is enabled or forced, type a keep-alive frequency setting (10-900 seconds). |

| **Advanced-Options** | For more information on advanced options, see the *FortiOS CLI* *Reference*. |
|---|---|

| **fcc-enforcement** | Enable or disable FCC enforcement. |
|---|---|
| **inter-vdom** | Enable or disable the inter-vdom setting. |
| **loccalid-type** | Select the local ID type from the dropdown list. Select one of: • *address*: IP Address • *asn1dn*: ASN.1 Distinguished Name • *auto*: Select type automatically • *fqdn*: Fully Qualified Domain name • *keyid*: Key Identifier ID • *user-fqdn*: User Fully Qualified Domain Name |
| **negotiate-timeout** | Enter the negotiation timeout value. The default is 30 seconds. |
| **npu-offload** | Enable (default) or disable offloading of VPN session to a network processing unit (NPU). |

<!-- page 827 -->

### View IPsec VPN community details

The VPN community information pane includes a quick status bar showing the community settings and the list of gateways in the community. Gateways can also be managed from this pane. See IPsec VPN gateways on page 828 for information.

**To view IPsec VPN community details:**

**1.** Go to *VPN Manager > IPsec VPN Communities* and select a community. The community information pane opens.

**2.** Select *All Communities* from the dropdown to return to the VPN community list.

### Editing an IPsec VPN community

To edit a VPN community, you must be logged in as an administrator with sufficient privileges. The community name and topology cannot be edited.

**To edit IPsec VPN communities:**

**1.** Go to *VPN Manager > IPsec VPN Communities*. **2.** Do one of the following

- Right-click on a community, and select *Edit* from the menu.

- Select a community, and click *Edit* in the toolbar. The *Edit IPsec VPN Community* page is displayed. **3.** Edit the settings as required, and then select *OK* to apply the changes.

For descriptions of the settings, see VPN community settings on page 821.

### Deleting VPN communities

To delete a VPN community or communities, you must be logged in as an administrator with sufficient privileges.

**To delete VPN communities:**

**1.** Go to *VPN Manager > IPsec VPN Communities*. **2.** Do one of the following:

- Select a community then click *Delete* from the menu.

- Right-click on a community then click *Delete* in the toolbar.

<!-- page 828 -->

**3.** Select *OK* in the confirmation box to delete the VPN community or communities.

## IPsec VPN gateways

A VPN gateway functions as one end of a VPN tunnel. It receives incoming IPsec packets, decrypts the encapsulated data packets, then passes the data packets to the local network. It also encrypts, encapsulates, and sends the IPsec data packets to the gateway at the other end of the VPN tunnel.

The IP address of a VPN gateway is usually the IP address of the network interface that connects to the Internet. You can also define a secondary IP address for the interface, and use that address as the local VPN gateway address, so that your existing setup is not affected by the VPN settings.

Once you have created the IPsec VPN topology, you can create managed and external gateways.

### Managing VPN gateways

Go to *VPN Manager > IPsec VPN Communities*, then right-click a community to configure or add managed gateways for the selected community.

When *Configure Gateways* is selected for a community from the right-click menu, the following options are available.

| **Create New** | Create a new managed or external gateway. See Creating managed gateways on page 828 and Creating external gateways on page 833 for more information. |
|---|---|
| **Edit** | Edit the selected gateway. See Editing an IPsec VPN gateway on page 834. |
| **Delete** | Delete the selected gateway or gateways. See Deleting VPN gateways on page 834. |
| **Column Settings** | Configure which columns are displayed, or click *Reset to Default* to reset the display to the default columns. |
| **Search** | Enter a search term to search the gateway list. |
| **More** | Select *More > Clone* to clone a gateway. |

### Creating managed gateways

The settings available when creating a managed gateway depend on the VPN topology type, and how the gateway is configured.

Managed gateways are managed by FortiManager in the current ADOM. Devices in a different ADOM can be treated as external gateways. VPN configuration must be handled manually by the administrator in that ADOM. See Creating external gateways on page 833.

<!-- page 829 -->

**To create a managed gateway:**

**1.** Go to *VPN Manager > IPsec VPN Communities*. **2.** Right-click a community, and click *Add Managed Gateway*. The *VPN Gateway Setup Wizard* opens.

**3.** Proceed through the five pages of the wizard, filling in the following values as required, then click *OK* to create the managed gateway.

| **Protected Subnet** | Select a protected subnet from the drop-down list. |
|---|---|
| **Role** | Select the role of this gateway: *Hub* or *Spoke*. This option is only available for star and dial up VPN topologies. |
| **Device** | Select a *Device* or *Device Group* from the drop-down list. |
| **Default VPN Interface** | Select the interface to use for this gateway from the drop-down list. |
| **Hub-to-Hub Interface** | Select the interface to use for hub to hub communication. This is required if there are multiple hubs. This option is only available for star and dial up topologies with the role set to *Hub*. |
| **Local Gateway** | Enter the local gateway IP address. |
| **Local ID** | Enter a local ID. |
| **Routing** | Select the routing method: *Manual (via Device Manager)*, or *Automatic*. |
| **Summary Network(s)** | Select the network from the dropdown list and select the priority. Click the add icon to add more entries. This option is only available for star and dial up topologies with the role set to *Hub*. |
| **Peer Type** | Select one of the following: • *Accept any peer ID* • *Accept this peer ID*: Enter the peer ID in the text field • *Accept a dialup group*: Select a group from the drop-down list • *Accept peer*: Select a peer from the dropdown list • *Accept peer group*: Select a peer group from the drop-down list A Local ID is an alphanumeric value assigned in the Phase 1 configuration. The local ID of a peer is called a Peer ID. The Local ID or peer ID can be used to uniquely identify one end of a VPN tunnel, enabling a more secure connection. If you have multiple VPN tunnels negotiating, this ensures the proper remote and local ends connect. When you configure the ID on your end, it is your local ID. When the remote end connects to you, they see it as your peer ID. If you are debugging a VPN connection, the local ID is part of the VPN negotiations. You can use it to help troubleshoot connection problems. The default configuration is to accept all local IDs (peer IDs). If your local ID is set, the remote end of the tunnel must be configured to accept your ID. This option is only available for dial up topologies. |
| **XAUTH Type** | Select the XAUTH type: *Disable*, *PAP Server*, *CHAP Server*, or *AUTO* *Server*. This option is only available for dial up topologies. |

| **User Group** | Select the authentication user group from the dropdown list. This field is available when *XAUTH Type* is set to *PAP Server*, *CHAP* *Server*, or *AUTO Server*. When the FortiGate unit is configured as an XAuth server, enter the user group to authenticate remote VPN peers. The user group can contain local users, LDAP servers, and RADIUS servers. The user group must be added to the FortiGate configuration before the group name can be cross referenced. |
|---|---|

| **Enable IKE Configuration** **Method ("mode config")** | Select to enable or disable IKE configuration method. This option is only available for dial up topologies. |
|---|---|
| **Enable IP Assignment** | Select to enable or disable IP assignment. This option is only available for dial up topologies. When the role is set to *Hub*, this option is only available when *Enable IKE Configuration Method* is on. |

| **IP Assignment** **Mode** | Select the IP assignment mode: *Range* or *User Group*. This option is only available for dial up topologies with the role set to *Hub* and *Enable IP Assignment* turned on. |
|---|---|

<!-- page 830 -->

<!-- page 831 -->

| **IP Assignment** **Type** | Select the IP assignment type: *IP* or *Subnet*. This option is only available for dial up topologies with the role set to *Hub* and *Enable IP Assignment* turned on. |
|---|---|
| **IPv4 Start IP** | Enter the IPv4 start IP address. This option is only available for dial up topologies with the role set to *Hub* and *Enable IP Assignment* turned on. |
| **IPv4 End IP** | Enter the IPv4 end IP address. This option is only available for dial up topologies with the role set to *Hub* and *Enable IP Assignment* turned on. |
| **IPv4 Netmask** | Enter the IPv4 netmask. This option is only available for dial up topologies with the role set to *Hub* and *Enable IP Assignment* turned on. |

| **Add Route** | Select to enable or disable adding a route for this gateway. This option is only available for dial up topologies. |
|---|---|
| **DNS Server #1 to #3** | Enter the DNS server IP addresses to provide IKE Configuration Method to clients. This option is only available for dial up topologies with the role set to *Hub* and either *Enable IKE Configuration Method* turned on, or *DNS Service* is set to *Specify*. |
| **WINS Server #1 and #2** | Enter the WINS server IP addresses to provide IKE Configuration Method to clients. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned on. |
| **IPv4 Split include** | Select the address or address group from the dropdown list. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned on. |
| **Exclusive IP Range** | Enter the start and end IP addresses of the exclusive IP address range. Click the add icon to add more entries. This option is only available for dial up topologies with the role set to *Hub* and either *Enable IKE Configuration Method* and *Enable IP Assignment* turned on, or *Enable IKE Configuration Method* turned off. |
| **DHCP Server** | Select to enable or disable DHCP server. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* is off. |
| **Default Gateway** | Enter the default gateway IP address. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned off. |
| **DNS Service** | Select *Use System DNS setting* to use the system's DNS settings, or *Specify* to specify DNS servers #1 to #3. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned off. |
| **Netmask** | Enter the netmask. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned off. |
| **IPsec Lease Hold** | Enter the IPsec lease hold time. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned off. |
| **Auto-Configuration** | Select to enable or disable automatic configuration. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned off. |
| **DHCP Server IP Range** | Enter the start and end IP addresses of the DHCP server range. Click the add icon to add more entries. This option is only available for dial up topologies with the role set to *Hub* and *Enable IKE Configuration Method* turned off. |
| **Advanced Options** |  |

| **authpasswd** | Enter the XAuth client password for the FortiGate. |
|---|---|
| **authusr** | Enter the XAuth client user name for the FortiGate. |
| **banner** | Enter the banner value. Specify the message to send to IKE Configuration Method clients. Some clients display this message to users. |
| **dns-mode** | Select the DNS mode from the dropdown list: • *auto*: Assign DNS servers in the following order: **a.** Servers assigned to interfaces by DHCP **b.** Per-VDOM assigned DNS servers **c.** Global DNS servers • *manual*: Use the DNS servers specified in *DNS Server #1 to #3*. |
| **domain** | Enter the domain value. |
| **public-ip** | Enter the public IP address. Use this field to configure a VPN with dynamic interfaces. The value is the dynamically assigned PPPoE address that remains static and does not change over time. |
| **route-overlap** | Select the route overlap method from the dropdown list: *allow*, *use-new*, or *use-old*. |
| **spoke-zone** | Select a spoke zone from the dropdown list. |
| **unity-support** | Enable or disable unity support. |
| **vpn-interface-** **priority** | Set the VPN gateway interface priority. The default value is 1. |
| **vpn-zone** | Select a VPN zone from the dropdown list. |

<!-- page 832 -->

<!-- page 833 -->

### Creating external gateways

External gateways are not managed by the FortiManager device.

**To create an external gateway:**

**1.** Go to *VPN Manager > IPsec VPN Communities*. **2.** Right-click a community, and click *Configure Gateways*. **3.** Click *Create New > External Gateway*.

**4.** **5.** Configure the following settings, then click *OK* to create the external gateway:

| **Role** | Select either *HUB* or *Spoke*. This option is only available for star and dial up VPN topologies. |
|---|---|
| **Gateway Name** | Enter the gateway name. |
| **Gateway IP** | Select the gateway IP address from the dropdown list. |
| **Hub IP** | Select the hub IP address from the dropdown list. This option is only available for star and dial up topologies with the role set to *Hub*. |
| **Create Phase2 per** **Protected Subnet Pair** | Toggle the switch to *On* to create a phase2 per protected subnet pair. |
| **Routing** | Select the routing method: *Manual (via Device Manager*, or *Automatic*. This option is only available for full meshed and star topologies. |
| **Peer Type** | Select one of the following: • *Accept any peer ID* • *Accept this peer ID*: Enter the peer ID in the text field • *Accept a dialup group*: Select a group from the dropdown list A Local ID is an alphanumeric value assigned in the Phase 1 configuration. The local ID of a peer is called a Peer ID. The Local ID or peer ID can be used to uniquely identify one end of a VPN tunnel, enabling a more secure connection. If you have multiple VPN tunnels negotiating, this ensures the proper remote and local ends connect. |
|  | When you configure the ID on your end, it is your local ID. When the remote end connects to you, they see it as your peer ID. If you are debugging a VPN connection, the local ID is part of the VPN negotiations. You can use it to help troubleshoot connection problems. The default configuration is to accept all local IDs (peer IDs). If your local ID is set, the remote end of the tunnel must be configured to accept your ID. This option is only available for dial up topologies. |
| **Protected Subnet** | Select a protected subnet from the list. You can add multiple subnets. |
| **Local Gateway** | Enter the local gateway IP address. |

<!-- page 834 -->

### Editing an IPsec VPN gateway

To edit a VPN gateway, you must be logged in as an administrator with sufficient privileges. The gateway role and device (if applicable) cannot be edited.

**To edit IPsec VPN communities:**

**1.** Go to *VPN Manager > IPsec VPN Communities*. **2.** Right-click on a community, and click *Configure Gateways*. **3.** Select *Edit* from the menu, or select the gateway then click *Edit* in the toolbar. The *Edit VPN Gateway* pane opens. **4.** Edit the settings as required, and then select *OK* to apply the changes.

### Deleting VPN gateways

To delete a VPN gateway or gateways, you must be logged in as an administrator with sufficient privileges.

**To delete VPN gateways:**

**1.** Go to *VPN Manager > IPsec VPN Communities*. **2.** Right-click on a community, and click *Configure Gateways*. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Select *OK* in the confirmation box to delete the gateway or gateways.

## Using Map View

The *IPsec VPN Map* pane shows IPsec VPN connections on an interactive world map (Google Maps). Select a specific community from the tree menu to show only that community's tunnels.

<!-- page 835 -->

Hovering the cursor over a connection will highlight the connection and show the gateway, ADOM, and city names for each end of the tunnel.

The following options are available:

| **Topology View** | The topology view shows the configured VPN gateways. See IPsec VPN gateways on page 828. |
|---|---|
| **Traffic View** | The traffic view shows network traffic through the tunnels between protected subnets. |
| **Show Table** | Select to show the connection table on the bottom of the pane. In the topology view, this option is only available when a specific community is selected. • The topology table shows the VPN gateway list and toolbar, with a column added for location. See Managing VPN gateways on page 828 for information. • The traffic table shows the same information and options as the *Monitor* tab. See Monitoring IPsec VPN tunnels on page 836 for information. You can filter the VPN monitor table view. For example, you can use the greater than (>) or less than (<) signs on the incoming/outgoing bandwidth columns. |

> You can filter the VPN monitor table view. For example, you can use the greater than (>) or less than (<) signs on the incoming/outgoing bandwidth columns.

| **Show Tunnel Down Only** | Select to show only tunnels that are currently down. This option is only available on the traffic view. |
|---|---|

<!-- page 836 -->

| **Refresh** | Click to refresh the map view, or click the down arrow and select a refresh rate from the dropdown menu. |
|---|---|

If necessary, the location of a device can be manually configured when editing the device; see Editing device information on page 172.

## Monitoring IPsec VPN tunnels

Go to *VPN Manager > IPsec VPN Communities*, right-click a community and click *Monitor*.

**To bring tunnels up or down:**

**1.** Go to *VPN Manager > IPsec VPN Communities*. **2.** Right-click on a community and select *Monitor*. **3.** Find and select the tunnel or tunnels that you need to bring up or down in the list. **4.** Click *Bring Tunnel Up* or *Bring Tunnel Down* from the toolbar or right-click menu **5.** Select *OK* in the confirmation dialog box to apply the change.
