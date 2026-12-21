---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiGuard"
title: "Settings"
pages: [937, 957]
---

# Settings

<!-- page 937 -->

*FortiGuard > Settings* provides a central location for configuring and enabling your FortiManager system’s built-in FDS as an FDN override server.

<!-- page 938 -->

By default, this option is enabled. After configuring FortiGuard and configuring your devices to use the FortiManager system as their FortiGuard server, you can view overall and per device statistics on FortiGuard service benefits.

To operate in a closed network, disable communication with the FortiGuard server. See Operating as an FDS in a closed network on page 943.

| **Enable Communication with** **FortiGuard Server** | When toggled *OFF*, you must manually upload packages, databases, and licenses to your FortiManager. See Operating as an FDS in a closed network on page 943. |
|---|---|
| **Communication with** **FortiGuard Server** | Select *Servers Located in the US Only* to limit communication to FortiGuard servers located in the USA. Select *Global Servers* to communicate with servers anywhere. |
| **Enable Antivirus and IPS** **Service** | The *Enable Antivirus and IPS Service* feature allows FortiManager to download the latest antivirus and intrusion prevention (IPS) updates from FortiGuard to ensure that FortiManager has the most up-to-date packages available locally. When toggled *ON*, you can select which version(s) for each supported platform to download updates for. Supported platforms include *FortiGate*, *FortiAnalyzer*, *FortiMail*, *FortiSandbox*, *FortiClient*, *FortiDeceptor*, *FortiTester*, and *FortiNDR*. This allows FortiManager to retrieve these packages from FortiGuard without the need for a real device to request the packages or be managed by the FortiManager. Downloaded AV/IPS packages can be provided to devices in one of the following ways: • Provided to managed devices when FortiManager is operating as the FortiGuard distribution server (FDS). See Configuring devices to use the built-in FDS on page 957. • Provided to an offline FortiManager from an internet-facing FortiManager using cascade mode. See Configure a FortiManager without Internet connectivity to access a local FortiManager as FDS on page 959 and |
|  | • Manually exported from an internet-facing FortiManager and imported on an offline FortiManager in a closed network. See Operating as an FDS in a closed network on page 943. |
| **Enable Web Filter and** **Service** | Toggle *ON* to enable web filter services. When uploaded to FortiManager, the Web Filter database version is displayed. |
| **Enable Email Filter Service** | Toggle *ON* to enable email filter services. When uploaded to FortiManager, the Email Filter databases versions are displayed. |
| **Server Override Mode** | Select *Strict (Access Override Server Only)* or *Loose (Allow Access Other* *Servers)* override mode. Override server addresses can be used to specify a port or specific FDN server address that FortiManager will use when retrieving updates for a service from FortiGuard. For example, when *Use Override Server Address for FortiClient* is enabled in *FortiGuard AntiVirus and IPS Settings*, FortiManager will use the specified override server to get AV/IPS updates for FortiClient from FortiGuard. The *Server Override Mode* setting determines FortiManager's behavior when an override server cannot be reached. The following options are available: • *Loose (Allow Access Other Servers)*: The FortiManager will attempt to access the override server using the IP address and port provided, and will fallback to use the default FortiGuard server if it is unable to do so. This is the default setting which allows for some resilience in cases where the override server is unreachable. • *Strict (Access Override Server Only)*: The FortiManager will attempt to access the override server strictly using the IP address and port provided. If the override server is unreachable, FortiManager will not retrieve the update. When strict mode is selected, you must configure the override servers in FortiManager, otherwise the server list is empty. For more information on setting server overrides, see Overriding default IP addresses and ports on page 966. |
| **FortiGuard Antivirus and IPS** **Settings** | Configure antivirus and IPS settings. See FortiGuard antivirus and IPS settings on page 940. |
| **FortiGuard Web Filter and** **Email Filter Settings** | Configure web and email filter settings. See FortiGuard web and email filter settings on page 941. |
| **Override FortiGuard Server** **(Local FortiManager)** | Configure web and email filter settings. See Override FortiGuard server (Local FortiManager) on page 942. |
| **Download Prioritization** | Configure the download priority by product or package. See Download prioritization on page 953. |

<!-- page 939 -->

<!-- page 940 -->

### FortiGuard antivirus and IPS settings

In this section you can enable settings for FortiGuard Antivirus and IPS settings.

The following settings are available:

