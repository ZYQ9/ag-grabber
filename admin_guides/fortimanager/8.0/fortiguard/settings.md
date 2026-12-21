---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiGuard"
title: "Settings"
pages: [1062, 1079]
---

# Settings

<!-- page 1062 -->

*FortiGuard > Settings* provides a central location for configuring and enabling your FortiManager system’s built-in FDS as an FDN override server.

By default, this option is enabled. After configuring FortiGuard and configuring your devices to use the FortiManager system as their FortiGuard server, you can view overall and per device statistics on FortiGuard service benefits.

To operate in a closed network, disable communication with the FortiGuard server. See Operating as an FDS in a closed network on page 1082.

<!-- page 1063 -->

| **Enable Communication with** **FortiGuard Server** | When toggled *OFF*, you must manually upload packages, databases, and licenses to your FortiManager. See Operating as an FDS in a closed network on page 1082. |
|---|---|
| **Communication with** **FortiGuard Server** | Select *Servers Located in the US Only* to limit communication to FortiGuard servers located in the USA. Select *Global Servers* to communicate with servers anywhere. |
| **Enable Antivirus and IPS** **Service** | The *Enable Antivirus and IPS Service* feature allows FortiManager to download the latest antivirus and intrusion prevention (IPS) updates from FortiGuard to ensure that FortiManager has the most up-to-date packages available locally. When toggled *ON*, you can select which version(s) for each supported platform to download updates for. Supported platforms include *FortiGate*, *FortiAnalyzer*, *FortiMail*, *FortiSandbox*, *FortiClient*, *FortiDeceptor*, *FortiTester*, and *FortiNDR*. This allows FortiManager to retrieve these packages from FortiGuard without the need for a real device to request the packages or be managed by the FortiManager. Downloaded AV/IPS packages can be provided to devices in one of the following ways: • Provided to managed devices when FortiManager is operating as the FortiGuard distribution server (FDS). See Configuring devices to use the built-in FDS on page 1080. • Provided to an offline FortiManager from an internet-facing FortiManager using cascade mode. See Configure a FortiManager without Internet connectivity to access a local FortiManager as FDS on page 1085 and • Manually exported from an internet-facing FortiManager and imported on an offline FortiManager in a closed network. See Operating as an FDS in a closed network on page 1082. |
| **Enable Web Filter and** **Service** | Toggle *ON* to enable web filter services. When uploaded to FortiManager, the Web Filter database version is displayed. |
| **Enable Email Filter Service** | Toggle *ON* to enable email filter services. When uploaded to FortiManager, the Email Filter databases versions are displayed. |
| **Server Override Mode** | Select *Strict (Access Override Server Only)* or *Loose (Allow Access Other* *Servers)* override mode. Override server addresses can be used to specify a port or specific FDN server address that FortiManager will use when retrieving updates for a service from FortiGuard. For example, when *Use Override Server Address for FortiClient* is enabled in *FortiGuard AntiVirus and IPS Settings*, FortiManager will use the specified override server to get AV/IPS updates for FortiClient from FortiGuard. The *Server Override Mode* setting determines FortiManager's behavior when an override server cannot be reached. The following options are available: • *Loose (Allow Access Other Servers)*: The FortiManager will attempt to access the override server using the IP address and port provided, and will fallback to use the default FortiGuard server if it is unable to do so. This is the default setting which allows for some resilience in cases where the override server is unreachable. • *Strict (Access Override Server Only)*: The FortiManager will attempt to access the override server strictly using the IP address and port provided. If the override server is unreachable, FortiManager will not retrieve the update. When strict mode is selected, you must configure the override servers in FortiManager, otherwise the server list is empty. For more information on setting server overrides, see Overriding default IP addresses and ports on page 1092. |
| **FortiGuard Antivirus and IPS** **Settings** | Configure antivirus and IPS settings. See FortiGuard antivirus and IPS settings on page 1065. |
| **FortiGuard Web Filter and** **Email Filter Settings** | Configure web and email filter settings. See FortiGuard web and email filter settings on page 1066. |
| **Override FortiGuard Server** **(Local FortiManager)** | Configure web and email filter settings. See Override FortiGuard server (Local FortiManager) on page 1067. |
| **Download Prioritization** | Configure the download priority by product or package. See Download prioritization on page 1075. |

<!-- page 1064 -->

<!-- page 1065 -->

### FortiGuard antivirus and IPS settings

In this section you can enable settings for FortiGuard Antivirus and IPS settings.

The following settings are available:

