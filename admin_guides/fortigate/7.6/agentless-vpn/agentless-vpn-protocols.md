---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN protocols"
pages: [3229, 3230]
---

# Agentless VPN protocols

<!-- page 3229 -->

The following topics provide information about Agentless VPN protocols:

- TLS 1.3 support on page 3229

- SMBv2 support on page 3230

## TLS 1.3 support

FortiOS supports TLS 1.3 for Agentless VPN.

TLS 1.3 support requires IPS engine 4.205 or later and browsers that support TLS 1.3.

**To establish a TLS 1.3 connection to Agentless VPN:**

**1.** Enable TLS 1.3 support using the CLI:

```
config vpn ssl setting
    set ssl-max-proto-ver tls1-3
    set ssl-min-proto-ver tls1-3
end
```

**2.** Configure the Agentless VPN settings. See Agentless VPN for remote users on page 3215. **3.** Configure the firewall policy. See Firewall policy on page 1796. **4.** For Linux clients, ensure OpenSSL 1.1.1a is installed: **a.** Run the following commands in the Linux client terminal:

```
root@PC1:~/tools# openssl
OpenSSL> version
```

If OpenSSL 1.1.1a is installed, the system displays a response like the following:

```
OpenSSL 1.1.1a
                20 Nov 2018
```

**5.** For Linux clients, use OpenSSL with the TLS 1.3 option to connect to Agentless VPN: **a.** Run the following command in the Linux client terminal:

```
#openssl s_client -connect 10.1.100.10:10443 -tls1_3
```

**6.** Ensure the Agentless VPN connection is established with TLS 1.3 using the CLI:

```
# diagnose debug application sslvpn -1
# diagnose debug enable
```

<!-- page 3230 -->
The system displays a response like the following:

```
[207:root:1d]SSL established: TLSv1.3 TLS_AES_256_GCM_SHA384
```

## SMBv2 support

On all FortiGate models, SMBv2 is enabled by default for Agentless VPN.

**To configure SMBv2:**

**1.** Set the minimum and maximum SMB versions.

```
config vpn ssl web portal
    edit portal-name
       set smb-min-version smbv2
       set smb-max-version smbv3
    next
end
```

**2.** Configure the Agentless VPN settings. See Agentless VPN for remote users on page 3215. **3.** Configure the firewall policy. See Firewall policy on page 1796. **4.** Connect to the Agentless VPN web portal, and create an SMB bookmark for the SMBv2 server. **5.** Click the bookmark to connect to the SMBv2 server. **6.** On the FortiGate, use package capture to verify that SMBv2 works:
