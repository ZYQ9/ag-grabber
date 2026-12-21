---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Fabric View"
title: "External Connectors"
pages: [874, 969]
---

# External Connectors

<!-- page 874 -->

You can use FortiManager to create the following types of external connectors:

- Public and private SDN

- Threat Feeds

- Endpoint/Identity

- Generic object importer on page 967

You can create multiple fabric connectors of the same type in FortiManager.

## Public and private SDN

Fabric connectors to SDNs provide integration and orchestration of Fortinet products with SDN solutions. Fabric Connectors ensure that any changes in the SDN environment are automatically updated in your network. There is no need to manually reconfigure addresses and policies whenever changes to the cloud environment occur.

SDN Connectors can be configured on FortiManager to create dynamic firewall address objects that can be installed to managed FortiGate devices.

You can use the *Fabric > External Connectors* pane to create public and private SDN fabric connectors for the following products:

- Public SDN

- Creating AWS SDN connectors on page 877

- Using FortiManager as a SDN proxy for AWS connectors on page 910

- Creating Microsoft Azure SDN connectors on page 882

- Creating Google Cloud Platform (GCP) SDN connector on page 904

- Creating Oracle Cloud Infrastructure (OCI) SDN connectors on page 892

- Creating AliCloud Service SDN connector on page 902

- Creating IBM Cloud SDN connector on page 906

- Private SDN

- Creating Kubernetes (K8s) SDN connector on page 900

- Creating VMWare ESXi SDN connectors on page 894

- Creating VMware NSX-V SDN connectors on page 884

- Creating OpenStack (Horizon) SDN connectors on page 890

- Creating ACI SDN connectors on page 875

- Creating Nuage SDN connectors on page 886

- Create Nutanix SDN connectors on page 888

Once an SDN connector has been created, you can import address names from the products to the fabric connectors to automatically create dynamic firewall address objects that you can use in policies. Alternatively, you can manually create dynamic firewall address objects.

<!-- page 875 -->

- Importing address names to SDN connectors on page 908

- Configuring dynamic firewall addresses for SDN connectors on page 909

### Creating ACI SDN connectors

With FortiManager, you can create an SDN connector for Application Centric Infrastructure (ACI), and then import address names from ACI to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate either with the Fortinet SDN Connector or directly with ACI and dynamically populate the objects with IP addresses.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Application Centric Infrastructure (ACI).

**To create an SDN connector fabric object:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Private SDN*, select *Application Centric Infrastructure*. The *Application Centric Infrastructure* screen is displayed.

**3.** Configure the following options, and click *OK*:

| **Type** | Displays *Application Centric Infrastructure (ACI)*. |
|---|---|
| **Name** | Type a name for the connector. |
| **Status** | Toggle *On* to enable the connector. Toggle *OFF* to disable the connector. |
| **Update Interval** | Optionally, move the toggle to the *ON* position to set the update interval. The following options are available: • **Use Default**: Use the default update interval. • **Specify**: Set the dynamic object update interval from 30-3600 seconds. The default value is 60. Setting this to 0 means there are no updates from ACI. This option is only available when the *ACI Type* is set to *Direct* *Connection*. |
| **Verify Certificate** | Optionally, move the toggle to the *ON* position to enable certificate verification. |
| **ACI Type** | Select one of the following options: **FortiSDN Connector** Cisco ACI SDN connectors for dynamic firewall addresses. The Fortinet SDN Connector for Cisco ACI is a standalone connector that connects to SDN controllers within Cisco ACI. A connection must be configured in FortiOS to query dynamic addresses. **Direct Connection** Manually import objects directly from Cisco ACI. When this option is selected you can import objects by endpoint group or by using filters. Objects include IPv4 and IPv6 type objects, including L3Out objects. |

| **FortiSDN Connector** | Cisco ACI SDN connectors for dynamic firewall addresses. The Fortinet SDN Connector for Cisco ACI is a standalone connector that connects to SDN controllers within Cisco ACI. A connection must be configured in FortiOS to query dynamic addresses. |
|---|---|
| **Direct Connection** | Manually import objects directly from Cisco ACI. When this option is selected you can import objects by endpoint group or by using filters. Objects include IPv4 and IPv6 type objects, including L3Out objects. |

| **IP** | Type the IP address. The Cisco ACI SDN connector supports IPv4 and IPv6 addresses. |
|---|---|

> The Cisco ACI SDN connector supports IPv4 and IPv6 addresses.

| **Port** | Identify the port used for Fortinet SDN Connector. Perform one of the following options: • Click *Use Default* to use the default port. • Click *Specify* and type the port number. |
|---|---|
| **User Name** | Type the user name for Fortinet SDN Connector. |
| **Password** | Type the password for Fortinet SDN Connector. |

<!-- page 876 -->

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for

<!-- page 877 -->

SDN connectors on page 909.

IPv4 and IPv6 objects are supported. The Direction Connection ACI type supports importing EPGs, ESGs, and L3Out objects.

**2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating AWS SDN connectors

With FortiManager, you can create a SDN connector for Amazon Web Services (AWS), and then import address names from AWS to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with AWS and dynamically populate the objects with IP addresses.

When you create a SDN connector for AWS, you are specifying how FortiGate can communicate directly with AWS.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with AWS.

**To create a SDN connector object for AWS:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 878 -->

**2.** Under *Public SDN*, select *Amazon Web Services*. The *Amazon Web Services* screen is displayed.

**3.** Configure the following options, and then click *OK*:

| **Type** | Displays *Amazon Web Services (AWS)*. |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Specify how often in seconds that the dynamic firewall objects should be updated. |
| **Access Key ID** | Type the access key ID from AWS. |
| **Secret Access key** | Type the secret access key from AWS. |
| **Region Name** | Type the region name from AWS. |
| **VPC ID** | Type the AWS VPC ID. |

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909.

<!-- page 879 -->

**2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Proxying communications between FortiManager and AWS Servers for collecting AWS objects definition

This section describes the process of proxying communications between FortiManager and AWS servers. This functionality allows secure and efficient management of AWS connectors via a proxy server for FortiManager devices operating in a closed network environment. It is exclusively designed for collecting AWS objects definition.

Proxying communications between FortiManager and AWS offers several advantages:

- **Enhanced Security**: By routing communications through a proxy server, sensitive information is protected from direct exposure to the internet.

- **Simplified Network Configuration**: Centralized traffic handling through a proxy server reduces the need for multiple firewall or network policy changes.

- **Compliance Support**: Proxying helps meet organizational or regulatory requirements for controlled and auditable network traffic.

Requirements:

- Functional AWS SDN connector. Access to a configured and operational proxy server.

- 

- Proper permissions to configure FortiManager and the proxy server.

**To configure proxy support for AWS communications:**

**1.** Go to *System Settings > Advanced > Miscellaneous Settings*. **2.** Enable the *Use Web Proxy* toggle. **3.** Configure the details for your web proxy:

<!-- page 880 -->

| **Proxy Mode** | Select the proxy mode. FortiManager supports web proxy using *Tunnel* or *Proxy* mode. |
|---|---|
| **Address** | The IP or FQDN of the proxy server and port number for proxy communication (default is 8080). |
| **User Name** | If authentication is required by the proxy server, provide a user name. |
| **Password** | If authentication is required by the proxy server, provide a password. |

For more information, see Enabling updates through a web proxy on page 1091.

Web proxy settings can also be configured through the CLI using the following commands:

```
config system web-proxy
   set status enable
   set mode proxy
   set address <string>
   set password <passwd>
   set port <integer>
   set username <string>
end
```

**4.** Click *Apply* to save the configuration. **5.** Go to *Policy & Objects > Security Fabric > SDN Connectors*. **6.** Select the AWS connector you wish to interact with. **7.** Right-click and select *Import*.

The system displays the AWS objects from the operator account via the proxy.

<!-- page 881 -->

**8.** Save the changes.

**To verify proxy connectivity:**

**1.** From the FortiManager CLI, use the following commands to test proxy connectivity:

```
diagnose sniffer packet any 'host <proxy-server-ip>' 3
```

For example:

```
```
# diagnose sniffer packet any "host 35.246.104.2" 3
interfaces=[any]
filters=[host 35.246.104.2]
16.872720 35.246.104.2.3128 -> 10.210.34.143.35338: syn 137296892 ack 1483461847
0x0000
         0000 0000 0001 94ff 3c2b d92a 0800 4500
                                                       ........<+.*..E.
0x0010
         0034 0000 4000 3606 8b6b 23f6 6802 0ad2
                                                       .4..@.6..k#.h...
0x0020
         228f 0c38 8a0a 082e fbfc 586b d4d7 8012
                                                       "..8......Xk....