| **Use Override Server Address** **for FortiClient** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiClient device’s FortiGuard services, see Overriding default IP addresses and ports on page 1092. |
|---|---|
| **Use Override Server Address** **for FortiGate/FortiMail** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiGate/FortiMail device’s FortiGuard services, see Overriding default IP addresses and ports on page 1092. |
| **Use override Server Address** **for FortiNDR** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiNDR device’s FortiGuard services, see Overriding default IP addresses and ports on page 1092. |
| **Allow Push Update** | Configure to allow urgent or critical updates to be pushed directly to the FortiManager system when they become available on the FDN. The FortiManager system immediately downloads these updates. To enable push updates, see Enabling push updates on page 1090. |
| **Scheduled Regular Updates** | Configure when packages are updated without manually initiating an update request. To schedule regular service updates, see Scheduling updates on page 1093. |
| **Advanced** | Enables logging of service updates and entries. If either option is not turned on, you will not be able to view these entries and events when you select *View FDS and FortiGuard Download History*. |

<!-- page 1066 -->

### FortiGuard web and email filter settings

In this section you can enable settings for FortiGuard Web Filter and Email Filter.

The following settings are available:

| **Connection to FortiGuard** **Distribution Server(s)** | Configure connections for overriding the default built-in FDS or web proxy server for web filter and email filter settings. To override an FDS server for web filter and email filter services, see Overriding default IP addresses and ports on page 1092. To enable web filter and email filter service updates using a web proxy server, see Enabling updates through a web proxy on page 1091. |
|---|---|
| **Use Override Server Address** **for FortiClient** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. |
| **Use Override Server Address** **for FortiGate/FortiMail** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiGate device’s FortiGuard services, see Overriding default IP addresses and ports on page 1092. |
| **Polling Frequency** | Configure how often polling is done. |
| **Log Settings** | Configure logging of FortiGuard server update, web filtering, email filter, and antivirus query events. • *Log FortiGuard Server Update Events*: enable or disable • *FortiGuard Web Filtering*: Choose from *Log URL disabled*, *Log non-URL* *events*, and *Log all URL lookups.* |

<!-- page 1067 -->

> • *FortiGuard Anti-spam*: Choose from *Log Spam disabled*, *Log non-spam* *events*, and *Log all Spam lookups.* • *FortiGuard Anti-virus Query*: Choose from *Log Virus disabled*, *Log non-* *virus events*, and *Log all Virus lookups*. To configure logging of FortiGuard web filtering and email filtering events, see Logging FortiGuard web or email filter events on page 1095.

### Override FortiGuard server (Local FortiManager)

Configure and enable alternate FortiManager FDS devices, rather than using the local FortiManager system. You can set up as many alternate FDS locations, and select what services are used.

The following settings are available:

| **Additional number of Private** **FortiGuard Servers** **(Excluding This One)** | Select the add icon to add a private FortiGuard server. Select the delete icon to remove entries. When adding a private server, you must type its IP address and time zone. |
|---|---|
| **Enable Antivirus and IPS** **Update Service for Private** **Server** | When one or more private FortiGuard servers are configured, update antivirus and IPS through this private server instead of using the default FDN. This option is available only when a private server has been configured. |
| **Enable Web Filter and Email** **Filter Update Service for** **Private Server** | When one or more private FortiGuard servers are configured, update the web filter and email filter through this private server instead of using the default FDN. This option is available only when a private server has been configured. |
| **Allow FortiGates to Access** **Public FortiGuard Servers** **When Private Servers** **Unavailable** | When one or more private FortiGuard servers are configured, managed FortiGate units will go to those private servers for FortiGuard updates. Enable this feature to allow those FortiGate units to then try to access the public FDN servers if the private servers are unreachable. This option is available only when a private server has been configured. |

The FortiManager system’s network interface settings can restrict which network interfaces provide FDN services. For more information, see Configuring network interfaces on page 1167.

<!-- page 1068 -->

## Licensing FortiManager in an air-gap environment

When performing the initial setup of FortiManager, you are required to register your FortiManager to FortiCare within 7 days. This registration process typically requires that your device has internet access. See FortiManager Setup wizard on page 17.

While operating in a closed network or air-gap environment, you must complete this step by uploading the entitlements file through the FortiManager GUI or CLI.

**Internet access through web proxy** When internet access is restricted by a web proxy, you can establish a connection to FortiGuard for the FortiCare registration information or status by configuring a web proxy. See Enabling updates through a web proxy on page 1091.

**To register FortiManager in an air-gap environment:**

**1.** Request your FortiManager entitlement file on FortiCloud. See Requesting account entitlement files on page 1071. **2.** In FortiManager, disable access to the public FortiGuard Distribution Servers (FDS) using the following CLI commands:

