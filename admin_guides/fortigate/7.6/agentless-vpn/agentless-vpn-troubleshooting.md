---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN troubleshooting"
pages: [3339, 3342]
---

# Agentless VPN troubleshooting

<!-- page 3339 -->

The following topics provide information about Agentless VPN troubleshooting:

- Debug commands on page 3339

- Troubleshooting common issues on page 3340

## Debug commands

### Agentless VPN debug command

Use the following diagnose commands to identify Agentless VPN issues. These commands enable debugging of Agentless VPN with a debug level of -1 for detailed results.

```
diagnose debug application sslvpn -1
diagnose debug enable
```

The CLI displays debug output similar to the following:

```
FGT60C3G10002814 # [282:root]SSL state:before/accept initialization (172.20.120.12)
[282:root]SSL state:SSLv3 read client hello A (172.20.120.12)
[282:root]SSL state:SSLv3 write server hello A (172.20.120.12)
[282:root]SSL state:SSLv3 write change cipher spec A (172.20.120.12)
[282:root]SSL state:SSLv3 write finished B (172.20.120.12)
[282:root]SSL state:SSLv3 flush data (172.20.120.12)
[282:root]SSL state:SSLv3 read finished A:system lib(172.20.120.12)
[282:root]SSL state:SSLv3 read finished A (172.20.120.12)
[282:root]SSL state:SSL negotiation finished successfully (172.20.120.12)
[282:root]SSL established: DHE-RSA-AES256-SHA SSLv3 Kx=DH Au=RSA Enc=AES(256) Mac=SHA1
```

<!-- page 3340 -->
### To disable the debug:

```
diagnose debug disable
diagnose debug reset
```

### Remote user authentication debug command

Use the following diagnose commands to identify remote user authentication issues.

```
diagnose debug application fnbamd -1
diagnose debug reset
```

## Troubleshooting common issues

**To troubleshoot no visible Agentless VPN menus in the GUI:**

Enable the feature visibility in the GUI or CLI.

In the GUI:

**1.** Go to *System > Feature Visibility*. **2.** In the *Core Features* section, enable *Agentless VPN*. **3.** Click *Apply*.

In the CLI:

```
config system settings
    set gui-sslvpn enable
end
```

**To troubleshoot no visible Agentless VPN options in the GUI or CLI:**

```
config system global
    set sslvpn-web-mode enable
end
```

**To troubleshoot getting no response from the Agentless VPN URL:**

**1.** Go to *VPN > Agentless VPN Settings*. **a.** Confirm that Agentless VPN is enabled. **b.** Check the Agentless VPN port assignment. **c.** Check the *Restrict Access* setting to ensure the host you are connecting from is allowed. **2.** Go to *Policy > Firewall Policy*. **a.** Check that the policy for Agentless VPN traffic is configured correctly. **b.** Check the URL you are attempting to connect to. It should follow this pattern:

<!-- page 3341 -->

```
https://<FortiGate IP>:<Port>
```

**c.** Check that you are using the correct port number in the URL. Ensure FortiGate is reachable from the computer.

```
ping <FortiGate IP>
```

**d.** Check the browser has *TLS 1.1*, *TLS 1.2*, and *TLS 1.3* enabled.

**To troubleshoot FortiGate connection issues:**

**1.** Check the Release Notes to ensure that the web browser version is compatible with your version of FortiOS. **2.** Check that your browser has TLS 1.1 and TLS 1.2 enabled.

**To troubleshoot Agentless VPN connections shutting down after a few seconds:**

This might occur if there are multiple interfaces connected to the Internet, for example, SD-WAN. This can cause the session to become “dirty”. To allow multiple interfaces to connect, use the following CLI commands.

If you are using a FortiOS 6.0.1 or later:

```
config system interface
  edit <name>
    set preserve-session-route enable
  next
end
```

<!-- page 3342 -->