0x0030
         ff28 eef6 0000 0204 058c 0101 0402 0103
                                                       .(..............
0x0040
         0307
                                                       ..
16.872781 10.210.34.143.35338 -> 35.246.104.2.3128: ack 137296893
0x0000
         0000 0000 0000 0050 56ba d6a8 0800 4500
                                                       .......PV.....E.
0x0010
         0028 a7de 4000 4006 d998 0ad2 228f 23f6
                                                       .(..@.@.....".#.
0x0020
         6802 8a0a 0c38 586b d4d7 082e fbfd 5010
                                                       h....8Xk......P.
0x0030
         003f b973 0000
                                                       .?.s..
16.872977 10.210.34.143.35338 -> 35.246.104.2.3128: psh 1483461847 ack 137296893
0x0000
         0000 0000 0000 0050 56ba d6a8 0800 4500
                                                       .......PV.....E.
0x0010
         00a1 a7df 4000 4006 d91e 0ad2 228f 23f6
                                                       ....@.@.....".#.
0x0020
         6802 8a0a 0c38 586b d4d7 082e fbfd 5018
                                                       h....8Xk......P.
0x0030
         003f b9ec 0000 434f 4e4e 4543 5420 6563
                                                       .?....CONNECT.ec
0x0040
         322e 6575 2d77 6573 742d 332e 616d 617a
                                                       2.eu-west-3.amaz
0x0050
         6f6e 6177 732e 636f 6d3a 3434 3320 4854
                                                       onaws.com:443.HT
0x0060
         5450 2f31 2e31 0d0a 486f 7374 3a20 6563
                                                       TP/1.1..Host:.ec
0x0070
         322e 6575 2d77 6573 742d 332e 616d 617a
                                                       2.eu-west-3.amaz
0x0080
         6f6e 6177 732e 636f 6d3a 3434 330d 0a50
                                                       onaws.com:443..P
0x0090
         726f 7879 2d43 6f6e 6e65 6374 696f 6e3a
                                                       roxy-Connection:
0x00a0
         204b 6565 702d 416c 6976 650d 0a0d 0a
                                                       .Keep-Alive....
```

<!-- page 882 -->
**2.** Confirm successful communication with the proxy server. If issues arise during configuration or operation, consider the following troubleshooting steps:

- Ensure the proxy server is operational and accessible from FortiManager.

- Confirm that the proxy authentication credentials are correct.

- Review FortiManager and proxy server logs for error messages or connection issues.

### Creating Microsoft Azure SDN connectors

With FortiManager, you can create a SDN connector for Microsoft Azure, and then import address names from Microsoft Azure to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with Microsoft Azure and dynamically populate the objects with IP addresses.

When you create a SDN connector for Microsoft Azure, you are specifying how FortiGate can communicate directly with Microsoft Azure.

GraphQL is used to consolidate the number of queries required to read the Azure environment. The introduction of GraphQL helps avoid hitting Azure-throttling limits and facilitates scaling of SDN connector queries on large deployments.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Microsoft Azure.

**To create a SDN connector object for Microsoft Azure:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 883 -->

**2.** Under *Public SDN*, select *Microsoft Azure*. The *Microsoft Azure* screen is displayed.

**3.** Configure the following options, and then click *OK*:

| **Type** | Displays *Microsoft Azure*. |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Specify how often in seconds that the dynamic firewall objects should be updated. |
| **Server Region** | Select an Azure region. |
| **Directory ID** | Enter the directory ID for your Azure AD tenant with Azure AD. |
| **Application ID** | Enter the application ID for your Azure application with Azure AD. |
| **Client Secret** | Enter the application secret created for your Azure application with Azure AD. |
| **Resource Path** | Optionally, enable the resource path to configure the *Subscription ID* and *Resource Group*. |

**4.** Click *OK* to save the connector.

<!-- page 884 -->

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating VMware NSX-V SDN connectors

With FortiManager, you can create an SDN connector for VMware NSX, and then import address names from VMware NSX to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with VMware NSX and dynamically populate the objects with IP addresses.

When you create an SDN connector for VMware NSX, you are specifying how FortiGate can communicate directly with VMware NSX.

If ADOMs are enabled, you can create one SDN connector per ADOM.

**Requirements:**

- FortiGate unit or FortiGate VMX Service Manager is managed by FortiManager.

- The managed FortiGate or FortiGate VMX Service Manager is configured to work with VMware NSX .

- IPv4 virtual wire pair policy FortiGate or FortiGate VMX Service Manager requires the use of an IPv4 virtual wire pair policy.

**To create a SDN connector object for NSX:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Private SDN*, select *VMware NSX-V*. The *VMware NSX-V* screen is displayed.

<!-- page 885 -->

**3.** Configure the following options, and then click *OK*:

| **Type** | Displays *VMware NSX*. |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Specify how often in seconds that the dynamic firewall objects should be updated. |
| **Server** | Type the IP address for VMware NSX. |
| **Username** | Type the username for VMware NSX. |
| **Password** | Type the password for VMware NSX. |
| **VMX** | The VMX options identify settings used by the FortiGate VMX Service Manager to communicate with the REST API for NSX Manager. |
| **Service Name** | Type the name of the FortiGate VMX service defined on NSX Manager. |
| **Image Location** | Type the location of the FortiGate VMX deployment template used by NSX Manager to deploy the FortiGate VMX service. |
| **REST API** | The REST API options specify how the FortiGate VMX Service Manager communicates with the REST API for NSX Manager. |
| **Port** | Type the port used by the FortiGate VMX Service Manager to communicate with NSX Manager. |
| **Interface** | Select the interface used by the FortiGate VMX Service Manager to communicate with NSX Manager. Choose between *MGMT* and *Sync*. |
| **Password** | Type the password that FortiGate VMX Service Manager uses with the REST API to communicate with NSX Manager. **Note**: This is not the admin password for FortiGate VMX Service Manager. |

<!-- page 886 -->

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** Create a virtual wire pair. See Creating virtual wire pairs on page 598. **3.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **4.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating Nuage SDN connectors

With FortiManager, you can create a SDN connector for Nuage Virtualized Service Platform, and then import address names from Nuage to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with Nuage Virtualized Service Platform and dynamically populate the objects with IP addresses.

When you create a SDN connector for Nuage Virtualized Service Platform, you are specifying how FortiGate can communicate directly with Nuage.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Nuage Virtualized Service Platform.

**To create a SDN connector object for Nuage:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Private SDN*, select *Nuage Virtualized Service Platform*. The *Nuage Virtualized Service Platform* screen is displayed.

<!-- page 887 -->

**3.** Configure the following options, and then click *OK*:

| **Type** | Displays *Nuage Virtualized Services Platform*. |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **IP** | Type the IP address. |
| **Port** | Perform one of the following options: • Click *Use Default* to use the default port. • Click *Specify* and type the port number. |
| **User Name** | Type the Nuage user name. |
| **Password** | Type the Nuage password. |

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453.

<!-- page 888 -->

**3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Create Nutanix SDN connectors

You can create Nutanix SDN connectors in FortiManager, and then import address names from Nutanix to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with Nutanix and dynamically populate the objects with IP addresses.

When you create a SDN connector for Nutanix, you are specifying how FortiGate can communicate with Nutanix.

**Requirements:**

- FortiManager version 7.0 ADOM or later

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Nutanix.

- Supported with ISE 3.1.0 and 3.2.0.

**To create a Nutanix SDN connector:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 889 -->

**2.** Under *Private SDN*, select *Nutanix*. The *Nutanix* screen is displayed.

**3.** Configure the following options, and then click *OK*.

| **Type** | Displays *Nutanix*. |
|---|---|
| **Name** | Enter a name for the connector. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval(s)** | Specify how often in seconds that the dynamic firewall objects should be updated. |
| **IP** | Type the IP address for Nutanix. |
| **Port** | Select *Use Default* or *Specify* and enter the desired port. |
| **Username** | Enter the Nutanix account username. |
| **Password** | Enter your Nutanix account password. |
| **Advanced Options** | Click to expand and see advanced options. |

<!-- page 890 -->

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating OpenStack (Horizon) SDN connectors

With FortiManager, you can create an SDN connector for Horizon (OpenStack), and then import address names from Horizon (OpenStack) to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with Horizon (OpenStack) and dynamically populate the objects with IP addresses.

When you create an SDN connector for Horizon (OpenStack), you are specifying how FortiGate can communicate with Horizon (OpenStack).

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Horizon (OpenStack).

**To create an SDN connector object for Horizon (OpenStack):**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 891 -->

**2.** Under *Private SDN*, select *OpenStack*. The *OpenStack (Horizon)* screen is displayed.

**3.** Configure the following options, and click *OK*:

| **Type** | Displays OpenStack (Horizon). |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Select one of the following options: • Click *Use Default* to use the default interval. • Click *Specify* and specify the interval. |
| **Server** | Type the IP address for the server. |
| **User Name** | Type the OpenStack Connector administrator user name. |
| **Password** | Type the OpenStack Connector administrator password. |
| **Domain** | Type the OpenStack Connector Domain. |

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909.

<!-- page 892 -->

**2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating Oracle Cloud Infrastructure (OCI) SDN connectors

With FortiManager, you can create an SDN connector for Oracle Cloud Infrastructure (OCI), and then import address names from OCI to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with OCI and dynamically populate the objects with IP addresses.

When you create an SDN connector for OCI, you are specifying how FortiGate can communicate with OCI.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with OCI.

**To create a SDN connector object for Oracle (OCI):**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Public SDN*, select *Oracle Cloud Infrastructure*. The *Oracle Cloud Infrastructure (OCI)* screen is displayed.

<!-- page 893 -->

**3.** Configure the following options, and then click *OK*:

| **Type** | Displays Oracle Cloud Infrastructure (OCI). |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Select one of the following options: • Click *Use Default* to use the default interval. • Click *Specify* and specify the interval. |
| **Server Region** | Select the OCI Server Region from the drop-down. |
| **User ID** | Type the OCI User ID. |
| **Tenant ID** | Type the OCI Tenant ID. |
| **Compartment ID** | Type the OCI Compartment ID. |
| **Certificate** | Select the OCI Certificate from the drop-down. |
| **System Certificate for** **Connection** | Select the system certificate for the connection. |

**4.** Click *OK* to save the connector.

<!-- page 894 -->

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating VMWare ESXi SDN connectors

With FortiManager, you can create a VMWare ESXi SDN connector to import address names and objects from VMWare ESXi and vCenter servers that can be used create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with VMWare ESXi and dynamically populate the dynamic address objects.

When you create a SDN connector for VMWare ESXi, you are specifying how FortiGate can communicate directly with VMWare ESXi/vCenter.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with VMWare ESXi/vCenter.

**To create a VMWare ESXi SDN connector:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Private SDN*, select *VMWare ESXi*. The *VMWare ESXi* screen is displayed.

<!-- page 895 -->

**3.** Configure the following options, and click *OK*:

| **Type** | Displays VMWare ESXi. |
|---|---|
| **Connector Settings** |  |

| **Name** | Type a name for the SDN connector object. |
|---|---|
| **Update Interval** **(s)** | Select one of the following options: • Click *Use Default* to use the default interval. • Click *Specify* and specify the interval. |
| **Verify Certificate** | Toggle *On* to enable certificate verification. |

> **ESXi Connector**

| **Server** | Type the IP address for VMWare ESXi/vCenter. |
|---|---|
| **User Name** | Type the VMWare ESXi/vCenter user name. |
| **Password** | Type the VMWare ESXi/vCenter password. |

**4.** Click *OK* to save the connector.

<!-- page 896 -->

**To complete the SDN connector setup:**

**1.** Import address names/objects or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall addresses/objects with IP addresses.

### Example: Creating firewall policies using vCenter tags

One use case for the FortiManager VMware ESXi connector is to leverage vCenter tags used to identify and classify virtual machines for use in firewall policies.

**1.** On FortiManager, go to *Fabric View > External Connectors*, and create a new *VMware ESXi* connector. **2.** Configure the connector to point to the vCenter server:

- **Server**: Enter the IP address for the vCenter server.

- **Username/Password**: vCenter credentials.

**3.** Create a dynamic firewall object based on the vCenter tag. This object will dynamically resolve to all VMs in the vCenter with the specified tag. **a.** Go to *Policy & Objects > Firewall Objects* and click *Create New > Address*. **b.** Configure the following, and then save the dynamic address object:

- **Type**: *Dynamic*.

- **Sub Type**: *Fabric Connector Address*.

- **SDN Connector**: Select the previously configured VMWare ESXi connector.

- **Filter**: Click the entry field and then enter your desired vCenter tag.

<!-- page 897 -->

<!-- page 898 -->

**4.** Create a Firewall Policy that includes the dynamic firewall object.

<!-- page 899 -->

**5.** Install the policy to FortiGate(s). The SDN Connector and firewall addresses required to support tags matching are created on the FortiGate. The FortiGate maintains a connection to vCenter, allowing dynamic addresses associated with the vCenter server to update automatically.

<!-- page 900 -->

### Creating Kubernetes (K8s) SDN connector

With FortiManager, you can create a SDN connector for Kubernetes, and then import address names from Kubernetes to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with Kubernetes and dynamically populate the objects with IP addresses.

When you create a SDN connector for Kubernetes, you are specifying how FortiGate can communicate directly with Kubernetes.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Kubernetes.

**To create a SDN connector object for Kubernetes:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 901 -->

**2.** Under *Private SDN*, select *Kubernetes*. The *Kubernetes* screen is displayed.

**3.** Configure the following options, and click *OK*:

| **Type** | Displays Kubernetes. |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Select one of the following options: • Click *Use Default* to use the default interval. • Click *Specify* and specify the interval. |
| **IP** | Type the IP address for Kubernetes. |
| **Port** | Select one of the following options: • Click *Use Default* to use the default port. • Click *Specify* and specify the port. |
| **Secret Token** | Specify a secret token. |

**4.** Click *OK* to save the connector.

<!-- page 902 -->

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

Kubernetes Service must be enabled on the server side for AWS, Azure, OCI and, GCP for Kubernetes to function for the particular cloud platform. Once the service is enabled, Kubernetes can be configured for the particular cloud platform on FortiManager.

### Creating AliCloud Service SDN connector

With FortiManager, you can create an SDN connector for AliCloud Service, and then import address names from AliCloud Service to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with AliCloud Service and dynamically populate the objects with IP addresses.

When you create an SDN connector for AliCloud Service, you are specifying how FortiGate can communicate directly with AliCloud Service.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with AliCloud Service.

**To create an SDN connector object for Alibaba Cloud Service:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 903 -->

**2.** Under *Public SDN*, select *AliCloud*. The *Alibaba Cloud* screen is displayed.

**3.** Configure the following options, and then click *OK*:

| **Type** | Displays Alibaba Cloud Service (ACS). |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Select one of the following options: • Click *Use Default* to use the default interval. • Click *Specify* and specify the interval. |
| **AccessKey ID** | Specify the AccessKey ID for AliCloud. |
| **AccessKey Secret** | Specify the AccessKey Secret for AliCloud. |
| **Region ID** | Specify the Region ID. |

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909.

<!-- page 904 -->

**2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating Google Cloud Platform (GCP) SDN connector

With FortiManager, you can create an SDN connector for Google Cloud Platform (GCP), and then import address names from GCP to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with GCP and dynamically populate the objects with IP addresses.

When you create an SDN connector for GCP, you are specifying how FortiGate can communicate directly with GCP.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Google Cloud Platform.

**To create an SDN connector object for Google Cloud Platform:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 905 -->

**2.** Under *Public SDN*, select *Google Cloud Platform*. The *Google Cloud Platform* screen is displayed.

**3.** Configure the following options, and click *OK*:

| **Type** | Displays Google Cloud Platform (GCP). |
|---|---|
| **Name** | Type a name for the SDN connector object. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval (s)** | Select one of the following options: • Click *Use Default* to use the default interval. • Click *Specify* and specify the interval. |
| **Projects** | Select *Simple* or *Advanced*. When *Advanced* is selected, you can add *GCP Projects*. |
| **Project Name** | Specify the Project Name for the GCP. |
| **Service Account Email** | Specify the Service Account Email for GCP. |
| **Private Key** | Specify the Private Key. |

**4.** Click *OK* to save the connector.

**To complete the SDN connector setup:**

**1.** Import address names or manually create the dynamic firewall address for the SDN connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for

<!-- page 906 -->

SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for the SDN connector. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with the SDN to dynamically populate the firewall address objects with IP addresses.

### Creating IBM Cloud SDN connector

With FortiManager, you can create an SDN connector for IBM Cloud, and then import address names from IBM Cloud to automatically create dynamic objects that you can use in policies. When you install the policies to one or more FortiGate units, FortiGate uses the information to communicate with IBM Cloud and dynamically populate the objects with IP addresses.

When you create an SDN connector for IBM Cloud, you are specifying how FortiGate can communicate directly with IBM Cloud.

**Requirements:**

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with IBM Cloud.

**To create an IBM Cloud SDN connector:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 907 -->

**2.** Under *Private SDN*, select *IBM Cloud*. The *IBM Cloud* screen is displayed.

**3.** Configure the following options, and then click *OK*.

| **Type** | Displays *IBM Cloud*. |
|---|---|
| **Name** | Enter a name for the connector. |
| **Status** | Toggle *On* to enable the SDN connector object. Toggle *OFF* to disable the SDN connector object. |
| **Update Interval(s)** | Specify how often in seconds that the dynamic firewall objects should be updated. |
| **Compute Generation** | Specify the IBM Cloud computer generation. |
| **Region** | Select your IBM Cloud region from the dropdown list. |
| **API Key** | Enter your IBM Cloud API key. |

**4.** Click *OK* to save the connector.

<!-- page 908 -->

**To complete the SDN connector setup:**

**1.** Import address names or create a dynamic firewall address for the IBM Cloud connector. See Importing address names to SDN connectors on page 908 and Configuring dynamic firewall addresses for SDN connectors on page 909. **2.** In the policy package in which you will be creating the new policy, create a firewall policy and include the dynamic firewall address objects for IBM Cloud. See Create a new firewall policy on page 453. **3.** Install the policy package to FortiGate. See Install a policy package on page 432. FortiGate communicates with IBM Cloud to dynamically populate the firewall address objects with IP addresses.

### Importing address names to SDN connectors

After you configure a SDN connector, you can import address names from products, such as ACI, to the SDN connector, and dynamic firewall address objects are automatically created.

When you are importing address names, you must add filters to display the correct instances before importing address names.

You can manually create dynamic firewall address objects for SDN fabric connectors. See Configuring dynamic firewall addresses for SDN connectors on page 909.

**To import address names for SDN connectors:**

**1.** Go to *Policy & Objects > Security Fabric > SDN Connectors*. **2.** In the content pane, right-click the fabric connector, and select *View Connector Objects*. The *Import SDN Connector* dialog box is displayed.

**3.** If your connect supports both IPv4 and IPv6, you can select the *Address Type*. **4.** Create a filter to select the correct instances: **a.** Click *Add Filter*. The *Filter Generator* dialog box is displayed. **b.** Click *Add Filter*, and select a filter. A filtered list of instances is displayed. **c.** Click *OK*. The *Import SDN Connector* dialog box is displayed, and it contains the filter. You can add additional filters, or edit and delete filters. **d.** (Optional) Repeat this procedure to add additional filters.

<!-- page 909 -->

**5.** Select the filters, and click *Import*. The address names are imported and converted to dynamic firewall address objects that are displayed on the *Firewall Objects > Addresses* pane. The name of the dynamic firewall address uses the following naming convention: `<SDN Type>-<random identifier>`. Use the *Details* column and the instance ID to identify the object.

### Import SDN objects from Cisco ACI

You can import SDN objects from ACI connectors by endpoint group (EGP) or using filters.

In order to import SDN objects from ACI connectors by EPG, you must have configured your ACI connector with the *Type: Direct Connection*. See Creating ACI SDN connectors on page 875.

**To import SDN objects from Cisco ACI:**

**1.** Go to *Policy & Objects > Security Fabric > SDN Connector* **2.** In the content pane, right-click the ACI fabric connector under *Private SDN Connector*, and select *Import*. The *Import SDN Connector* dialog box is displayed. **3.** Once the import function has loaded all of the objects, you can choose the *Import Mode*. **a.** Select *By EPG* to import SDN objects by endpoint group. **b.** Select *By Filter* to filter objects by the *IPv4* or *IPv6* address type and click *Add Filter* to add additional filter options and further refine the displayed list of objects. **4.** Enter a *Firewall Address Name*. **5.** Click *Import*.

### Configuring dynamic firewall addresses for SDN connectors

You can create dynamic firewall objects that can be dynamically populated when FortiGate communicates with the SDN platform.

**To configure dynamic firewall addresses using SDN connectors:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*. **2.** In the content pane, click *Create New* and select *Address*. **3.** Configure the firewall address settings for your chosen fabric connector:

| **Category** | Select *Address*. |
|---|---|
| **Name** | Type a name for the firewall address object. |
| **Type** | Select *Dynamic*. |
| **Sub Type** | Select *Fabric Connector Address*. |
| **SDN Connector** | Select the SDN connector. |

**4.** Configure the remaining settings as needed, and click *OK*.

<!-- page 910 -->

**To configure dynamic IPv6 firewall addresses using SDN connectors:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*. **2.** In the content pane, click *Create New* and select *Address*. **3.** Configure the IPv6 firewall address settings for your chosen SDN connector:

| **Category** | Select *IPv6 Address*. |
|---|---|
| **Name** | Type a name for the firewall address object. |
| **Type** | Select *IPv6 Fabric Connector Address*. |
| **SDN** | Select a fabric connector that supports IPv6 addresses. For example, Cisco ACI. |

**4.** Configure the remaining settings as required, and click *OK*.

### Configuring virtual wire pairs

Before you create a virtual wire pair policy, you must create a virtual wire pair.

**To configure virtual wire pairs:**

**1.** Go to *Policy & Objects > Object Configurations*. **2.** In the tree menu, go to *Normalized Interface > Virtual Wire Pair*. **3.** In the content pane, click *Create New*. **4.** Complete the following options, and click *OK*.

| **Name** | Type a name for the virtual wire pair. |
|---|---|
| **Interface Members** | Select two interface members. |
| **Wildcard VLAN** | Toggle *ON* to enable wildcard VLANs for the virtual wire pair. When enabled, all VLAN-tagged traffic can pass through the virtual wire pair, if allowed by the virtual wire pair firewall policies. Toggle *OFF* to disable wildcard VLANs for the virtual wire pair. |

### Using FortiManager as a SDN proxy for AWS connectors

Each FortiGate configured with an AWS SDN connector makes a separate connection request to the AWS server. Having a high volume of devices may result in many simultaneous connections to AWS. For example, having 100 FortiGate devices with AWS connectors results in 100 separate connections to the AWS server.

To improve efficiency and security in these cases, FortiManager can be configured to work as a proxy between the FortiGate devices and AWS. When configured as a proxy, FortiManager will make all requests to the AWS server. The FortiGate devices do not need to be managed by FortiManager to use it as a proxy.

This setting can only be configured in the CLI.

<!-- page 911 -->

When using FortiManager as a proxy to AWS, you must have an admin user on FortiManager with read-write permissions for JSON API Access. It is recommended that you also increase the login-max setting in *Advanced Options* to allow for the maximum number of logins (256) for the user since this FortiManager will receive login requests from each FortiGate when making requests to the AWS server.

**To configure FortiManager as proxy to AWS:**

**1.** On each FortiGate, configure the SDN-Proxy object.

```
config system sdn-proxy
    edit <sdn-proxy name>
        set type fortimanager
        set server <FortiManager address>
        set username <username>
        set password <password>
    next
end
```

**2.** On each FortiGate, configure the SDN connector to use the FortiManager proxy object.

```
config system sdn-connector
    edit <connector name>
        set proxy <sdn-proxy name>
        set use-metadata-iam disable
        set access-key <access>
        set secret-key <secret>
        set region <region>
    next
end
```

On FortiManager, you can manage the sdnproxy daemon with the following commands:

- **Restart the sdnproxy daemon**:

```
diagnose test application sdnproxyd <interger>
```

- **Show debug logs**:

```
diagnose debug application sdnproxy <debug level (0 - 8)>
```

### Using FortiManager as a SDN proxy for GCP connectors

Each FortiGate configured with a GCP SDN connector makes a separate connection request to the GCP server. Having a high volume of devices may result in many simultaneous connections to GCP. For example, having 100 FortiGate devices with GCP connectors results in 100 separate connections to the GCP server.

To improve efficiency and security in these cases, FortiManager can be configured to work as a proxy between the FortiGate devices and GCP. When configured as a proxy, FortiManager will make all requests to the GCP server. The FortiGate devices do not need to be managed by FortiManager to use it as a proxy.

<!-- page 912 -->

This setting can only be configured in the CLI.

When using FortiManager as a proxy to GCP, you must have an admin user on FortiManager with read-write permissions for JSON API Access. It is recommended that you also increase the login-max setting in *Advanced Options* to allow for the maximum number of logins (256) for the user since this FortiManager will receive login requests from each FortiGate when making requests to the GCP server.

**To configure FortiManager as a proxy to GCP:**

**1.** On each FortiGate, configure the SDN-Proxy object.

```
config system sdn-proxy
    edit <sdn-proxy name>
        set type fortimanager
        set server <FortiManager address>
        set username <username>
        set password <password>
    next
end
```

**2.** On each FortiGate, configure the SDN connector to use the FortiManager proxy object.

```
config system sdn-connector
    edit <connector name>
        set proxy <sdn-proxy name>
        set use-metadata-iam disable
        set access-key <access>
        set secret-key <secret>
        set region <region>
    next
end
```

On FortiManager, you can manage the sdnproxy daemon with the following commands:

- **Restart the sdnproxy daemon**:

```
diagnose test application sdnproxyd <interger>
```

- **Show debug logs**:

```
diagnose debug application sdnproxy <debug level (0 - 8)>
```

### Using FortiManager as a SDN proxy for Azure connectors

Each FortiGate configured with an Azure SDN connector makes a separate connection request to the Azure server. Having a high volume of devices may result in many simultaneous connections to Azure. For example, having 100 FortiGate devices with Azure connectors results in 100 separate connections to the Azure server.

<!-- page 913 -->

To improve efficiency and security in these cases, FortiManager can be configured to work as a proxy between the FortiGate devices and Azure . When configured as a proxy, FortiManager will make all requests to the Azure server. The FortiGate devices do not need to be managed by FortiManager to use it as a proxy.

This setting can only be configured in the CLI.

When using FortiManager as a proxy to Azure, you must have an admin user on FortiManager with read-write permissions for JSON API Access. It is recommended that you also increase the login-max setting in Advanced Options to allow for the maximum number of logins (256) for the user since this FortiManager will receive login requests from each FortiGate when making requests to the Azure server.

**To configure FortiManager as a proxy to Azure:**

**1.** On each FortiGate, configure the SDN-Proxy object.

```
config system sdn-proxy
    edit <sdn-proxy name>
        set type fortimanager
        set server <FortiManager address>
        set username <username>
        set password <password>
    next
end
```

**2.** On each FortiGate, configure the SDN connector to use the FortiManager proxy object.

```
config system sdn-connector
    edit <connector name>
        set proxy <sdn-proxy name>
        set use-metadata-iam disable
        set access-key <access>
        set secret-key <secret>
        set region <region>
    next
end
```

On FortiManager, you can manage the sdnproxy daemon with the following commands:

- **Restart the sdnproxy daemon**:

```
diagnose test application sdnproxyd <interger>
```

- **Show debug logs**:

```
diagnose debug application sdnproxy <debug level (0 - 8)>
```

<!-- page 914 -->
## Threat Feeds

You can use the *Fabric View > External Connectors* pane to create the following types of threat feed connectors:

- FortiGuard Category Threat Feed

- IP Address Threat Feed

- Domain Name Threat Feed

- Malware Hash Threat Feed

- MAC Address Threat Feed

Threat feed connectors dynamically import an external block list. The block list is a text file that contains a list of either addresses or domains and resides on an HTTP server. You use block lists to deny access to source or destination IP addresses in web filter and DNS filter profiles, SSL inspection exemptions, and as sources or destinations in proxy policies.

This section contains the following topic:

- Creating threat feed connectors on page 914

### Creating threat feed connectors

You can create threat feed connectors for FortiGuard categories, firewall IP addresses, domain names, malware hashes, and MAC addresses.

**To create threat feed connectors:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Threat Feeds*, select *FortiGuard Category Threat Feed*, *IP Address Threat Feed*, *Domain Name* *Threat Feed*, *Malware Hash Threat Feed*, or *MAC Address Threat Feed*, and click *Next*. **3.** Configure the following options, and then click *OK*:

| **Name** | Type a name for the fabric connector object. |
|---|---|
| **Status** | Toggle *On* to enable the fabric connector object. Toggle *OFF* to disable the fabric connector object. |
| **Update Method** | Select the update method: • **External Feed**: The threat feed will periodically fetch entries from the URI using HTTP or HTTPS. • **Push API**: The threat feed receives entry updates from webhook requests to the FortiGate REST API. |
| **URL of external resource** | Select the external resource file using one of the following options: • **Specify**: Select this method to provide the URL to an external text file. The path must start with `http://`, `https://`, `stix://` or `fmg://`, for example, `http://example.com/url`. • **From FortiManager**: Select this method to choose an external |
|  | resource that is hosted on the FortiManager. For more information, see External resources on page 1060. |
| **HTTP Basic Authentication** | Toggle *On* to enable basic HTTP authentication, and type a username and password. Toggle *Off* to disable basic HTTP authentication. |
| **Category ID** | Type the category ID. The ID is between 192 and 221. Available only when *Type* displays *FortiGuard Category* or *Domain List*. |
| **Refresh Rate** | The time in minutes to refresh the external resource. |
| **Source IP** | Enter the source IP address. This field supports metadata variables. You can alternatively configure this setting per-device using the Per-Device Mapping option. |
| **Comments** | (Optional) Type comments about the connector. |
| **Advanced Options** | Configure advanced options for the threat feed. |
| **Per-Device Mapping** | Threat feeds support per-device mapping for the *Source IP*. Click *Create New* to configure a new per-device mapping for the threat feed by specifying the *Mapped Device* and *Source IP*. The specified source IP will be installed to the mapped device when an install is performed. The source IP will not be installed for any devices using the default source IP of 0.0.0.0. For more information on per-device mapping, see Per-device and per- platform dynamic mapping on page 606. |

<!-- page 915 -->

## Endpoint/Identity

You can use the *Fabric > External Connectors* pane to create the following types of Endpoint/Identity connectors:

- Poll Active Directory Server

- Fortinet Single Sign-On (FSSO) Agent

- RADIUS Single Sign-On Agent

- User pxGrid

- User ClearPass

- VMware NSX-T

- VMware vCenter

- Symantec Endpoint Protection

- Exchange Server

- JSON API Connector

- Guardicore

- Microsoft Azure

- Cisco ACI

<!-- page 916 -->

SSO connectors integrate single sign-on (SSO) authentication in networks. SSO allows users to enter their credentials once and have those credentials reused when they access other network resources through FortiGate.

This section contains the following topics:

- Creating Active Directory connectors on page 916

- Creating FSSO connectors on page 916

- Creating RADIUS connectors on page 918

- Creating Cisco pxGrid connectors on page 918

- Creating ClearPass connectors on page 926

- Creating VMware NSX-T connectors on page 943

- Creating VMware vCenter connectors on page 950

- Creating Guardicore connectors on page 955

- Creating Microsoft Azure connectors on page 960

- Creating Application Centric Infrastructure (ACI) connectors on page 964

- Creating JSON API connectors on page 954

### Creating Active Directory connectors

You can create SSO/identity connectors for Active Directory servers. This connector configures polling of Active Directory servers for FSSO.

**To create Active Directory connectors:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Endpoint/Identity*, select *Poll Active Directory Server*. **3.** Configure the following options, and click *OK*:

| **Server Name/IP** | Type the name or IP address for the Active Directory server. |
|---|---|
| **Local User** | Type the user name required to log into the Active Directory server. |
| **Password** | Type the password required to log into the Active Directory server. |
| **Enable Polling** | Toggle *On* to enable polling of the Active Directory server. Toggle *OFF* to disable this feature. |
| **LDAP Server** | Select the LDAP server name from the list. The LDAP server name is used in LDAP connection strings. |

### Creating FSSO connectors

You can create SSO/identity connectors for Fortinet single sign-on (FSSO) agents.

FSSO is the authentication protocol by which users can transparently authenticate to FortiGate, FortiClient EMS, FortiAuthenticator, and FortiCache devices.

<!-- page 917 -->

**To create FSSO connectors:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Endpoint/Identity*, select *Fortinet Single Sign-on Agent*. **3.** Configure the following options, and click *OK*:

| **Name** | Type a name for the connector object. |
|---|---|
| **Type** | Select the FSSO connector type as either *Active Directory /* *FortiAuthenticator* or *FortiNAC*. |
| **FSSO Agent** | Complete the *IP/Name*, *Password*, and *Port* options for each unit that will act as an SSO agent. |
| **User Group Source** | Specify whether to get FSSO groups from a *Collector Agents*, *Via* *FortiGate*, or *Local*. |
| **User Groups** | Displays imported FSSO groups from the selected source. This field is only displayed when the *User Group Source* is *Collector* *Agents* or *Via FortiGate*. |
| **LDAP Server** | Select the LDAP server. You can create a new LDAP server by clicking the add icon, or choose an existing LDAP server from the dropdown list. This field is only displayed when the *User Group Source* is *Local*. |
| **Proactively Retrieve from** **LDAP** | (Optional) Toggle this field *On* to proactively retrieve from the LDAP server. |
| **Select LDAP Groups** | Select the LDAP groups by choosing *Remote Server* or *Manually Specify*. When *Manually Specify* is selected, you can add each LDAP group in the *Group Name* field. This field is only displayed when the *User Group Source* is *Local*. |
| **SSL** | (Optional) Toggle this field *On* to enable SSL encryption. When enabled, the *SSL Trusted Certificate* field is displayed where you can specify the SSL certificate. |
| **Per-Device Mapping** | (Optional) Toggle *On* to set per-device mappings between FortiGate units and FSSO agents, and then create the mappings. Toggle *OFF* to disable this feature. |
| **Advanced Options** | Expand to view and configure advanced options for Fortinet single sign- on agents. For details, see the *FortiOS CLI Reference*. |

When you have an FSSO polling server configured on the FortiManager fabric connector, FortiManager will import and install all *fsso-polling* objects to managed FortiGate devices in the ADOM, including to devices that do not have references to the polling objects in their policies. *user* *adgrp* objects are also imported and installed if any *fsso-polling* objects are copied.

<!-- page 918 -->

### Creating RADIUS connectors

You can create an SSO/identity connector for RADIUS single sign-on (RSSO) agents. Only one RADIUS connector can exist at one time.

**To create RADIUS connectors:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Endpoint/Identity*, select *RADIUS Single Sign-On Agent*. **3.** Configure the following options, and click *OK*:

| **Name** | Type the name of the RADIUS SSO agent. |
|---|---|
| **Use RADIUS Shared Secret** | Toggle *On* to enable the use of a RADIUS shared secret between collector agent and RADIUS server, and then enter the shared secret. Toggle *OFF* to disable this feature. |
| **Send RADIUS Responses** | Toggle *On* to send RADIUS response packets after receiving start and stop records. Toggle *OFF* to disable this feature. |
| **Advanced Options** | Expand to view and configure advanced options for RADIUS single sign- on agents. For details, see the *FortiOS CLI Reference*. |

### Creating Cisco pxGrid connectors

Cisco pxGrid for FortiManager centralizes the updates from pxGrid for all FortiGate devices, and leverages the efficient FSSO protocol to apply dynamic policy updates to FortiGate.

FortiManager supports ISE distributed deployment including up to two PAN/MnT nodes and up to four Pxgrid nodes.

You can create multiple Cisco pxGrid connectors per ADOM.

### Requirements

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with Cisco pxGrid.

- The Cisco ISE server is configured, and the certificate is downloaded.

- pxGrid version 2.0 and ISE version 3.4.

### Supported pxGrid session status

When the pxGrid connector is created, FortiManager will process events with the following states:

| Started | The session is now active and fully tracked by ISE. |
|---|---|
| Postured | The client is compliant with a certain policy check. |
| Disconnected | The session is terminated and removed from pxGrid. |

<!-- page 919 -->

When the pxGrid connector is created, FortiManager will only process events with state "`Started`", `Postured`", or "`Disconnected`". All other Session Statuses possible on ISE, such as "`Authenticated`", are ignored by FortiManager. A Security Group must be defined. Users with null a Security Group are ignored by FortiManager.

FortiManager should be configured with a DNS server capable of resolving the FQDN of all Cisco ISE nodes used in the pxGrid setup. This is required because the pxGrid payload received by FortiManager from the *Monitoring* nodes will likely reference the FQDNs of the ISE pxGrid nodes.

### Configuration

**To configure the Cisco ISE server:**

**1.** Create a Security Group: Go to *ISE > Work Centers > TrustSec > Components > Security Groups*. Click *Add*.

**2.** Create a User Identity Group: Go to *ISE > Administration > Identity Management > Groups > User Identity* *Groups*. Click *Add*.

**3.** Create a user and add it to User Identity Group: Go to *ISE > Administration > Identity Management >* *Identities*. Click *Add*.

<!-- page 920 -->

**4.** Match the Security Group with User Identity Group in the policy: Go to *ISE > Work Centers >TrustSec >* *Components > Policy Sets*. Right-click and go to *Authorization policy > Basic_Authenticatied _Access* and click *Edit* to match the Security Group with the User Identity Group.

**5.** Generate the pxGrid certificate and download it to the local computer: Go to *ISE > Administration > pxGrid* *Services > Certificate* and select *Generate pxGrid Certificates*.

<!-- page 921 -->

**6.** See log for current users: Go to *ISE > Operations > RADIUS > Live Logs*.

**7.** See live sessions of current users: Go to *ISE > Operations > RADIUS > Live Sessions*.

**To configure FortiManager:**

**1.** Go to *System Settings > Certificates*, and click *Create New/Import > Certificate*. Import the downloaded certificate. **2.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **3.** Under *Endpoint/Identity*, select *User pxGrid*. **4.** Configure the following options, and click *Apply & Refresh* to create the User pxGrid connector and import the SSO/Identity Connector User Groups from pxGrid:

<!-- page 922 -->

| **Name** | Type a name for the fabric connector object. |
|---|---|
| **Status** | Toggle *On* to enable the fabric connector object. Toggle *OFF* to disable the fabric connector object. |
| **Server** | Type the IP address or FQDN of the primary MnT node for Cisco ISE server. |
| **CA Certificate** | Select the imported CA Certificate. |
| **Client Certificate** | Select the imported Client Certificate. |

| **secondary-server** | (Optional) Type the IP address or FQDN of the secondary MnT node for Cisco ISE server. FortiManager will try to connect to the IP address specified as the *Server* first, and if it fails, will attempt to connect to this secondary server. FortiManager supports ISE distributed deployment including up to two PAN/MnT nodes and up to four Pxgrid nodes. |
|---|---|

**Approving FortiManager in Cisco ISE:**

You must approve the pending FortiManager in Cisco ISE by going to *Administrator > pxGrid* *Services > Clients* and selecting and approving the FortiManager. You can enable *Automatically Approve New Accounts* in *Administrator > pxGrid Services >* *Settings* to automatically approve new certificate-based accounts but you must manually approve any existing FortiManager devices that are pending approval before the feature can be enabled. For more information about client approval, see the Cisco ISE documentation.

Once user group information is imported from the pxGrid connector, you can view the *Name*, *IP Address*, *Device Type* and *Session State* information for connected users. You can also see this information in the CLI. See CLI for FortiManager and FortiGate on page 924.

<!-- page 923 -->

**5.** (Optional) You can manually begin an import from the pxGrid connector through one of the following methods:

- Go to *Policy & Objects > Security Fabric > Endpoint/Identity*, ensure the *Status* of the connector is enabled, then select the connector and click *More > Import*.

- Go to *Fabric View > External Connectors*, edit the pxGrid connector, and click *Apply & Refresh*.

### Creating policies with pxGrid user groups

**To create a policy using pxGrid user groups:**

**1.** Go to *Policy & Objects > User & Authentication > User Groups* and create a new group (for example, ISEgroup). **2.** Set the type as *FSSO/SSO Connectors*, and select the *pxGrid* user groups imported to FortiManager. **3.** Create a policy using the new user group and install the policy to FortiGate.

**4.** Go to *Fabric View > External Connectors*. Click the *Monitor* icon to see the users currently logged in.

<!-- page 924 -->

**5.** Log on to FortiGate to view the new user group (ISEgroup).

**6.** On the FortiGate command line, use the `diagnose debug authd fsso` list to monitor the current user list.

### CLI for FortiManager and FortiGate

**Command line interface for FortiManager:**

```
config system connector
 set
       fsso-refresh-interval FSSO refresh interval (60 - 1800 seconds).
       fsso-sess-timeout FSSO session timeout (30 - 600 seconds).
       px-svr-timeout pxGrid server timeout (30 - 600 seconds).
```

Realtime monitor debug to watch server connection:

```
diag debug application connector 255
```

Show retrieved Active Directory group:

```
diag system print connector <adom name> <user group name>
```

<!-- page 925 -->
**Command line interface for FortiGate:**

```
diag debug authd fsso server-status
diag debug authd fsso list-------> show connected users
----FSSO logons----
IP: 192.168.1.19
                  User: test2
                               Groups: px_fc1_security_grp1
                                                            Workstation:
                                                                          MemberOf: fscs1
IP: 192.168.1.20
                  User: test2
                               Groups: px_fc1_security_grp1
                                                            Workstation:
                                                                          MemberOf: fscs1
Total number of logons listed: 2, filtered: 0
----end of FSSO logons----
diag debug authd fsso refresh-logon
diag debug authd fsso refresh-group
```

**To view pxGrid connected users in the FortiManager CLI:**

**1.** In the FortiManager CLI, enter the following command:

```
diagnose system print connector <adom> pxgrid <connector_name> <optional_filter/tag>
```

For example, the command is run to view connected user information from a pxGrid connector without any filters:

```
diagnose system print connector root pxgrid bug-1231196-ISE
User List:
idx: 0; key: 1.1.1.1-1.1.1.1; name: user123; state: 1; grpname: pxgrid-ISE_Developers; start_
ip: 1.1.1.1; end_ip: 1.1.1.1; grpidx: 4
-------Filter Attrs------device_type: VMWare-Device; session_state: STARTED;
Group List:
idx: 0; id: 92bb1950-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_ANY; tag: 65535; desc: Any
Security Group; flags: 0
idx: 1; id: 934557f0-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Auditors; tag: 9; desc:
Auditor Security Group; flags: 0
idx: 2; id: 935d4cc0-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_BYOD; tag: 15; desc: BYOD
Security Group; flags: 0
idx: 3; id: 9370d4c0-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Contractors; tag: 5; desc:
Contractor Security Group; flags: 0
idx: 4; id: 93837260-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Developers; tag: 8; desc:
Developer Security Group; flags: 0
idx: 5; id: 9396d350-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Development_Servers; tag:
12; desc: Development Servers Security Group; flags: 0
idx: 6; id: 93ad6890-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Employees; tag: 4; desc:
Employee Security Group; flags: 0
idx: 7; id: 93c66ed0-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Guests; tag: 6; desc: Guest
Security Group; flags: 0
idx: 8; id: 93e1bf00-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Network_Services; tag: 3;
desc: Network Services Security Group; flags: 0
idx: 9; id: 93f91790-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_PCI_Servers; tag: 14; desc:
PCI Servers Security Group; flags: 0
idx: 10; id: 940facd0-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Point_of_Sale_Systems;
tag: 10; desc: Point of Sale Security Group; flags: 0
idx: 11; id: 9423aa00-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Production_Servers; tag:
11; desc: Production Servers Security Group; flags: 0
idx: 12; id: 9437a730-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Production_Users; tag: 7;
desc: Production User Security Group; flags: 0
idx: 13; id: 944b2f30-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Quarantined_Systems; tag:
255; desc: Quarantine Security Group; flags: 0
idx: 14; id: 94621290-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Test_Servers; tag: 13;
desc: Test Servers Security Group; flags: 0
idx: 15; id: 947832a0-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_TrustSec_Devices; tag: 2;
desc: TrustSec Devices Security Group; flags: 0
idx: 16; id: 92adf9f0-8c01-11e6-900c-525400b41111; name: pxgrid-ISE_Unknown; tag: 0; desc:
Unknown Security Group; flags: 0
Summary:
matched: user number = 1, changed user number = 0, adgrp number = 17
```

<!-- page 926 -->
You can use the *Session State* and *Device Type* as keywords to filter the command output. For example, the command is run to view connected user information from a pxGrid connector with the *STARTED* Session State filter.

```
diagnose system print connector root pxgrid bug-1231196-ISE STARTED
User List:
idx: 0; key: 1.1.1.1-1.1.1.1; name: user123; state: 1; grpname: px_bug-1231196-ISE_Developers;
start_ip: 1.1.1.1; end_ip: 1.1.1.1; grpidx: 4
-------Filter Attrs------device_type: VMWare-Device; session_state: STARTED;
Summary:
matched: user number = 1, changed user number = 0, adgrp number = 0
```

### Creating ClearPass connectors

ClearPass Policy Manager (CCPM) is a network access system that can send information about authenticated users to third party systems, such as a FortiGate or FortiManager. ClearPass connector for FortiManager centralizes updates from ClearPass for all FortiGate devices and leverages the efficient FSSO protocol to apply dynamic policy updates to FortiGate.

You can create multiple ClearPass connectors per ADOM.

**Requirements:**

- FortiGate is managed by FortiManager and configured to work with ClearPass.

- JSON API is exposed, allowing ClearPass to call it.

**To configure ClearPass:**

**1.** Log in to *ClearPass Policy Manager*. **2.** Create roles: **a.** Go to *Configuration > Identity > Roles*. **b.** Click *Add*. **c.** Configure the following fields, and click *Save*.

<!-- page 927 -->

| **Name** | Enter a role name. Example: *mytest1* |
|---|---|
| **Description** | Optionally, enter a description. |

FortiManager will get this group as an Active Directory group. **3.** Create local users: **a.** Go to *Configuration > Identity > Local Users*. **b.** Click *Add*. **c.** Configure the following settings, and click *Add*.

| **User ID** | Enter a user ID. Example: *test1*. |
|---|---|
| **Name** | Enter a name. Example: *testUser1*. |
| **Password** | Enter and verify the user's password. Example: *qa1234*. |
| **Enable User** | Enable the checkbox to enable the user. |
| **Role** | Select the role for the user. Example: The role *mytest1* that was created in the previous step is selected. |

<!-- page 928 -->

**4.** Add your network device. Network devices are the devices which acts as a gateway for users and endpoints to connect to the preferred network (for example, FortiGates, wireless LAN controllers, ethernet switches, wireless access points, and VPN concentrators). In this example, an Ubuntu simulator with an IP address of `10.3.113.61` is used as a simulated network device to send user login/logout requests. Network devices should be configured as per the needs of your own real environment. **a.** Go to *Configuration > Network > Devices*. **b.** Click *Add*. **c.** Configure the following settings, and click *Add*:

| **Name** | Enter a name. Example: *Ubuntu_test*. |
|---|---|
| **IP or Subnet Address** | Enter the IP address or subnet for the network device. Example: *10.3.113.61*. |
| **RADIUS Shared Secret** | Enter the RADIUS shared secret. Example, *qa1234*. |
| **Vendor Name** | Specify the name of the vendor. Example, *Unix*. |

<!-- page 929 -->

**5.** Configure FortiManager to get packets from ClearPass: **a.** Add FortiManager as the Endpoint Context Server: **i.** Go to *Administration > External Servers > Endpoint Context Servers*. **ii.** Click *Add*. **iii.** Configure the following:

| **Server Type** | *Generic HTTP*. |
|---|---|
| **Server Name** | Enter the FortiManager IP address. Example: The FortiManager IP address in this example is *10.3.113.57*. |
| **Authentication Method** | *Basic*. |
| **Username** | Enter the name of the FortiManager administrator. Example: The default administrator named *admin* is used. |

**b.** Create Endpoint Context Server *Login* action for FortiManager: **i.** Go to *Administration > Dictionaries > Context Server Actions* **ii.** Click *Add*. **iii.** On the *Action* tab, configure the following:

| **Server Type** | *Generic HTTP* |
|---|---|
| **Server Name** | Enter the FortiManager IP address. Example: The FortiManager IP address in this example is *10.3.113.57*. |
| **Action Name** | Enter a name for the action. Example: *Frank-FMG-login*. |
| **Description** | Enter a description for the action. |
|  | Example: *Inform FortiManager that the user logged on*. |
| **HTTP Method** | *POST* |
| **Authentication Method** | *Basic* |
| **URL** | */jsonrpc/connector/user/login* |

<!-- page 930 -->

**iv.** On the *Header* tab, configure the following:

| **Header Name** | *Content-Type* |
|---|---|
| **Header Value** | *application/json* |

**v.** On the *Content* tab, configure the following, and click *Save*:

<!-- page 931 -->

| **Content-Type** | *JSON* |
|---|---|
| **Content** | Enter the following JSON: `{` `"adom": "root",` `"connector": "test", <--------the connector name created` `on FortiManager` `"user": "%{Authentication:Username}",` `"role": "%{Tips:Role}",` `"ip-addr": "%{ip}"` `}` |

**c.** Create Endpoint Context Server *Logout* action for FortiManager: **i.** Go to *Administration > Dictionaries > Context Server Actions* **ii.** Click *Add*. **iii.** On the *Action* tab, configure the following:

| **Server Type** | *Generic HTTP* |
|---|---|
| **Server Name** | Enter the FortiManager IP address. Example: The FortiManager IP address in this example is *10.3.113.57*. |
| **Action Name** | Enter a name for the action. Example: *Frank-FMG-logout*. |
| **Description** | Enter a description for the action. Example: *Inform FortiManager that the user logged out*. |
| **HTTP Method** | *POST* |
| **Authentication Method** | *Basic* |
| **URL** | */jsonrpc/connector/user/logout* |

<!-- page 932 -->

**iv.** On the *Header* tab, configure the following:

| **Header Name** | *Content-Type* |
|---|---|
| **Header Value** | *application/json* |

**v.** On the *Content* tab, configure the following, and click *Save*:

| **Content-Type** | *JSON* |
|---|---|
| **Content** | Enter the following JSON: `{` `"adom": "root",` `"connector": "test",` `"user": "%{Authentication:Username}",` `"role": "%{Tips:Role}",` `"ip-addr": "%{ip}"` `}` |

**d.** Check that the actions are added to the server: **i.** Go to *Administration > External Servers > Endpoint Context Servers > {Server Name} > Actions*. **ii.** Locate the two configured actions.

<!-- page 933 -->

**6.** Create a profile: **a.** Go to *Configuration > Enforcement > Profiles*. **b.** Click *Add*. **c.** On the *Profile* tab, configure the following:

| **Template** | *Session Notification Management* |
|---|---|
| **Name** | Enter a name. Example: *FortiManager Login and Logout* |
| **Description** | Enter a description. Example: *FortiManager - Initial SSO integration testing*. |
| **Type** | *Post_Authentication* |

<!-- page 934 -->

**d.** On the *Attributes* tab, configure the following attributes, and click *Save*.

| **Type** | **Name** | **Value** |
|---|---|---|
| Session-Notify | Server Type | Generic HTTP |
| Session-Notify | Login Action | Frank-FMG-login |
| Session-Notify | Logout Action | Frank-FMG-logout |
| Session-Notify | Server IP | 10.3.113.57 |

**7.** Create a policy: **a.** Go to *Configuration > Enforcement > Policies*. **b.** Click *Add*. **c.** On the *Enforcement* tab, configure the following:

| **Name** | Enter a policy name. Example: *FortiManager testing* |
|---|---|
| **Enforcement Type** | *RADIUS*. |
| **Default Profile** | *Allow Access Profile*. |

<!-- page 935 -->

**d.** On the *Rules* tab, configure the following, and click *Save*.

| **Conditions** | Configure the conditions for the rule. In this example, the following conditions are set: • Type: *Date* • Name: *Date-Time* • Operation: *EXISTS* |
|---|---|
| **Profile Names** | Select the profile. Example: *[Post Authentication][FortiManager - Login and Logout]* |

**8.** Create services: **a.** Go to *Configuration > Services*. **b.** Click *Add*.

<!-- page 936 -->

**c.** On the *Service* tab, configure the following:

| **Name** | Enter the service name. Example: *API Test Access OAuth2 API User Access* |
|---|---|
| **Description** | Enter a description. Example: *Authentication service for API access using OAuth2*. |
| **Type** | *Aruba Application Authentication* |
| **Status** | *Enabled* |

**d.** On the *Authentication* tab, set *Authentication Sources* to:

```
[Local User Repository] [Local SQL DB]
[Admin User Repository] [Local SQL DB]
```

**e.** On the *Enforcement* tab, configure the following, and click *Save*:

| **Enforcement Policy** | *[Guest Operator Logins]* |
|---|---|
| **Description** | Enter a description. Example: *Enforcement policy controlling access to Guest application*. |
| **Default Profile** | *[Deny Application Access Profile]* |
| **Rules Evaluation Algorithm** | *first-applicable*. |
| **Conditions** | Create the following two conditions: **Conditions** **Enforcement Profiles** **1.** (Tips:Role EQUALS [User Authenticated]) [Operator Login - Local Users] |

|  | **Conditions** | **Enforcement Profiles** |
|---|---|---|
| **1.** | (Tips:Role EQUALS [User Authenticated]) | [Operator Login - Local Users] |

<!-- page 937 -->

> **Conditions** **Enforcement Profiles** *AND* (Authentication:Source EQUALS [Local User Repository]) **2.** (Tips:Role EQUALS [User Authenticated]) *AND* (Authentication:Source EQUALS [Admin User Repository]) [Operator Login - Admin Users]

|  | **Conditions** | **Enforcement Profiles** |
|---|---|---|
|  | *AND* (Authentication:Source EQUALS [Local User Repository]) |  |
| **2.** | (Tips:Role EQUALS [User Authenticated]) *AND* (Authentication:Source EQUALS [Admin User Repository]) | [Operator Login - Admin Users] |

**f.** Click *Add* again to add another service. **g.** Configure the following, and click *Save*.

| **Tab** | **Setting** | **Configuration** |
|---|---|---|

> **Service**

| **Name** | Enter a name. Example: *AuthN user for Fortimanager Testing* |
|---|---|
| **Description** | Enter a description. Example: *Authorization service for AirGroup device access* |
| **Type** | *RADIUS Enforcement ( Generic )* |
| **Status** | *Enabled* |
| **Service Rule** | Create the following: |

<!-- page 938 -->

| **Tab** | **Setting** | **Configuration** |
|---|---|---|
|  |  | **Type** **Name** **Operator** **Value** Radius:IEFT NAS-IP- Address EQUALS 10.0.0.1 |

| **Type** | **Name** | **Operator** | **Value** |
|---|---|---|---|
| Radius:IEFT | NAS-IP- Address | EQUALS | 10.0.0.1 |

> **Authentication**

| **Authentication** **Methods** | *[PAP]* |
|---|---|
| **Authentication** **Sources** | *[Local User Repository] [Local SQL DB]* |

> **Enforcement**

| **Enforcement** **Policy** | Select your enforcement policy. Example: *fortimanager testing* |
|---|---|
| **Default Profile** | *[AllowAccess Profile]* |
| **Rules Evaluation** **Algorithm** | *evaluate-all* |
| **Conditions** | Create the following condition: **Conditions** **Enforcement Profiles** **1.** (GuestUser:Company Name NOT_EQUALS ABCDE) [FortiManager-login and Logout] |

|  | **Conditions** | **Enforcement Profiles** |
|---|---|---|
| **1.** | (GuestUser:Company Name NOT_EQUALS ABCDE) | [FortiManager-login and Logout] |

**9.** Configure the administrator the FortiManager fabric connector uses to access CPPM APIs: **a.** Go to *Administration > Admin Users*. **b.** Click *Add*.

<!-- page 939 -->

**c.** Configure the following, and click *Save*:

| **User ID** | Enter a user ID. Example: *admin*. |
|---|---|
| **Name** | Enter a name. Example: *admin*. |
| **Password** | Enter a password for the admin. Example: *qa987654*. |
| **Verify Password** | Enter the password again. |
| **Enable User** | Enable the checkbox to enable the user. |
| **Privilege Level** | *API Administrator*. |

**10.** Create an API Client: **a.** Log in to *ClearPass Guest*.

**b.** Go to *Administration > API Services > API Clients*. **c.** Click *Create API Client*. **d.** Configure the following, and click *Save*.

| **Client ID** | Enter the name for the API client. Example: *test*. |
|---|---|
| **Description** | Add a description. Example: *FMG login from it*. |
| **Enabled** | *Enable API client*. |
| **Operator Profile** | *Super Administrator* |
| **Grant Type** | *Username and password credentials (grant_type=password)* |
| **Public Client** | *This client is public (trusted) client* |
| **Refresh Token** | *Allow the use of refresh tokens for this client* |

<!-- page 940 -->

**To configure FortiManager:**

**1.** Log in to FortiManager. **2.** Run the following CLI command to give the administrator Read-Write JSON API access. This example uses the "admin" administrator.

```
config system admin user
    edit
          admin
        set rpc-permit read-write
    next
end
```

**3.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed.

<!-- page 941 -->

**4.** Under *Endpoint/Identity*, select *User ClearPass*. **5.** Configure the connector as follows, and click *OK*:

| **Name** | Enter a name for the connector. This name must be same as the one used in the ClearPass actions. Example: *test*. |
|---|---|
| **Status** | Toggle the status to the *ON* position. |
| **Server** | Enter the ClearPass IP address. Example: In this example, the IP address is *10.3.113.102*. |
| **Client** | Enter the previously created ClearPass API client name. Example: *test*. |
| **User** | Enter the ClearPass login name. Example: *admin*. |
| **Password** | Enter the ClearPass login password. Example: *qa1234*. |

<!-- page 942 -->

**6.** Get the role and user from ClearPass: **a.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **b.** Click the monitor icon on the ClearPass Connector to view the roles and users from ClearPass. Users with green icons are currently logged in. **7.** Create the address group with members from ClearPass: **a.** On the FortiManager, go to *Policy & Objects > User & Authentication > User Groups*. **b.** Click *Create New*. **c.** Configure the following, and click *OK*.

| **Group Name** | Enter a name for the user group. Example: *cpp1*. |
|---|---|
| **Type** | *FSSO/SSO Connectors* |
| **Members** | Select members from ClearPass. Example: *ClearPass adgrp*. |

<!-- page 943 -->

**8.** Use the new user group in a policy to install it to FortiGate. **9.** Confirm that the group was installed on the FortiGate: **a.** On the FortiGate, go to *User & Device > User Groups*. The group will be in the user group list. **b.** Edit the group to view its members. **c.** In the CLI console, enter the following:

```
# diagnose debug authd fsso list
----FSSO logons----
IP: 10.210.15.185
                   User: user1
                                Groups: cp_test_Finance
                                                        Workstation:
                                                                      MemberOf: cpp1
Total number of logons listed: 1, filtered: 0
----end of FSSO logons----
```

### Creating VMware NSX-T connectors

FortiManager supports VMware NSX-T connectors.

After configuration is complete, FortiManager can retrieve security groups and IP addresses from VMware NSX-T manager and store them as dynamic firewall address objects. A FortiGate that is deployed by the registered VMware NSX-T service can connect to FortiManager to receive dynamic objects for VMware NSX-T.

Following is an overview of the steps required to set up a VMware NSX-T connector:

**1.** Enabling read-write JSON API access on page 943 **2.** Creating a fabric connector for VMware NSX-T on page 944 **3.** Configure registered services on page 946 **4.** Configure the NSX-T Manager on page 947 **5.** Use the groups in a FortiManager policy on page 949

### Enabling read-write JSON API access

A VMware NSX-T connector requires read-write access to the FortiManager JSON API.

<!-- page 944 -->

The JSON API registers a service with VMware NSX-T manager and retrieves object updates from VMware NSX-T manager.

**To enable read-write JSON API access:**

**1.** On FortiManager, go to *System Settings > Administrators*. **2.** Select your Administrator account, and click *Edit*. **3.** From the *JSON API Access* dropdown, select *Read-Write*, and click *OK*. The FortiManager will log you out to activate the settings.

### Creating a fabric connector for VMware NSX-T

In FortiManager, create a fabric connector for VMware NSX-T.

NSX-T connector configuration is not specific to the ADOM in which it is created. NSX-T connectors with the same IP address cannot be created in different ADOMs.

**To configure an NSX-T connector on FortiManager:**

**1.** Log into FortiManager. **2.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **3.** Click *Create New > NSX-T Connector*.

NSX-T connectors can also be created from *Fabric View > Fabric > External Connectors* in FortiManager.

<!-- page 945 -->

**4.** Configure the following parameters for the new NSX-T connector, and click *OK*.

| **Name** | Enter a name for the connector. |
|---|---|
| **Status** | Toggle the status to *ON* or *OFF*. |
| **NSX-T Manager Configurations** |  |

| **Server** | Configure the server address for NSX-T Manager. |
|---|---|
| **User** | Enter your NSX-T username. |
| **Password** | Enter your NSX-T password. |

> **FortiManager Configurations**

| **IP Address** | Enter the IP or FQDN for FortiManager. |
|---|---|
| **User Name** | Your FortiManager administrator password. The user name under FortiManager configurations can be any other FortiManager local user with JSON API access set to read-write. This user will be used by the NSX-T Manager to perform the API calls to the FortiManager in order to dynamically update the VM groups objects. |

> The user name under FortiManager configurations can be any other FortiManager local user with JSON API access set to read-write. This user will be used by the NSX-T Manager to perform the API calls to the FortiManager in order to dynamically update the VM groups objects.

| **Password** | Your FortiManager administrator password. |
|---|---|

<!-- page 946 -->

### Configure registered services

**To configure a registered service:**

**1.** Edit the previously configured NSX-T connector. **2.** Under *Registered Service*, click *Add Service*. You also have the option to *Delete* or *Edit* previously configured registered services.

| **Name** | Enter the service name to register to NSX-T's partner service catalog. |
|---|---|
| **Integration** | Select the integration type as *East-West* or *North-South*. |
| **FortiGate Password** | Enter your FortiGate administrator password. |
| **License Type** | Select the license type as either *License File* or *FortiFlex*. |

| **License File** | When using a *License File*: **1.** Enter the license URL prefix in *License URL Prefix*, for example: `http://x.x.x.x/lics/`. **2.** Click the Add icon to add a new image location, and configure the following: • *Type*: Select the VM type, for example *VM01*. • *Location*: Enter the image location, for example: `http://x.x.x.x/FortiGate-VM64xCPU.nsxt.ovf` |
|---|---|
| **FortiFlex** | When using *FortiFlex*, select a previously configured FortiFlex Connector from which to obtain the license. See Creating FortiFlex connectors on page 953. |

**3.** Click *OK*, and save the NSX-T connector.

<!-- page 947 -->

**4.** In the NSX-T Manager, go to *System > Service Deployment > CATALOG* to confirm that the FortiGate-VM service was properly registered on NSX-T Manager.

**To edit a registered service:**

**1.** Navigate to the NSX-T Connector in FortiManager. **2.** Select the registered service, and click *Edit Service*. **3.** Once *Edit Service* is selected, you can change the following information:

- Password

- License type

- License URL (if license type is *License File*)

- Image location of existing deployment specs When upgrading, make sure to mark the change as upgrade by enabling the *Upgrade* toggle. This marks the change on the NSX-T Manager. Once a deployment spec is set as *Upgrade*, users can upgrade a service deployment using the NSX-T Manager GUI.

### Configure the NSX-T Manager

**To configure NSX-T Manager:**

**1.** In the NSX-T Manager, go to *Inventory > Groups*, and click *ADD GROUP*. **2.** Enter a name, and click *Set Members*. **3.** Select the *IP Addresses* tab, and add the IP addresses to add as members of this group.

**4.** Save your changes, and repeat these steps until you have created all of the groups that you require.

<!-- page 948 -->

Group membership is what is used to determine dynamic NSX-T addresses in FortiManager. There are multiple criteria which can be defined on the NSX-T Manager to make a virtual machine part of that group.

**5.** Go to *Security > Network Introspection Settings > Service Profiles*. **6.** Select the *Registered Service* from the *Partner Service* dropdown list, and click *ADD SERVICE PROFILE*.

**7.** Configure the following parameters, and click *Save*. **a.** *Name*: Enter a name. **b.** *Vendor Template*: Select the template listed in the dropdown. **8.** Go to the *Service Chains* tab and click *ADD CHAIN*. **9.** Configure the following parameters, and click *Save*. **a.** *Name*:Enter a name. **b.** *Service Segment*: Service-Segment. **10.** Click *Set Forward Path*, and then click *ADD PROFILE IN SEQUENCE*.

**11.** Select the profile you just created, and click *ADD*.

<!-- page 949 -->

**12.** Save your changes. **13.** Go to *Service Chain Management > E-W Network Introspection* or *N-S Network Introspection*, and click on *Add Policy*. **14.** Click on the policy name, and you can change it if required.

**To create the redirection rule in NSX-T:**

**1.** Select the policy you created in the previous step, and click *ADD RULE*. **2.** Configure the parameters as follows: **a.** *Name*: Redir-Rule. **b.** *Source*: Any (Groups needs to be selected). **c.** *Destination*: Any (Groups needs to be selected). **d.** *Services*: Any. **e.** *Applied To*: DFW. **f.** *Action*: Redirect. This rule will redirect all traffic to the FortiGate instance. You can be more granular by selecting any combination of *Sources*, *Destinations*, *Services*, or *Applied To* for specific groups. If specific groups are selected, only they will be associated with the Service Manager and show up on FortiManager. **3.** Click *PUBLISH* to apply the changes.

NSX-T currently only supports North-South Introspection once the service is deployed.

**To deploy a North-South service on NSX-T Manager:**

**1.** In the NSX-T Manager, go to *System > Service Deployment > Deployment*. **2.** From the dropdown, select the newly registered service and select *Deploy*. **3.** Fill in the details, and deploy the service. **4.** Associate groups with the North-South service: **a.** Go to *Security > Service Chain Management > N-S Network Introspection*. **b.** In the policy, add the desired groups. **c.** The same groups will appear on FortiManager and be available for use.

### Use the groups in a FortiManager policy

**To use groups in a policy:**

**1.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **2.** Edit the NSXT-Manager object. **3.** Scroll down and check that the objects with addresses appear. If there aren't any objects, select *Apply* *& Refresh*. **4.** Click *Cancel*.

<!-- page 950 -->

These groups and their members are automatically synchronized between FortiManager and NSX-T Manager. As soon as you add a VM/IP to a group that the Redir-Rule applies to on NSX-T Manager, it will be synchronized.

**5.** You can have the FortiManager create Firewall Addresses or create your own. Go to *Firewall Objects* *> Addresses*, and click *Create New > Address*. **6.** Configure the parameters, and click *OK*. **a.** *Address Name*: Enter a name. **b.** *Type*: Dynamic. **c.** *Sub Type*: FSSO. **d.** *FSSO Group*: `nsx_NSXT-Manager_Default/groups/<group name>`

### Migrating FortiGates that are part of the NSX-T connector to a new ADOM

Because the NSX-T configuration is not ADOM specific, migrating FortiGates to a different ADOM will not cause them to lose their configurations. The connector will continue to update IPs and address groups from the previously created policies for the FortiGates on the new ADOM.

It is recommended you import the Policy Package into the new ADOM after the migration is complete.

If you want to migrate the NSX-T connector to a new ADOM, you must follow these the process below.

**To migrate the NSX-T connector to a new ADOM:**

**1.** Delete the *Registered Services*. **2.** Manually disable the connector by editing it in *Fabric Connectors > External Connectors* and clicking *Disable Server*. **3.** Delete the connector. **4.** Reconfigure the connector in the new ADOM.

### Creating VMware vCenter connectors

You can create SDN connectors for VMware vCentre to allow FortiGate to retrieve dynamic addresses from VMware vCenter via FortiManager.

Following is an overview of how to configure an SDN connector for VMware vCenter:

**1.** Create an SDN connector for VMware vCenter. See Creating SDN connectors for VMware vCenter on page 951. **2.** Create a dynamic address object that references the SDN connector for VMware vCenter. See Creating dynamic addresses on page 952. **3.** Create a firewall policy. See Creating firewall policies on page 952. **4.** Install the changes to FortiGate. See Installing changes to FortiGate on page 953. FortiGate can retrieve dynamic addresses from VMware vCenter via FortiManager. This example assumes that VMware vCenter is already set up.

<!-- page 951 -->

### Creating SDN connectors for VMware vCenter

**To create SDN connectors for VMware vCenter:**

**1.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **2.** Click *Create New > vCenter Connector*. The pane opens.

**3.** Complete the following options, and click *Apply & Refresh*:

The *Rule* section is displayed. **4.** Under *Rule*, click *Create New*.

<!-- page 952 -->

**5.** Complete the following options, and click *OK*.

FortiManager retrieves IP addresses from the VMware vCenter server.

### Creating dynamic addresses

**To create dynamic addresses:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*. **2.** Click *Create New > Address*, or double-click an existing address object to open it for editing. **3.** Complete the following options, and click *OK*. **a.** In the *Address Name* box, type a name. **b.** In the *Type* box, select *Dynamic*. **c.** Beside *Sub Type*, select *FSSO*. **d.** In the *FSSO Group* box, select the SDN connector that you created. **e.** Set the remaining objects as desired. The dynamic address is created.

### Creating firewall policies

**To create firewall policies:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, click IPv4 Policy under the target FortiGate. **3.** Click *Create New* , or double-click an existing policy to open it for editing. **4.** Complete the options, and click *OK*. The policy package is created.

<!-- page 953 -->

### Installing changes to FortiGate

**To install changes to FortiGate:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, right-click *Installation Targets* under the target FortiGate, and select *Install Wizard*. The *Install Wizard* dialog box opens. **3.** Select *Install Policy Package & Device Settings*. **4.** In the *Policy Package* list, select the policy package, and click *Next*. **5.** Complete the options, and click *Next*. The policy package is installed. FortiGate can retrieve dynamic addresses from VMware vCenter via FortiManager.

### Creating FortiFlex connectors

You can configure a FortiFlex connector to allow FortiManager to assign licenses to managed FortiGate devices through the device manager. See Installing VM licenses on managed devices on page 180.

**To create a FortiFlex connector:**

**1.** Go to *Policy & Objects > Security Fabric > Endpoint/Identity*. **2.** Click *Create New*, and select *FortiFlex Connector*. The Create New Fabric Connector - FortiFlex wizard opens. **3.** Enter the following information:

| **Name** | Enter a name for the FortiFlex connector. |
|---|---|
| **Status** | Toggle the slider on or off to enable or disable the connector. |
| **API User** | Enter the username for your FortiFlex API user. |
| **API Password** | Enter the password for your FortiFlex API user. |
| **Program SN** | Enter your FortiFlex program SN. |

<!-- page 954 -->

**4.** Click *OK* to save the connector. Once the connector has been created, it can be used to install VM licenses to managed FortiGate devices in the Device Manager.

### Creating JSON API connectors

You can configure a JSON API connector to allow FortiManager to add users, get users and FSSO groups, and delete data.

**To create a JSON API connector:**

**1.** Go to *Fabric View > External Connectors* and click *Create New > JSON API connector*. You can also configure this connector at *Policy & Objects > Security Fabric > Endpoint/Identity*. Enter the following information:

| **Name** | Enter a name for the JSON API connector. |
|---|---|
| **Status** | Toggle the slider on or off to enable or disable the connector. |
| **Tags** | Enter tags for the JSON API connector. You can add additional tags by clicking the plus icon beneath the text field. |

**2.** Click *OK* to save the connector.

<!-- page 955 -->

**3.** The tags that you created in the connector can now be used in a policy as the FSSO group (adgrp).

Once the policy with the FSSO group(s) are installed on a FortiGate, you can use the JSON API to operate the connector to add users, get FSSO groups, get users, or delete users.

### Creating Guardicore connectors

You can use the Guardicore connector to retrieve labels from Guardicore and use them as FSSO Groups in dynamic objects and policies for FortiGate devices.

Following is an overview of how to configure an SDN connector for Guardicore:

**1.** Create an SDN connector for Guardicore. Configuring the Guardicore connector on page 955. **2.** Use the imported labels in policies and objects. See Using imported labels in policies and objects on page 959. **3.** Install the changes to FortiGate. See Installing changes to FortiGate on page 960.

### Configuring the Guardicore connector

**To create a Guardicore connector:**

**1.** Go to *Fabric View > External Connectors* or *Policy & Objects > Security Fabric > Endpoint/Identity*. **2.** Click *Create New* and select *Guardicore/Guardicore Connector*.

<!-- page 956 -->

**3.** Configure the connector settings.

| **Name** | Enter a name for the connector. |
|---|---|
| **Host** | Type the IP address or FQDN for Guardicore Centra. Do not use protocols such as http/https in the hostname for Guardicore connectors. For example, use "example.com" instead of "https://example.com". |

> Do not use protocols such as http/https in the hostname for Guardicore connectors. For example, use "example.com" instead of "https://example.com".

| **Username** | Type the username to log in to Guardicore Centra. |
|---|---|
| **Password** | Type the password to log in to Guardicore Centra. |
| **Status** | Set the *Status* toggle to the *Enable Connector* position. |
| **Update Interval** | Specifies how often in seconds FortiManager polls Guardicore Centra for assets by using the fabric connector. The default interval is 300 seconds. |

<!-- page 957 -->

**4.** Enter a change note and click *OK* to save the connector. **5.** Edit the connector and click *Apply and Refresh* to import instance objects from Guardicore. Once the connector is refreshed, you can start to import labels.

These labels are in the format of Key Value pairs. To import labels, you must input the Key and FortiManager will retrieve the corresponding Key Value pairs, which can then be imported. **6.** Click *Edit Label Key* and then select the *Key* for the FortiManager to retrieve the pairs. Once you add the Label Key and save it, you can see how many keys have been selected on the connector page.

You can add labels with different Label Keys by repeating this step to add additional Label Keys.

<!-- page 958 -->

<!-- page 959 -->

**7.** Click the top-right icon on the Guardicore connector tile to view matched IP addresses.

### Using imported labels in policies and objects

In FortiManager, the imported objects are available in the Policy & Objects module as FSSO groups. You can select them in the following locations:

- Address objects

- User group objects

- Firewall policies

**To use imported FSSO groups in an address object:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*. **2.** Click *Create New > Address*, or double-click an existing address object to open it for editing. **3.** Complete the following options:

| **Name** | Type a name for the address object. |
|---|---|
| **Type** | Select *Dynamic*. |
| **Sub Type** | Select *Fortinet Single Sign-On (FSSO)*. |
| **FSSO Group** | Click *Click to select*, and select the imported FSSO group. |

**4.** Set the remaining options as desired, and click *OK*. The dynamic address object is created.

**To select FSSO groups in user group objects:**

**1.** Go to *Policy & Objects > User & Authentication > User Groups.* **2.** In the toolbar, click *Create New* . **3.** Set the following options:

<!-- page 960 -->

| **Name** | Type a name for the address object. |
|---|---|
| **Type** | Select *FSSO/SSO Connectors*. |
| **Members** | Click *Click to select*, and select the imported FSSO group. |

**To create firewall policies:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, click *Firewall Policy* under the target FortiGate. **3.** Click *Create New* , or double-click an existing policy to open it for editing. **4.** Select the previously configured address object as the *Source*. You can click *View Matched Addresses* when viewing the object in the policy to see the resolved addresses. **5.** Complete the remaining options as needed, and click *OK*. The policy package is created.

### Installing changes to FortiGate

**To install changes to FortiGate:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, right-click *Installation Targets* under the target FortiGate, and select *Install Wizard*. The *Install Wizard* dialog box opens. **3.** Select *Install Policy Package & Device Settings*. **4.** In the *Policy Package* list, select the policy package, and click *Next*. **5.** Complete the options, and click *Next*. The policy package is installed, and the configuration is pushed to FortiGate.

### Creating Microsoft Azure connectors

You can use the Microsoft Azure connector to retrieve address groups from Microsoft Azure and use them as FSSO Groups in dynamic objects and policies for FortiGate devices.

Following is an overview of how to configure an SDN connector for Microsoft Azure (Proxy Mode):

**1.** Create an SDN connector for Microsoft Azure. See Configuring the Microsoft Azure connector on page 960. **2.** Use the imported address groups in policies and objects. See Using imported address groups in policies and objects on page 963. **3.** Install the changes to FortiGate. See Installing changes to FortiGate on page 964.

### Configuring the Microsoft Azure connector

**To create a Microsoft Azure connector:**

**1.** Go to *Fabric View > External Connectors* or *Policy & Objects > Security Fabric > Endpoint/Identity*. **2.** Click *Create New* and select *Microsoft Azure (Proxy Mode)/Microsoft Azure Connector*.

<!-- page 961 -->

**3.** Configure the connector settings.

| **Name** | Enter the connector name. |
|---|---|
| **Server Region** | Select an Azure region. |
| **Tenant ID** | Enter your tenant ID. |
| **Client ID** | Enter your client ID. |
| **Client Secret** | Enter your client secret. |
| **Proxy** | Enable the proxy option if your FortiManager and FortiGate are behind proxy servers. When Proxy is enabled, you can select the following: **Authentication Method** Specify the authentication method as either Basic or Kerberos. **Proxy Scheme** Choose either HTTP or HTTPS. **Proxy Host** Enter the proxy host information. **Proxy Username** Enter the proxy username. **Proxy Password** Enter the proxy password. **Realm** Specify a Kerberos realm. This setting is only available when using the Kerberos Authentication Method. **SPN** Enter a Service Principal Name (SPN). |

| **Authentication Method** | Specify the authentication method as either Basic or Kerberos. |
|---|---|
| **Proxy Scheme** | Choose either HTTP or HTTPS. |
| **Proxy Host** | Enter the proxy host information. |
| **Proxy Username** | Enter the proxy username. |
| **Proxy Password** | Enter the proxy password. |
| **Realm** | Specify a Kerberos realm. This setting is only available when using the Kerberos Authentication Method. |
| **SPN** | Enter a Service Principal Name (SPN). |

<!-- page 962 -->

> This setting is only available when using the Kerberos Authentication Method. **Kerebos Configuration** Enter the Kerberos configuration. Below is an example of how to input Kerberos configurations: `[realms]` `DEMO.IO = {` `kdc = demo-vm1.demo.io` `}` This setting is only available when using the Kerberos Authentication Method.

|  | This setting is only available when using the Kerberos Authentication Method. |
|---|---|
| **Kerebos Configuration** | Enter the Kerberos configuration. Below is an example of how to input Kerberos configurations: `[realms]` `DEMO.IO = {` `kdc = demo-vm1.demo.io` `}` This setting is only available when using the Kerberos Authentication Method. |

| **Verify Certificate** | Enable or disable server certificate verification. • If the remote certificate is valid certificate verification is enabled, login succeeds. • If the remote certificate is valid certificate verification is disabled, login succeeds. • If the remote certificate is invalid certificate verification is enabled, login fails. • If the remote certificate is invalid certificate verification is disabled, login succeeds. |
|---|---|
| **Status** | Enable or disable the connector. The status is disabled by default and cannot be enabled until you have added a FSSO group. |
| **Remove the addresses** **when the remote connector** **is unreachable for more** **than five minutes.** | This option is enabled by default, and addresses are cleared if the connection to Azure is lost for five minutes. When the checkbox is not selected, all address information is maintained until the connection is reestablished or the administrator changes the connector configuration. |
| **Interval** | You can manually change the interval for FortiManager to fetch groups and IPs from Azure. The default interval is 300 seconds. |

<!-- page 963 -->

**4.** Enter a change note and click *OK* to save the connector. **5.** Edit the connector and click *Apply and Refresh*. **6.** Under *Filter Groups*, click *Create New* to add a filter group. **a.** Configure the *FSSO Group Name*. **b.** Add filter conditions, and click *OK*. **7.** Click *OK*.

### Using imported address groups in policies and objects

In FortiManager, the imported objects are available in the Policy & Objects module as FSSO groups. You can select them in the following locations:

- Address objects

- User group objects

- Firewall policies

**To use imported FSSO groups in an address object:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*. **2.** Click *Create New > Address*, or double-click an existing address object to open it for editing. **3.** Complete the following options:

| **Name** | Type a name for the address object. |
|---|---|
| **Type** | Select *Dynamic*. |
| **Sub Type** | Select *Fortinet Single Sign-On (FSSO)*. |
| **FSSO Group** | Click *Click to select*, and select the imported FSSO group. |

**4.** Set the remaining options as desired, and click *OK*. The dynamic address object is created.

<!-- page 964 -->

**To select FSSO groups in user group objects:**

**1.** Go to *Policy & Objects > User & Authentication > User Groups.* **2.** In the toolbar, click *Create New* . **3.** Set the following options:

| **Name** | Type a name for the address object. |
|---|---|
| **Type** | Select *FSSO/SSO Connectors*. |
| **Members** | Click *Click to select*, and select the imported FSSO group. |

**To create firewall policies:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, click *Firewall Policy* under the target FortiGate. **3.** Click *Create New* , or double-click an existing policy to open it for editing. **4.** Select the previously configured address object as the *Source*. You can click *View Matched Addresses* when viewing the object in the policy to see the resolved addresses. **5.** Complete the remaining options as needed, and click *OK*. The policy package is created.

### Installing changes to FortiGate

**To install changes to FortiGate:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, right-click *Installation Targets* under the target FortiGate, and select *Install Wizard*. The *Install Wizard* dialog box opens. **3.** Select *Install Policy Package & Device Settings*. **4.** In the *Policy Package* list, select the policy package, and click *Next*. **5.** Complete the options, and click *Next*. The policy package is installed, and the configuration is pushed to FortiGate.

### Creating Application Centric Infrastructure (ACI) connectors

You can use the ACI connector to retrieve endpoint groups (EPGs) and endpoint security groups (ESGs) from Cisco ACI and use them as FSSO Groups in dynamic objects and policies for FortiGate devices.

Following is an overview of how to configure an SDN connector for Cisco ACI (Proxy Mode):

**1.** Create an SDN connector for ACI . See Configuring the ACI connector on page 965 **2.** Use the imported EPG/ESGs in policies and objects. See Using imported EPG/ESGs in policies and objects on page 966 **3.** Install the changes to FortiGate. See Installing changes to FortiGate on page 967.

<!-- page 965 -->

### Configuring the ACI connector

**To configure an ACI connector:**

**1.** Go to *Fabric View > External Connectors* or *Policy & Objects > Security Fabric > Endpoint/Identity*. **2.** Click *Create New* and select *Cisco ACI Connector*.

**3.** Configure the connector settings.

| **Name** | Enter a name for the connector. |
|---|---|
| **APIC Cluster** | Type the IP address or FQDN for ACI. |
| **Username** | Type the username to log in to ACI. |
| **Password** | Type the password to log in to ACI. |
| **Status** | Set the *Status* toggle to the *Enable Connector* position. |
| **Verify Certificate** | Enable or disable server certificate verification. • If the remote certificate is valid certificate verification is enabled, login succeeds. • If the remote certificate is valid certificate verification is disabled, login succeeds. • If the remote certificate is invalid certificate verification is enabled, login fails. • If the remote certificate is invalid certificate verification is disabled, login succeeds. |
| **Update Interval** | Specifies how often in seconds FortiManager polls ACI for assets by using the fabric connector. The default interval is 300 seconds. |

<!-- page 966 -->

**4.** Enter a change note and click *OK* to save the connector. **5.** Edit the connector and click *Apply and Refresh*. Once the connector is refreshed, you can start to import endpoint groups (EPGs) and endpoint security groups (ESGs) from ACI. **6.** Available EPGs and ESGs are displayed in the *Available Entries* table. Select one or more entries and then click the arrow icon to move the entry to the *Selected Entries* table. **7.** Click *OK*, and FortiManager will retrieve all of the corresponding EPGs and ESGs from the Cisco ACI server.

### Using imported EPG/ESGs in policies and objects

In FortiManager, the imported objects are available in the Policy & Objects module as FSSO groups. You can select them in the following locations:

- Address objects

- User group objects

- Firewall policies

**To use imported FSSO groups in an address object:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*. **2.** Click *Create New > Address*, or double-click an existing address object to open it for editing. **3.** Complete the following options:

| **Name** | Type a name for the address object. |
|---|---|
| **Type** | Select *Dynamic*. |
| **Sub Type** | Select *Fortinet Single Sign-On (FSSO)*. |
| **FSSO Group** | Click *Click to select*, and select the imported FSSO group. |

**4.** Set the remaining options as desired, and click *OK*.

<!-- page 967 -->

The dynamic address object is created.

**To select FSSO groups in user group objects:**

**1.** Go to *Policy & Objects > User & Authentication > User Groups.* **2.** In the toolbar, click *Create New* . **3.** Set the following options:

| **Name** | Type a name for the address object. |
|---|---|
| **Type** | Select *FSSO/SSO Connectors*. |
| **Members** | Click *Click to select*, and select the imported FSSO group. |

**To create firewall policies:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, click *Firewall Policy* under the target FortiGate. **3.** Click *Create New* , or double-click an existing policy to open it for editing. **4.** Select the previously configured address object as the *Source*. You can click *View Matched Addresses* when viewing the object in the policy to see the resolved addresses. **5.** Complete the remaining options as needed, and click *OK*. The policy package is created.

### Installing changes to FortiGate

**To install changes to FortiGate:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu, right-click *Installation Targets* under the target FortiGate, and select *Install Wizard*. The *Install Wizard* dialog box opens. **3.** Select *Install Policy Package & Device Settings*. **4.** In the *Policy Package* list, select the policy package, and click *Next*. **5.** Complete the options, and click *Next*. The policy package is installed, and the configuration is pushed to FortiGate.

## Generic object importer

You can use the *Fabric > External Connectors* pane to create the generic object importer connector:

- Generic address on page 968

<!-- page 968 -->

### Generic address

This features allows for seamless integration with any third-party database using a JSON based REST API. Each JSON entry is converted into an address object on the FortiGate, which can be used in policies like any other address.

For more information, see the FortiGate/FortiOS Administration Guide.

**To create a generic address connector:**

**1.** Go to *Fabric View > External Connectors*, and click *Create New*. The *Create New Fabric Connector* wizard is displayed. **2.** Under *Generic Object Importer*, select *Generic Address*. **3.** Configure the following options, and click *OK*:

| **Name** | Enter a name. |
|---|---|
| **Status** | Toggle the connector status ON or OFF. |
| **Address prefix** | Enter the prefix used for imported address names. |
| **Update method** | Select one of the following update methods: • **External Feed**: Device will periodically fetch entries from URL using HTTP(s). • **Push API**: Threat feed receives entry updates from webhook requests to the FortiGate REST API. |
| **URL of External Resource** | Select one of the following methods: • **Specify**: Specify the URL of the external resource. • **From FortiManager**: Select an external resource configured on FortiManager. See External resources on page 1060. |
| **HTTP Basic Authentication** | Enable if the URL of the external resource |
| **Refresh Rate** | Set the refresh rate. The default is 5 minutes. |
| **Source IP** | Provide a source IP address. |
| **Comments** | Optionally, add a comment. |
| **JSON Mapping** | Configure JSON mapping settings, and view the sample JSON. |
| **Advanced Options** | Optionally, you can expand this menu to see additional advanced options. |
| **Per-Device Mapping** | Optionally, you can configure per-device mappings for this connector. |

**4.** Click *OK*.

<!-- page 969 -->