| **Use Override Server Address** **for FortiClient** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiClient device’s FortiGuard services, see Overriding default IP addresses and ports on page 966. |
|---|---|
| **Use Override Server Address** **for FortiGate/FortiMail** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiGate/FortiMail device’s FortiGuard services, see Overriding default IP addresses and ports on page 966. |
| **Use override Server Address** **for FortiNDR** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiNDR device’s FortiGuard services, see Overriding default IP addresses and ports on page 966. |
| **Allow Push Update** | Configure to allow urgent or critical updates to be pushed directly to the FortiManager system when they become available on the FDN. The FortiManager system immediately downloads these updates. To enable push updates, see Enabling push updates on page 963. |
| **Scheduled Regular Updates** | Configure when packages are updated without manually initiating an update request. To schedule regular service updates, see Scheduling updates on page 967. |
| **Advanced** | Enables logging of service updates and entries. |

<!-- page 941 -->

> If either option is not turned on, you will not be able to view these entries and events when you select *View FDS and FortiGuard Download History*.

### FortiGuard web and email filter settings

In this section you can enable settings for FortiGuard Web Filter and Email Filter.

The following settings are available:

| **Connection to FortiGuard** **Distribution Server(s)** | Configure connections for overriding the default built-in FDS or web proxy server for web filter and email filter settings. To override an FDS server for web filter and email filter services, see Overriding default IP addresses and ports on page 966. To enable web filter and email filter service updates using a web proxy server, see Enabling updates through a web proxy on page 965. |
|---|---|
| **Use Override Server Address** **for FortiClient** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. |
| **Use Override Server Address** **for FortiGate/FortiMail** | Configure to override the default built-in FDS so that you can use a port or specific FDN server. Select the add icon to add additional override servers, up to a maximum of ten. Select the delete icon to remove entries. To override the default server for updating FortiGate device’s FortiGuard services, see Overriding default IP addresses and ports on page 966. |
| **Polling Frequency** | Configure how often polling is done. |
| **Log Settings** | Configure logging of FortiGuard server update, web filtering, email filter, and antivirus query events. • *Log FortiGuard Server Update Events*: enable or disable • *FortiGuard Web Filtering*: Choose from *Log URL disabled*, *Log non-URL* *events*, and *Log all URL lookups.* • *FortiGuard Anti-spam*: Choose from *Log Spam disabled*, *Log non-spam* |

<!-- page 942 -->

> *events*, and *Log all Spam lookups.* • *FortiGuard Anti-virus Query*: Choose from *Log Virus disabled*, *Log non-* *virus events*, and *Log all Virus lookups*. To configure logging of FortiGuard web filtering and email filtering events, see Logging FortiGuard web or email filter events on page 969.

### Override FortiGuard server (Local FortiManager)

Configure and enable alternate FortiManager FDS devices, rather than using the local FortiManager system. You can set up as many alternate FDS locations, and select what services are used.

The following settings are available:

| **Additional number of Private** **FortiGuard Servers** **(Excluding This One)** | Select the add icon to add a private FortiGuard server. Select the delete icon to remove entries. When adding a private server, you must type its IP address and time zone. |
|---|---|
| **Enable Antivirus and IPS** **Update Service for Private** **Server** | When one or more private FortiGuard servers are configured, update antivirus and IPS through this private server instead of using the default FDN. This option is available only when a private server has been configured. |
| **Enable Web Filter and Email** **Filter Update Service for** **Private Server** | When one or more private FortiGuard servers are configured, update the web filter and email filter through this private server instead of using the default FDN. This option is available only when a private server has been configured. |
| **Allow FortiGates to Access** **Public FortiGuard Servers** **When Private Servers** **Unavailable** | When one or more private FortiGuard servers are configured, managed FortiGate units will go to those private servers for FortiGuard updates. Enable this feature to allow those FortiGate units to then try to access the public FDN servers if the private servers are unreachable. This option is available only when a private server has been configured. |

The FortiManager system’s network interface settings can restrict which network interfaces provide FDN services. For more information, see Configuring network interfaces on page 1039.

<!-- page 943 -->

## Connecting the built-in FDS to the FDN

When you enable the built-in FDS and initiate an update either manually or by a schedule, the FortiManager system attempts to connect to the FDN.

If all connection attempts to the server list fail, the connection status will be *Disconnected*.

If the connection status remains *Disconnected*, you may need to configure the FortiManager system’s connection to the FDN by:

- overriding the default IP address and/or port

- configuring a connection through a web proxy.