```
config fmupdate publicnetwork
       set status disable
end
```

**3.** Connect to the FortiManager GUI, and on the FortiManager login screen, click *Upload License*.

**4.** Click *Browse* to select your FortiManager license or drag-and-drop the license file, and click *OK*.

<!-- page 1069 -->

The license file will be applied, and the FortiManager will be restarted in order to verify the license. **5.** Upload your entitlement file either through the FortiManager Setup Wizard or through the FortiManager CLI. **a. FortiManager Setup Wizard**: **i.** Sign in to FortiManager. The FortiManager Setup Wizard is displayed. **ii.** On the *Register with FortiCare* step, enable the *Import the Entitlement File* toggle. **iii.** Drag-and-drop the entitlement file into the import area, or click *Add File* to select the file location.

**iv.** Click *Upload* to upload the entitlement file.

<!-- page 1070 -->

**v.** Click *Next* to continue the FortiManager Setup Wizard. **b. Command line interface**: **i.** Open the FortiManager CLI. **ii.** Upload the entitlement file using the following command.

```
execute fmupdate <ftp | scp | tftp>
                                     import license <filename> <server> <port>
<directory> <username> <password>
```

The `<port>` variable is only required when connecting to a remote SCP host. The `<directory>`, `<username>`, and `<password>` variables are only required for logging into a FTP server or SCP host to download the file. For more information, see the FortiManager CLI Reference.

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

**6.** When registration is complete, the FortiManager Setup Wizard shows that the FortiManager is registered with FortiCare.

<!-- page 1071 -->

### Requesting account entitlement files

When FortiManager is operating in a closed network, you can request account entitlement files from Fortinet Customer Service & Support for devices, and then upload the files to the *FortiGuard* module. This allows devices in the closed network to check licenses.

For example, you can export an account entitlement file and then upload it to the FortiGuard panel. See Uploading account entitlement files on page 1074.

You can request access to your entitlement files from Fortinet Customer Service & Support by creating a support ticket.

### To request account entitlement files:

**1.** Log in to the Fortinet Customer Service & Support site. **2.** Go to *Support > Manage Tickets > Create Ticket*. The *Ticket Wizard* is displayed, starting at the *Choose a Request Type* page.

<!-- page 1072 -->

**3.** Hover your mouse over the *Customer Service Ticket* tile, and click *Submit Ticket*.

The wizard moves to the *STEP 1: Basic Info* page, where you can specify ticket information. **4.** Complete the following information, and click *Next*. **a.** In the *Serial Number* box, add the serial number for the device for which you want an entitlement file. **b.** In the *Subject* box, type *Entitlement file*. **c.** In the *Category* list, select *Contract/License*.

<!-- page 1073 -->

The wizard moves to the *STEP 2: Comment* page, where you can add a comment. **5.** In the *Add Comment* box, request the entitlement access to the Entitlement File Download feature, and click *Next*.

The wizard moves to the *STEP 3: Preview* page, where you can review your request. **6.** Review your request, and click *Confirm*. **7.** Monitor your email to receive confirmation that the Entitlement File Download feature has been enabled for you in FortiCloud. **8.** Sign in to FortiCloud and go to *Asset Management > Products > Product List*. A *Export Entitlement* option is displayed. **9.** Click *Export Entitlement* and then *Continue*.

<!-- page 1074 -->

### Uploading account entitlement files

After receiving an account entitlement file from Fortinet support, you can upload the file to the FortiGuard module when FortiManager is configured to operate in a closed network.

For more information on using FortiManager to validate VM license entitlements, see Validating VM license entitlements for devices using FortiManager as FDS on page 1086

### To upload account entitlement files:

**1.** Ensure that you received the account entitlement file from Fortinet support. See Requesting account entitlement files on page 1071. **2.** Ensure that FortiManager is configured to work in a closed network. See Operating as an FDS in a closed network on page 1082. **3.** Go to *FortiGuard > Settings*. **4.** Ensure that *Enable Communication with FortiGuard Server* is toggled *OFF*. **5.** Under *Upload Options for FortiGate/FortiMail*, click *Upload* beside *Service License*. Although the option is labeled for FortiGate or FortiMail, you can use this option for other types of devices, such as FortiSOAR. The *Service License Upload* dialog box is displayed.

<!-- page 1075 -->

**6.** Drop the account entitlement file on the dialog box, and click *OK*. The license information is uploaded.

## Download prioritization

When FortiManager is acting as a local FDS, you can prioritize downloads from FortiGuard to FortiManager by product and version and/or package.

Go to *FortiGuard > Settings > Download Prioritization* to enable download prioritization. The following settings are available:

