---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "FortiGuard"
pages: [606, 611]
---

# FortiGuard

<!-- page 606 -->

This section includes information on FortiGuard for FortiAnalyzer, and includes the following topics:

- Subscribing FortiAnalyzer to FortiGuard on page 606

- Licensing FortiAnalyzer in an air-gap environment on page 607

- Enabling updates through a web proxy on page 610

## Subscribing FortiAnalyzer to FortiGuard

**To keep your FortiAnalyzer threat database up to date:**

- Ensure your FortiAnalyzer can reach FortiGuard at `fds1.fortinet.com`.

- Purchase a FortiGuard Indicators of Compromise Service license and apply that license to the product registration. No change is needed on the FortiAnalyzer side.

<!-- page 607 -->

**To subscribe FortiAnalyzer to FortiGuard:**

**1.** Go to *Dashboards > Status*. **2.** In the *License Information* widget, find the *FortiGuard > Indicators of Compromise Service* field and click *Purchase*. **3.** After purchasing the license, check that the *FortiGuard > Indicators of Compromise Service* is *Licensed* and shows the expiry date.

## Licensing FortiAnalyzer in an air-gap environment

When performing the initial setup of FortiAnalyzer, you are required to register your FortiAnalyzer to FortiCare within 7 days. This registration process typically requires that your device has internet access. See FortiAnalyzer Setup wizard on page 15.

While operating in a closed network or air-gap environment, you must complete this step by uploading the entitlements file through the FortiAnalyzer GUI or CLI.

**To register FortiAnalyzer in an air-gap environment:**

**1.** Request your FortiAnalyzer entitlement file on FortiCloud. **2.** In FortiAnalyzer, disable access to the public FortiGuard Distribution Servers (FDS) using the following CLI commands:

```
config fmupdate publicnetwork
       set status disable
end
```

**3.** Connect to the FortiAnalyzer GUI, and on the FortiAnalyzer login screen, click *Upload License*.

<!-- page 608 -->

**4.** Click *Browse* to select your FortiAnalyzer license or drag-and-drop the license file, and click *OK*.

The license file will be applied, and the FortiAnalyzer will be restarted in order to verify the license. **5.** Upload your entitlement file either through the FortiAnalyzer Setup Wizard or through the FortiAnalyzer CLI. **a. FortiAnalyzer Setup Wizard**: **i.** Sign in to FortiAnalyzer. The FortiAnalyzer Setup Wizard is displayed. **ii.** On the *Register with FortiCare* step, enable the *Import the Entitlement File* toggle. **iii.** Drag-and-drop the entitlement file into the import area, or click *Add File* to select the file location.

<!-- page 609 -->

**iv.** Click *Upload* to upload the entitlement file. **v.** Click *Next* to continue the FortiAnalyzer Setup Wizard. **b. Command line interface**: **i.** Open the FortiAnalyzer CLI. **ii.** Upload the entitlement file using the following command.

```
execute fmupdate <ftp | scp | tftp>
                                     import license <filename> <server> <port>
<directory> <username> <password>
```

The `<port>` variable is only required when connecting to a remote SCP host. The `<directory>`, `<username>`, and `<password>` variables are only required for logging into a FTP server or SCP host to download the file. For more information, see the FortiAnalyzer CLI Reference.

For example:

```
execute fmupdate ftp import license entitlement-file 172.10.1.10 /pub/place user1
password1
This operation will replace the current package!
       Do you want to continue? (y/n)y
       Start getting file from FTP Server...
       Transferred 0.001M of 0.001M in 0:00:00s (0.008M/s)
       FTP transfer is successful.
       Package installation is in process...
       This could take some time.
       Update successfully
```

**6.** When registration is complete, the FortiAnalyzer Setup Wizard shows that the FortiAnalyzer is registered with FortiCare.

<!-- page 610 -->

## Enabling updates through a web proxy

FortiGuard updates through a web proxy are supported only in Tunnel mode. Proxy mode is not supported for FortiGuard updates.

FortiAnalyzer is able to connect to the FDS/FGD server through a web proxy.

You can specify the IP address and port of the proxy server. If the proxy requires authentication, you can also specify a user name and password.

FortiAnalyzer can only have one proxy server configuration.

**To configure FortiAnalyzer web proxy settings using the CLI:**

Use the following command in the FortiAnalyzer CLI:

```
config system web-proxy
   set status enable
   set mode tunnel
   set address <string>
   set password <passwd>
   set port <integer>
   set username <string>
end
```

FDS connections use TLS over TCP/443, but tunnel mode itself is not limited to port 443.

For more information about the variables, see the FortiAnalyzer CLI Reference.

<!-- page 611 -->

This feature cannot be configured in the FortiAnalyzer GUI.