After establishing a connection with the FDN, the built-in FDS can receive FortiGuard service update packages, such as antivirus engines and signatures or web filtering database updates, from the FDN.

**To enable the built-in FDS:**

**1.** Go to *FortiGuard > Settings*. **2.** Enable the types of FDN services that you want to provide through your FortiManager system’s built-in FDS. For more information, see Configuring FortiGuard services on page 963. **3.** Click *Apply*. The built-in FDS attempts to connect to the FDN.

If the built-in FDS is unable to connect, you may need to enable the selected services on a network interface. For more information, see Configuring network interfaces on page 1039. If you still cannot connect to the FDN, check routes, DNS, and any intermediary firewalls or NAT devices for policies that block necessary FDN ports and protocols.

## Operating as an FDS in a closed network

The FortiManager can be operated as a local FDS server when it is in a closed network with no internet connectivity.

Without a connection to a FortiGuard server, update packages and licenses must be manually downloaded from the Fortinet Support portal, and then uploaded to the FortiManager.

**Example topology**

In the topology example below, FortiManager is operating in a closed network without access to the FortiGuard Distribution Server (FDS), and is acting as the FDS for managed FortiGate devices. Update packages, license files and metadata files are downloaded from the Fortinet Support portal and an online FortiManager, and then uploaded to the air-gapped FortiManager.

<!-- page 944 -->

**To use FortiManager as FDS in a closed network:**

**1.** On FortiGate, enable the update services/profiles that you require. **2.** On FortiManager, go to *FortiGuard > Settings* to configure FortiManager as a local FDS server:

<!-- page 945 -->

| **Enable Communication with** **FortiGuard Servers** | Toggle *OFF* to disable communication with the FortiGuard servers. |
|---|---|
| **Enable Antivirus and IPS** **Service** | Toggle *ON* to enable antivirus and intrusion protection service, and select what versions for each product to support. |
| **Enable Web Filter Services** | Toggle *ON* to enable web filter services. When uploaded to FortiManager, the Web Filter database is displayed. |
| **Enable Email Filter Services** | Toggle *ON* to enable email filter services. When uploaded to FortiManager, the Email Filter database is displayed. |

**3.** Download the service update package(s) that are required by your managed devices. **a. Required**: Download the service update package(s) that are required by your managed device from the Fortinet Support Portal. Alternatively, you can export service update packages from an online FortiManager.

FortiGate only downloads service updates from FortiManager for the services/profiles that it has enabled. For more information on available services, see *FortiGuard* in the FortiGate Administration Guide.

**b. Optional**: If your managed FortiGate devices are using features which require metadata packages (for example, IPS or Application Control ), the relevant metadata packages must also be manually imported into the FortiManager. For example, FortiGates using the *Slim Extended Database* will require the *Signature Meta Data (IPS Slim)* package. Metadata packages are not available for download through the Fortinet Support Portal; instead, they can only be exported from an online FortiManager. See Exporting packages example on page 921. **c. Optional**: FortiClient EMS receives AntiVirus, Web Filter, Application Firewall, Vulnerability Scan, and Sandbox signatures and engines updates from FortiManager and deploys the updates to FortiClient while in an air-gapped or isolated network. You can export the relevant FortiGuard packages that provide signature and engine from an online FortiManager and import them on the offline FortiManager.

Online FortiManager devices used to export packages must include a valid license.

**4.** Go to *FortiGuard > Settings* and upload the service update packages:

> **Upload Options for FortiGate/FortiMail (and FortiSOAR)**

| **Packages and Database** | Select to upload antivirus and IPS packages, web filter databases, and email filter databases. Browse for the file you downloaded from the Fortinet Support portal on your management computer, or drag and drop the file onto the dialog box, and click *OK*. As databases can be large, we recommend uploading them using the CLI. See Uploading packages with the CLI on page 946. |
|---|---|

<!-- page 946 -->

| **Service License** | Select to import the FortiGate or FortiSOAR license. License files can be obtained from support by requesting your account entitlement for the device. See Requesting account entitlement files on page 950. Browse for the file you downloaded from the Fortinet Support portal on your management computer, or drag and drop the file onto the dialog box, and click *OK*. Multiple entitlement files for different FortiCare accounts can be uploaded to FortiManager. This is required when the managed devices are registered to different FortiCloud accounts. |
|---|---|

> **Upload Options for FortiClient**