| **Enable by Product** | Toggle *ON* to enable download prioritization by product and version. See Product download prioritization on page 1076. |
|---|---|
| **Enable by Package** | Toggle *ON* to enable download prioritization by package. See Package download prioritization on page 1077. |

Before you can specify a priority list, you must enable products and versions for prioritization.

Some products cannot be prioritized, such as FortiCache, FortiWeb, FortiDDoS, FortiProxy, and FortiNAC.

**To enable products and versions for prioritization:**

**1.** Go to *FortiGuard > Settings*. **2.** Under *Enable AntiVirus and IPS Service*, select the versions for each product. **3.** Click *Apply*.

<!-- page 1076 -->

### Product download prioritization

You can add products and versions to the download prioritization list, and then specify the download priority for the selected products and versions. Top priority is number 1.

When FortiManager downloads packages for products from FDN, it downloads packages based on the priority first, starting at priority number 1.

**To enable product download prioritization:**

**1.** Go to *FortiGuard > Settings > Download Prioritization*, and toggle *Enable by Product* to *ON*. **2.** Add products to the priority list: **a.** In the toolbar, click *Create New*. The *Create Download Prioritization* dialog box is displayed.

**b.** Beside *Products*, click the box, and select one or more products and versions, and click *OK*. The selected products are displayed in the product list. **c.** Click *OK*. The products are displayed in the priority list.

**3.** Specify the download priority for products: **a.** Select one or more products, and click *Move To*. The *Move To* dialog box is displayed.

<!-- page 1077 -->

**b.** Beside *To #*, select *Before* or *After*, and enter a number in the sequence. **c.** Click *OK*. The products are moved, and the updated priority list is displayed. You can remove products from the priority list. Select one or more products, and click *Delete*. **4.** (Optional) Add packages to the priority list. See Package download prioritization on page 1077.

### Package download prioritization

You can add packages the download prioritization list, and then specify the download priority for the selected packages. Top priority is number 1.

When FortiManager downloads packages from FortiGuard, it downloads packages based on the priority list, starting at priority number 1.

**To enable package download prioritization:**

**1.** Go to *FortiGuard > Settings > Download Prioritization*, and toggle *Enable by Package* to *ON*. **2.** Add packages to the priority list: **a.** In the toolbar, click *Create New*. The *Create Download Prioritization* dialog box is displayed.

**b.** Beside *Packages*, click the box, and select one or more packages, and click *OK*. The selected packages are displayed in the packages list. **c.** Click *OK*. The packages are displayed in the priority list.

<!-- page 1078 -->

**3.** Specify the download priority for the packages: **a.** Select one or more packages, and click *Move To*. The *Move To* dialog box is displayed.

**b.** Beside *To #*, select *Before* or *After*, and click the box to use the up and down arrows to position the selected packages in the priority list. **c.** Click *OK*. The packages are moved, and the updated priority list is displayed. You can remove packages from the priority list. Select one or more packages, and click *Delete*. **4.** (Optional) Add products and versions to the priority list. See Product download prioritization on page 1076.

## Enabling FDN third-party SSL validation and Anycast support

You can enable Anycast to optimize the routing performance to FortiGuard servers.

Relying on Fortinet DNS servers, FortiManager obtains a single IP address for the domain name of each FortiGuard service. BGP routing optimization is transparent to FortiManager. The domain name of each FortiGuard service is the common name in that service's certificate. The certificate is signed by a third-party intermediate CA. The FortiGuard server uses the Online Certificate Status Protocol (OCSP) stapling technique, enabling FortiManager to always validate the FortiGuard server certificate efficiently.

When Anycast is enabled, FortiManager only completes the TLS handshake with a FortiGuard server that provides a *good* OCSP status for its certificate. Any other status will result in a failed SSL connection. OCSP stapling is reflected on the signature interval (currently, 24 hours), and good means that the certificate is not revoked at that timestamp. The FortiGuard servers query the CA's OCSP responder every four hours and update its OCSP status. If the FortiGuard server is unable to reach the OCSP responder, it keeps the last known OCSP

<!-- page 1079 -->

status for seven days. This cached OCSP status is immediately sent out when a client connection request is made, which optimizes the response time.

**To enable Anycast support:**

**1.** Enable Anycast support:

```
config fmupdate fds-setting
(fds-setting)# set fortiguard-anycast enable
(fds-setting)# end
```

**2.** (Optional) Specify an authorized mirror server hosted by AWS for better performance.

```
config fmupdate fds-setting
(fds-setting)# set fortiguard-anycast-source {aws | fortinet}
(fds-setting)# end
```