| **AntiVirus/IPS Packages** | Select to upload the FortiClient AntiVirus/IPS packages. Browse for the file you downloaded from the Fortinet Support portal on your management computer, or drag and drop the file onto the dialog box, and click *OK*. |
|---|---|

### Uploading packages with the CLI

Packages and licenses can be uploaded using the CLI. This should be used when the packages being uploaded are large, like database packages.

**To upload packages and license files using the CLI:**

**1.** If not already done, disable communications with the FortiGuard server and enable a closed network with the following CLI commands:

```
config fmupdate publicnetwork
   set status disable
end
```

**2.** Upload an update package or license: **a.** Load the package or license file to an FTP, SCP, or TFTP server **b.** Run the following CLI command:

```
execute fmupdate {ftp | scp | tftp} import <av-ips | fct-av | url | spam | file-
      query | license-fgt | license-fct | custom-url | domp> <remote_file> <ip>
      <port> <remote_path> <user> <password>
```

## Licensing in an air-gap environment

When performing the initial setup of FortiManager, you are required to register your FortiManager to FortiCare, which typically requires internet access. While operating in a closed network or air-gap environment, you must complete this step by uploading the entitlements file through the FortiManager GUI or CLI.

<!-- page 947 -->

When internet access is restricted by a web proxy, you can establish a connection to FortiGuard for the FortiCare registration information or status by configuring a web proxy. See Enabling updates through a web proxy on page 965.

**To register FortiManager in an air-gap environment:**

**1.** In FortiManager, disable access to the public FortiGuard Distribution Servers (FDS) using the following CLI commands:

```
config fmupdate publicnetwork
   set status disable
end
```

**2.** Connect to the FortiManager GUI, and on the FortiManager login screen, click *Upload License*.

<!-- page 948 -->

**3.** Click *Browse* to select your FortiManager license or drag-and-drop the license file, and click *Upload*.

The license file will be applied, and the FortiManager will be restarted in order to verify the license. **4.** Sign in to FortiManager. The FortiManager Setup Wizard is displayed.

In order to access your FortiManager, it must be registered to FortiCare in the FortiManager Setup Wizard. **5.** On FortiCloud, create a ticket for your FortiManager entitlements file, and Fortinet Customer Service will provide you with the file.

<!-- page 949 -->

**6.** You can upload your entitlement file either through the setup wizard or through the FortiManager CLI. **a.** *Onboarding wizard*: **i.**  Select *Import the Entitlement File* in the FortiManager Setup wizard. **ii.** Drag and drop the entitlement file into the import area, or click *Add Files* to select the file location.

**b.** *Command line interface*: **i.** Open the FortiManager CLI. **ii.** Upload the entitlement file using the following command.

```
execute fmupdate <ftp | scp | tftp> import license <filename> <server> <port>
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

<!-- page 950 -->
**7.** The FortiManager Setup wizard will display that you are successfully registered with FortiCare.

### Requesting account entitlement files

When FortiManager is operating in a closed network, you can request account entitlement files from Fortinet Customer Service & Support for devices, and then upload the files to the *FortiGuard* module. This allows devices in the closed network to check licenses.

For example, you can export an account entitlement file and then upload it to the FortiGuard panel. See Uploading account entitlement files on page 953.

You can request access to your entitlement files from Fortinet Customer Service & Support by creating a support ticket.

### To request account entitlement files:

**1.** Log in to the Fortinet Customer Service & Support site. **2.** Go to *Support > Manage Tickets > Create Ticket*. The *Ticket Wizard* is displayed, starting at the *Choose a Request Type* page.

<!-- page 951 -->

**3.** Hover your mouse over the *Customer Service Ticket* tile, and click *Submit Ticket*.

The wizard moves to the *STEP 1: Basic Info* page, where you can specify ticket information. **4.** Complete the following information, and click *Next*. **a.** In the *Serial Number* box, add the serial number for the device for which you want an entitlement file. **b.** In the *Subject* box, type *Entitlement file*. **c.** In the *Category* list, select *Contract/License*.

<!-- page 952 -->

The wizard moves to the *STEP 2: Comment* page, where you can add a comment. **5.** In the *Add Comment* box, request the entitlement access to the Entitlement File Download feature, and click *Next*.

The wizard moves to the *STEP 3: Preview* page, where you can review your request. **6.** Review your request, and click *Confirm*. **7.** Monitor your email to receive confirmation that the Entitlement File Download feature has been enabled for you in FortiCloud. **8.** Sign in to FortiCloud and go to *Asset Management > Products > Product List*. A *Export Entitlement* option is displayed. **9.** Click *Export Entitlement* and then *Continue*.

<!-- page 953 -->

### Uploading account entitlement files

After receiving an account entitlement file from Fortinet support, you can upload the file to the FortiGuard module when FortiManager is configured to operate in a closed network.

### To upload account entitlement files:

**1.** Ensure that you received the account entitlement file from Fortinet support. See Requesting account entitlement files on page 950. **2.** Ensure that FortiManager is configured to work in a closed network. See Operating as an FDS in a closed network on page 943. **3.** Go to *FortiGuard > Settings*. **4.** Ensure that *Enable Communication with FortiGuard Server* is toggled *OFF*. **5.** Under *Upload Options for FortiGate/FortiMail*, click *Upload* beside *Service License*. Although the option is labeled for FortiGate or FortiMail, you can use this option for other types of devices, such as FortiSOAR. The *Service License Upload* dialog box is displayed.

**6.** Drop the account entitlement file on the dialog box, and click *OK*. The license information is uploaded.

## Download prioritization

When FortiManager is acting as a local FDS, you can prioritize downloads from FortiGuard to FortiManager by product and version and/or package.

<!-- page 954 -->

Go to *FortiGuard > Settings > Download Prioritization* to enable download prioritization. The following settings are available:

| **Enable by Product** | Toggle *ON* to enable download prioritization by product and version. See Product download prioritization on page 954. |
|---|---|
| **Enable by Package** | Toggle *ON* to enable download prioritization by package. See Package download prioritization on page 955. |

Before you can specify a priority list, you must enable products and versions for prioritization.

Some products cannot be prioritized, such as FortiCache, FortiWeb, FortiDDoS, FortiProxy, and FortiNAC.

**To enable products and versions for prioritization:**

**1.** Go to *FortiGuard > Settings*. **2.** Under *Enable AntiVirus and IPS Service*, select the versions for each product. **3.** Click *Apply*.

### Product download prioritization

You can add products and versions to the download prioritization list, and then specify the download priority for the selected products and versions. Top priority is number 1.

When FortiManager downloads packages for products from FDN, it downloads packages based on the priority first, starting at priority number 1.

**To enable product download prioritization:**

**1.** Go to *FortiGuard > Settings > Download Prioritization*, and toggle *Enable by Product* to *ON*. **2.** Add products to the priority list: **a.** In the toolbar, click *Create New*. The *Create Download Prioritization* dialog box is displayed.

<!-- page 955 -->

**b.** Beside *Products*, click the box, and select one or more products and versions, and click *OK*. The selected products are displayed in the product list. **c.** Click *OK*. The products are displayed in the priority list.

**3.** Specify the download priority for products: **a.** Select one or more products, and click *Move To*. The *Move To* dialog box is displayed.

**b.** Beside *To #*, select *Before* or *After*, and enter a number in the sequence. **c.** Click *OK*. The products are moved, and the updated priority list is displayed. You can remove products from the priority list. Select one or more products, and click *Delete*. **4.** (Optional) Add packages to the priority list. See Package download prioritization on page 955.

### Package download prioritization

You can add packages the download prioritization list, and then specify the download priority for the selected packages. Top priority is number 1.

When FortiManager downloads packages from FortiGuard, it downloads packages based on the priority list, starting at priority number 1.

<!-- page 956 -->

**To enable package download prioritization:**

**1.** Go to *FortiGuard > Settings > Download Prioritization*, and toggle *Enable by Package* to *ON*. **2.** Add packages to the priority list: **a.** In the toolbar, click *Create New*. The *Create Download Prioritization* dialog box is displayed.

**b.** Beside *Packages*, click the box, and select one or more packages, and click *OK*. The selected packages are displayed in the packages list. **c.** Click *OK*. The packages are displayed in the priority list.

**3.** Specify the download priority for the packages: **a.** Select one or more packages, and click *Move To*. The *Move To* dialog box is displayed.

**b.** Beside *To #*, select *Before* or *After*, and click the box to use the up and down arrows to position the selected packages in the priority list. **c.** Click *OK*. The packages are moved, and the updated priority list is displayed. You can remove packages from the priority list. Select one or more packages, and click *Delete*. **4.** (Optional) Add products and versions to the priority list. See Product download prioritization on page 954.

<!-- page 957 -->
