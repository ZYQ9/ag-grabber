---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Public and private SDN connectors"
pages: [5192, 5283]
---

# Public and private SDN connectors

<!-- page 5192 -->

Cloud SDN connectors provide integration and orchestration of Fortinet products with public and private cloud solutions. In a typical cloud environment, resources are dynamic and often provisioned and scaled on-demand. By using an SDN connector, you can ensure that changes to cloud environment attributes are automatically updated in the Security Fabric.

To protect the East-West or North-South traffic in these environments, the FortiGate uses the SDN connector to sync the dynamic addresses that these volatile environments use. You can then configure the dynamic address objects as sources or destinations for firewall policies. When you make changes to cloud environment resources, such as moving them to a new location or assigning different IP addresses to them, you do not need to modify the policy in FortiOS, as the SDN connector syncs changes to the cloud address objects.

These configurations consist of three primary steps:

**1.** Configure the cloud SDN connector to connect your FortiGate and public or private cloud account. **2.** Create dynamic address objects to use the SDN connector. Use filters to sync only cloud address objects that you require. **3.** Apply the dynamic address objects to your firewall policy to protect your traffic.

This chapter explores the steps in detail and describes how to connect to each currently supported cloud platform. This chapter does not discuss cloud account role-based or permission requirements. The respective cloud documents contain this information.

The following external connectors are available in the Security Fabric:

| **Category** | **Connector** | **Example configuration** |
|---|---|---|

> **Public SDN**

<!-- page 5193 -->

| **Category** | **Connector** | **Example configuration** |
|---|---|---|
|  | **Amazon Web Services** **(AWS)** | AWS SDN connector using access keys on page 5201 |
|  | **Microsoft Azure** | Azure SDN connector using service principal on page 5206 |
|  | **Google Cloud Platform** **(GCP)** | GCP SDN connector using service account on page 5229 |
|  | **Oracle Cloud** **Infrastructure (OCI)** | OCI SDN connector using certificates on page 5260 |
|  | **IBM Cloud** | IBM Cloud SDN connector using API keys on page 5231 |
|  | **AliCloud** | AliCloud SDN connector using access key on page 5198 |

> **Private SDN**

| **Kubernetes** | Kubernetes (K8s) SDN connectors on page 5234 |
|---|---|
| **VMware ESXi** | VMware ESXi SDN connector using server credentials on page 5269 |
| **VMware NSX** | VMware NSX-T Manager SDN connector using NSX-T Manager credentials on page 5271 |
| **OpenStack (Horizon)** | OpenStack SDN connector using node credentials on page 5263 |
| **Application Centric** **Infrastructure (ACI)** | Cisco ACI SDN connector using a standalone connector on page 5209 |
| **Nuage Virtualized** **Services Platform** | Nuage SDN connector using server credentials on page 5255 |
| **Nutanix** | Nutanix SDN connector using server credentials on page 5258 |
| **SAP** | SAP SDN connector on page 5266 |

> **Endpoint/Identity**

| **FSSO Agent on** **Windows AD** | Fortinet single sign-on agent on page 5283 |
|---|---|
| **Symantec Endpoint** **Protection** | Symantec endpoint connector on page 5285 |
| **Poll Active Directory** **Server** | Poll Active Directory server on page 5284 |
| **RADIUS Single Sign-On** **Agent** | RADIUS single sign-on agent on page 5292 |
| **Exchange Server** | Exchange Server connector on page 5295 |

> **External Feeds**

| **FortiGuard Category** | External feeds on page 5299 |
|---|---|

<!-- page 5194 -->

| **Category** | **Connector** | **Example configuration** |
|---|---|---|
|  | **IP Address** | IP address external feed on page 5316 |
|  | **Domain Name** | Domain name external feed on page 5320 |
|  | **MAC Address** | MAC address external feed on page 5322 |
|  | **Malware Hash** | Malware hash external feed on page 5324 |

> **Generic Object Importer**

| **Generic Address** | Generic connector for importing addresses on page 5349 |
|---|---|

If VDOMs are enabled, SDN and External Feeds connectors are in the global settings, and Endpoint/Identity connectors are per VDOM.

## Getting started with public and private SDN connectors

You can use SDN connectors to connect your FortiGate to public and private cloud solutions. By using an SDN connector, you can ensure that changes to cloud environment attributes are automatically updated in the Security Fabric. You can use SDN connector address objects to create policies that provide dynamic access control based on cloud environment attribute changes. There is no need to manually reconfigure addresses and policies whenever changes to the cloud environment occur.

There are four steps to creating and using an SDN connector:

**1.** Gather the required information. The required information depends on which public or private cloud solution SDN connector you are configuring. **2.** Creating the SDN connector on page 5194 **3.** Creating an SDN connector address on page 5195 **4.** Adding the address to a firewall policy on page 5197

The following provides general instructions for creating an SDN connector and using the dynamic address object in a firewall policy. For instructions for specific public and private cloud solutions, see the relevant topic in this guide. For advanced scenarios regarding SDN connectors, see the appropriate FortiOS 8.0 cloud platform guide.

### Creating the SDN connector

**To create an SDN connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*. **3.** Click the desired public or private cloud. **4.** Enter the *Name*, *Status*, and *Update Interval* for the connector. **5.** Enter previously collected information for the connector as needed. **6.** Click *OK*.

<!-- page 5195 -->

**To create an SDN connector in the CLI:**

```
config system sdn-connector
    edit <name>
        set status {enable | disable}
        set type {connector type}
        ...
        set update-interval <integer>
    next
end
```

The available CLI commands vary depending on the selected SDN connector type.

### Creating an SDN connector address

You can use an SDN connector address in the following ways:

- As the source or destination address for firewall policies.

- To automatically update changes to addresses in the public or private cloud environment, based on specified filters.

- To automatically apply changes to firewall policies that use the address, based on specified filters.

**To create an SDN connector address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Configure the address: **a.** Set the *Type* to *Dynamic*. **b.** From the *Sub Type* dropdown list, select *Fabric Connector Address*. **c.** From the *SDN Connector* dropdown list, select the desired SDN connector. **d.** From the *Filter* dropdown list, configure the desired filter. The filters available depend on the selected SDN connector type. The SDN connector automatically populates and updates IP addresses only for instances that satisfy the filter requirements. In this example, the address will automatically populate and update IP addresses only for AliCloud instances that belong to the specified security group:

<!-- page 5196 -->

You can set filtering conditions using multiple entries with AND ("&") or OR ("|"). When both AND and OR are specified, AND is interpreted first, then OR. **e.** Configure other settings as desired. **f.** Click *OK*. **4.** Ensure that the SDN connector resolves dynamic firewall IP addresses as configured: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Hover over the address that you created to see a list of IP addresses for instances that satisfy the filter that you configured. In this case, the IP addresses of instances that belong to the specified security group display:

**To create an SDN connector address in the CLI:**

**1.** Create the address:

```
config firewall address
    edit <name>
        set type dynamic
        set sdn <sdn_connector>
        set visibility enable
        set associated-interface <interface_name>
        set color <integer>
        ...
        set comment <comment>
        config tagging
            edit <name>
                set category <string>
                set tags <strings>
            next
        end
    next
end
```

<!-- page 5197 -->
**2.** Ensure that the SDN connector resolves dynamic firewall IP addresses as configured by running `show`. The following shows example output:

```
config firewall address
    edit "ali-address-security"
        set type dynamic
        config list
            edit "10.0.0.16"
            next
            edit "10.0.0.17"
            next
            edit "10.0.20.20"
            next
        end
        ...
    next
end
```

The available CLI commands vary depending on the selected SDN connector type.

### Adding the address to a firewall policy

You can use an SDN connector address as the source or destination address in a policy.

**To add the address to a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Use the SDN connector address as the source or destination address. **4.** Configure the remaining settings as needed. **5.** Click *OK*.

**To add the address to a firewall policy in the CLI:**

```
config firewall policy
    edit 0
        set name <name>
        set srcintf <port_name>
        set dstintf <port_name>
        set srcaddr <firewall_address>
        set dstaddr <firewall_address>
        set action accept
        set schedule <schedule>
        set service <service>
    next
end
```

<!-- page 5198 -->
### Connector tooltips

In *Security Fabric > External Connectors*, hover over an SDN connector to view a tooltip that shows basic configuration information.

Three buttons provide additional information:

| **Button** | **Information** |
|---|---|
| View Connector Objects | Connector's dynamic objects, such as filters and instances. |
| View Policies | List of policies that use the dynamic addresses from the connector. |
| View Automation Rules | List of automation actions that use the connector. |

## AliCloud SDN connector using access key

FortiOS automatically updates dynamic addresses for AliCloud using an AliCloud SDN connector, including mapping the following attributes from AliCloud instances to dynamic address groups in FortiOS:

- ImageId

- InstanceId

- SecurityGroupId

- VpcId

- VSwitchId

- TagKey

- TagValue

<!-- page 5199 -->

**To configure AliCloud SDN connector using the GUI:**

**1.** Configure the AliCloud SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*, and select *AliCloud*. **c.** Configure as shown, substituting the access key, secret, and region ID for your deployment. The update interval is in seconds.

**2.** Create a dynamic firewall address for the configured AliCloud SDN connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the address as shown, selecting the desired filter in the *Filter* dropdown list. In this example, the address will automatically populate and update IP addresses only for AliCloud instances that belong to the specified security group:

**3.** Ensure that the AliCloud SDN connector resolves dynamic firewall IP addresses:

<!-- page 5200 -->

**a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Hover over the address created in step 2 to see a list of IP addresses for instances that belong to the security group configured in step 2:

**To configure AliCloud SDN connector using CLI commands:**

**1.** Configure the AliCloud SDN connector:

```
config system sdn-connector
    edit "ali1"
        set type acs
        set access-key "<alibaba-access-key-id>"
        set secret-key xxxxx
        set region "us-west-1"
        set update-interval 30
    next
end
```

**2.** Create a dynamic firewall address for the configured AliCloud SDN connector with the supported AliCloud filter. In this example, the AliCloud SDN Connector will automatically populate and update IP addresses only for instances that belong to the specified security group:

```
config firewall address
    edit "ali-address-security"
        set type dynamic
        set sdn "ali1"
        set filter "SecurityGroupId=sg-rj9bp5ax5kwy3gqdizqb"
    next
end
```

**3.** Confirm that the AliCloud SDN connector resolves dynamic firewall IP addresses using the configured filter:

```
  config firewall address
     edit "ali-address-security"
         set type dynamic
         set sdn "ali1"
         set filter "SecurityGroupId=sg-rj9bp5ax5kwy3gqdizqb"
         config list
             edit "10.0.0.16"
             next
             edit "10.0.0.17"
             next
             edit "10.0.0.20"
             next
         end
    next
end
```

<!-- page 5201 -->
## AWS SDN connector using access keys

FortiOS automatically updates dynamic addresses for AWS using an AWS SDN connector, including mapping attributes from AWS instances to dynamic address groups in FortiOS.

Configuring the SDN connector using the GUI, then checking the configuration using the CLI is recommended.

**To configure an AWS SDN connector using the GUI:**

**1.** Configure the AWS SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*, and select *Amazon Web Services (AWS)*. **c.** In the *Access key ID* field, enter the key created in the AWS management portal. **d.** In the *Secret access key* field, enter the secret access key accompanying the above access key. **e.** In the *Region name* field, enter the region name. Refer to AWS service endpoints for the desired region name. **f.** If desired, enable *VPC ID*. In the *VPC ID* field, enter the VPC ID within the specified region you desire to cover with the SDN connector. **g.** Click *OK*. **2.** Check the configuration using the CLI:

```
config system sdn-connector
    edit "&lt;connector-name&gt;"
        show
```

The output resembles the following:

```
config system sdn-connector
    edit "&lt;connector-name&gt;"
        set access-key "&lt;example-access-key&gt;"
        set secret-key ENC &lt;example-secret-key&gt;
        set region "us-west-2"
        set vpc-id "vpc-e1e4b587"
        set update-interval 1
    next
end
```

If you see that the SDN connector is disabled in *Security Fabric > External Connectors* in the GUI, run the following commands to enable the SDN connector:

```
diagnose debug application awsd -1
diagnose debug enable
```

The output may display an error like the following:

<!-- page 5202 -->

```
FGT # awsd sdn connector AWS_SDN prepare to update
awsd sdn connector AWS_SDN start updating
aws curl response err, 403
&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;Response&gt;&lt;Errors&gt;&lt;Error&gt;&lt;Code&gt;UnauthorizedOperation&lt;/Code&gt;&lt;M
essage&gt;You are not authorized to perform this
operation.&lt;/Message&gt;&lt;/Error&gt;&lt;/Errors&gt;&lt;RequestID&gt;8403cc11-b185-41da-
ad6d-23bb4db7d00a&lt;/RequestID&gt;&lt;/Response&gt;
awsd curl failed 403
awsd sdn connector AWS_SDN failed to get instance list
aws curl response err, 403
{"Message":"User: arn:aws:iam::956224459807:user/jcarcavallo is not authorized to perform:
eks:ListClusters on resource: arn:aws:eks:us-east-1:956224459807:cluster/*"}
awsd sdn connector AWS_SDN get EKS cluster list failed
awsd sdn connector AWS_SDN list EKS cluster failed
awsd sdn connector AWS_SDN start updating IP addresses
awsd sdn connector AWS_SDN finish updating IP addresses
awsd reap child pid: 569
```

In this case, you must configure power user access for the current administrator in the AWS management console:

After configuring power user access, run the following commands:

```
diagnose debug application awsd -1
diagnose debug enable
```

The output should display without error, as follows:

```
FGT # AWSD: update sdn connector AWS_SDN status to enabled
awsd sdn connector AWS_SDN prepare to update
awsd sdn connector AWS_SDN start updating
awsd get ec2 instance info successfully
awsd sdn connector AWS_SDN start updating IP addresses
awsd sdn connector AWS_SDN finish updating IP addresses
awsd reap child pid: 893
```

The AWS connector is now enabled. **3.** Create a dynamic firewall address for the configured AWS SDN connector: **a.** Go to *Policy & Objects > Addresses*. **b.** Click *Create New*, then select *Address*.

<!-- page 5203 -->

**c.** From the *Type* dropdown list, select *Dynamic*. **d.** From the *Sub Type* dropdown list, select *Fabric Connector Address*. **e.** From the *SDN Connector* dropdown list, select the AWS connector that you created. **f.** In the *Filter* field, add the desired filters. The following filters are supported:

| **Description** | **Key** | **Example value** |
|---|---|---|
| Architecture | architecture | x86 |
| Autoscaling group | AutoScaleGroup | 10703c-4f731e90-fortigate- payg-auto-scaling-group |
| AZ | placement.availabilityzone | us-east-1a |
| Endpoint DNS name | EndpointDNSName | vpce-06795... This filter spports the following ENI IP address types: • API gateway private endpoint • VPC endpoint for data API for Aurora • AWS PrivateLink for S3 • VPC endpoints for Lamdba |
| Group name | placement.groupname |  |
| Image ID | imageId | ami-123456 |
| Instance ID | instanceId | i-12345678 |
| Instance type | instanceType | t2.micro |
| Key name | keyName |  |
| Kubernetes (K8s) cluster | k8s_cluster |  |
| K8s label and its name | k8s_label.Name |  |
| K8s namespace | k8s_namespace |  |
| K8s node name | k8s_nodename |  |
| K8s pod name | k8s_podname |  |
| K8s region | k8s_region |  |
| K8s service name | k8s_servicename |  |
| K8s zone | k8s_zone |  |
| Private DNS name | privateDnsName | ip-172-31-10-211.us-west- 2.compute.internal |
| **Description** | **Key** | **Example value** |
| Public DNS name | publicDnsName | ec2-54-202-168-254.us- west- 2.compute.amazonaws.com |
| Security group ID | SecurityGroupId |  |
| Subnet ID | subnetId | sub-123456 |
| Tag and its name. This key supports a maximum of eight tags. | tag.Name |  |
| Tenancy placement | placement.tenancy |  |
| VPC ID | VpcId |  |

<!-- page 5204 -->

**4.** Ensure that the AWS SDN connector resolves dynamic firewall IP addresses: **a.** Go to *Policy & Objects > Addresses*. **b.** Hover over the address that you created to see a list of IP addresses for instances that belong to the configured security group. The following is an example for a public SDN address type:

The following is an example for a private SDN address type:

**To configure AWS SDN connector using CLI commands:**

**1.** Configure the AWS connector:

```
config system sdn-connector
    edit "&lt;connector-name&gt;"
        set access-key "&lt;example-access-key&gt;"
        set secret-key ENC &lt;example-secret-key&gt;
        set region "us-west-2"
        set vpc-id "vpc-e1e4b587"
        set update-interval 1
    next
end
```

<!-- page 5205 -->
**2.** Create a dynamic firewall address for the configured AWS SDN connector with the supported filter:

```
config firewall address
    edit "aws-ec2"
        set type dynamic
        set sdn "&lt;connector-name&gt;"
        set filter "SecurityGroupId=sg-05f4749cf84267548"
        set sdn-addr-type public
    next
    edit "aws-eks1"
        set type dynamic
        set sdn "&lt;connector-name&gt;"
        set filter "K8S_Region=us-west-2"
    next
end
```

**3.** Confirm that the AWS SDN connector resolves dynamic firewall IP addresses using the configured filter:

```
config firewall address
    edit "aws-ec2"
        set type dynamic
        set sdn "&lt;connector-name&gt;"
        set filter "SecurityGroupId=sg-05f4749cf84267548"
        set sdn-addr-type public
        config list
            edit "34.222.246.198"
            next
            edit "54.188.139.177"
            next
            edit "54.218.229.229"
            next
        end
    next
    edit "aws-eks1"
        set type dynamic
        set sdn "&lt;connector-name&gt;"
        set filter "K8S_Region=us-west-2"
        config list
            edit "192.168.114.197"
            next
            edit "192.168.167.20"
            next
            edit "192.168.180.72"
            next
            edit "192.168.181.186"
            next
            edit "192.168.210.107"
            next
        end
    next
end
```

<!-- page 5206 -->
**To add an EC2 instance to test automatic address population:**

**1.** Assume that you want to boot up another instance with an IP address of 34.222.246.178, which is currently stopped. This instance belongs to the security group that the aws-ec2 address is filtering for. In the AWS management portal, start the instance. **2.** Verify that the instance is running. **3.** At this point, running `show` again shows the SDN connector has automatically populated and added the 34.222.246.178 instance:

```
config firewall address
    edit "aws-ec2"
        set type dynamic
        set sdn "&lt;connector-name&gt;"
        set filter "SecurityGroupId=sg-05f4749cf84267548"
        set sdn-addr-type public
        config list
            edit "34.222.246.198"
            next
            edit "54.188.139.177"
            next
            edit "54.218.229.229"
            next
            edit "34.222.246.178"
            next
        end
    next
end
```

Therefore, administrators do not need to add this instance to the address manually. When you apply a firewall policy to this address, the policy automatically covers 34.222.246.178.

## Azure SDN connector using service principal

FortiOS automatically updates dynamic addresses for Azure using Azure SDN connector, including mapping attributes from Azure instances to dynamic address groups in FortiOS.

**To configure the Azure SDN connector using service principal:**

**1.** Create an Azure SDN connector: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** Select *Microsoft Azure*.

<!-- page 5207 -->

**c.** Configure the connector. See Azure SDN connector service principal configuration requirements:

**d.** Click *OK*. **2.** Create a dynamic firewall address for the Azure connector. **a.** Go to *Policy & Objects > Addresses* and select Address. **b.** Click *Create new*. **c.** From the *Type* dropdown list, select *Dynamic*. **d.** From the *Sub Type* dropdown list, select *Fabric Connector Address*. **e.** From the *SDN Connector* dropdown list, select the Azure SDN connector. **f.** In the *Filter* field, add filters as desired. The Azure SDN connector supports the following filters:

- `vm=<VM name>`

- `securitygroup=<nsg id>`

- `vnet=<VNet id>`

- `subnet=<subnet id>`

- `vmss=<VM scale set>`

- `tag.<key>=<value>`

- `servicetag=<value>`

- `tag.<key>=<value>` **g.** Click *OK*. **h.** Hover the cursor over the address name to see the dynamic IP addresses that the connector resolves.

### Configuring SDN connector proxy via FortiManager

FortiOS Azure SDN connector API calls can be relayed through a FortiManager proxy. FortiManager 8.0 supports this feature. This is recommended for large-scale deployments.

<!-- page 5208 -->

**To configure Azure SDN connector relay through FortiManager support:**

**1.** Configure the FortiManager: **a.** Provision an FMG_VM64_AZURE 8.0 instance in Azure. See Creating a FortiManager-VM. **b.** License the FortiManager instance. See Connecting to FortiManager. **c.** In FortiManager, go to *System Settings > Administrators*. **d.** Create a new administrator or edit an existing one. **e.** For *JSON API Access*, select *Read-Write*. **f.** Configure other fields as desired, then click *OK*. **2.** Provision a FGT_VM64_AZURE pay as you go instance in Azure. **3.** Configure the FortiManager proxy in the CLI:

```
config system sdn-proxy
    edit "FMG_proxy"
        set type fortimanager
        set server "fmg.labs.ca"
        set server-port 443
        set username "admin"
        set password "-=redacted=-"
    next
end
```

**4.** Configure two SDN connectors:

```
config system sdn-connector
    edit "FMG_proxy"
        set type azure
        set proxy "FMG_proxy"
        set use-metadata-iam disable
        set tenant-id "<tenant ID>"
        set client-id "<client ID>"
        set client-secret "-=redacted=-"
        set subscription-id "<subscription ID>"
        set resource-group "<resource group >"
    next
end
config firewall address
    edit "FMG_proxy"
        set type dynamic
        set sdn "FMG_proxy"
        set filter "Vnet=VNET0"
        set sdn-addr-type all
    next
end
config system sdn-connector
    edit "AZURE"
        set type azure
        set use-metadata-iam disable
        set tenant-id "<tenant ID>"
        set client-id "<client ID>"
        set client-secret "-=redacted=-"
        set subscription-id "<subscription ID>"
        set resource-group "<resource group >"
    next
end
config firewall address
    edit "AZURE"
        set type dynamic
        set sdn "AZURE"
        set filter "Vnet=VNET0"
        set sdn-addr-type all
    next
end
```

<!-- page 5209 -->
**5.** Go to Security Fabric > External Connectors and confirm that the connectors were created. **6.** Compare the resolved IP address list between the FMG_proxy and AZURE connectors and verify that the list is complete.

## Cisco ACI SDN connector using a standalone connector

You can use Cisco ACI (Application Centric Infrastructure) SDN connectors in dynamic firewall addresses.

The Fortinet SDN Connector for Cisco ACI can connect to ACI controllers either through a standalone FortiSDN Connector or by using a Direct Connector. Dynamic firewall addresses can then automatically import and track endpoint information from Cisco ACI for use in security policies. In addition to standard EPG objects, the Direct Connector supports Cisco ACI External EPG (l3extSubnet) subnets, allowing external networks advertised through L3Out configurations to be automatically imported into FortiOS. Administrators can create dynamic firewall addresses and filter imported objects using attributes such as L3OutName, L3OutEpg, L3OutSubnet, L3OutScope, and L3OutEpgTag, improving policy accuracy and simplifying integration with external routed networks.

Cisco ACI Direct Connector address filters support negation operators (!=), allowing administrators to exclude specific Cisco ACI external EPG (L3Out) subnets from dynamic firewall address objects. This simplifies policy management in environments with many imported subnets where only a small number of exceptions must be excluded. In addition to the existing external EPG filters, support is added for the L3OutSubnetDescription and L3OutSubnetNameAlias attributes, with full IPv4 and IPv6 compatibility.

**To configure a Cisco ACI connector in the GUI:**

**1.** Create the Cisco ACI SDN connector: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** In the *Private SDN* section, click *Application Centric Infrastructure (ACI)*. **c.** In the *Cisco ACI Connector* section, for *Type*, select *FortiSDN Connector* and configure the remaining settings as needed. **d.** Click *OK*.

<!-- page 5210 -->

**2.** Create the dynamic firewall address for the connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following settings: **i.** For *Type*, select *Dynamic*. **ii.** For *Sub Type*, select *Fabric Connector Address*. **iii.** For *SDN Connector*, select the first ACI connector. **iv.** Configure the remaining settings as needed. **d.** Click *OK*.

<!-- page 5211 -->

**To verify the dynamic firewall IPs are resolved by the SDN connector in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** In the address table, hover over the address to view which IPs it resolves to.

**To configure a Cisco ACI connector in the CLI:**

**1.** Create the SDN connector:

```
config system sdn-connector
    edit "aci1"
        set type aci
        set server "172.18.64.31"
        set username "admin"
        set password xxxxxxx
    next
end
```

**2.** Create the dynamic firewall address for the connector:

```
config firewall address
    edit "aci-address1"
        set type dynamic
        set sdn "aci1"
        set color 17
        set tenant "wqdai-ten"
        set epg-name "EPG-in"
        set sdn-tag "fffff"
    next
end
```

**To verify the dynamic firewall IPs are resolved by the SDN connector in the CLI:**

```
# diagnose firewall dynamic list
List all dynamic addresses:
aci1.aci.wqdai-ten.EPG-in.fffff: ID(171)
        ADDR(192.168.100.20)
```

### Example: CISCO ACI tenant with ACI external EPG subnets

Configure a CISCO ACI tenant with ACI external EPG subnets.

<!-- page 5212 -->

**To configure an ACI SDN connector in the GUI:**

**1.** On the FortiGate, go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *Private SDN* section, click *Application Centric Infrastructure (ACI)*. **3.** Enter a unique name for the connector. **4.** Set *Type* to *Direct Connection*.

**5.** Configure the remaining settings as needed, then click *OK*. **6.** Edit the connector to make sure that the ACI SDN connector status is up:

<!-- page 5213 -->

**To configure an ACI SDN connector in the CLI:**

```
config system sdn-connector
    edit "aci_direct_van"
        set type aci-direct
        set verify-certificate disable
        set server-list "10.59.8.35"
        set username "admin"
        set password xxxxxx
    next
end
```

Make sure that the ACI SDN connector status is up:

```
# diagnose sys sdn status aci_direct_van
SDN Connector
                                    Type
                                                Status
-------------------------------------------------------------
aci_direct_van
                                    aci-direct
                                                Up
```

**To create a IPv4 dynamic firewall address associated with the ACI SDN connector in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Enter a unique name for the address. **4.** Set *Type* to *Dynamic*. **5.** Set *Sub Type* to *Fabric Connector Address*.

<!-- page 5214 -->

**6.** Set *SDN Connector* to the ACI connector. **7.** Set the *Filter* selection to filter out needed addresses.

**8.** Configure the remaining settings as needed, then click *OK*.

**To create an IPv4 dynamic firewall address associated with the ACI SDN connector in the CLI:**

```
config firewall address
    edit "aci_direct_l3outepg_v4"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "L3OutEpg=ext1epg0"
    next
end
```

**To create a IPv6 dynamic firewall address associated with the ACI SDN connector in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *IPv6 Address*. **2.** Click *Create new*. **3.** Enter a unique name for the address. **4.** Set *Type* to *IPv6 Fabric Connector Address*. **5.** Set *SDN Connector* to the ACI connector. **6.** Set the *Filter* selection to filter out needed addresses.

<!-- page 5215 -->

**7.** Configure the remaining settings as needed, then click *OK*.

**To create an IPv6 dynamic firewall address associated with the ACI SDN connector in the CLI:**

```
config firewall address6
    edit "aci_direct_l3outepg_v6"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "L3OutEpg=lzou-ext-epg"
    next
end
```

**To check the resolved addresses in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address* or *IPv6 Address*. **2.** Hover over an address name and click *View Matches Addresses* in the pop-up, or edit the address and click *View Matches Addresses* in the right pane. The resolved dynamic addresses are shown in the *Matched Address List*.

**To check the resolved addresses in the CLI:**

```
# show firewall address aci_direct_l3outepg_v4
config firewall address
    edit "aci_direct_l3outepg_v4"
        ...
        config list
            ...
            edit "172.16.0.1/32"
            next
            edit "172.16.0.10/32"
            ...
        end
    next
end
# show firewall address6 aci_direct_l3outepg_v6
config firewall address6
    edit "aci_direct_l3outepg_v6"
        ...
        config list
            edit "2033::/64"
            next
            edit "8000::/1"
            next
            edit "::/0"
            next
            edit "::/1"
            next
            edit "::/64"
            next
        end
    next
end
```

<!-- page 5216 -->
### Example: Excluding ACI external EPG subnets

Negation operators are supported in Cisco ACI direct connector address object filters. This simplifies filtering by allowing administrators to exclude specific subnets instead of enumerating all included ones.

**To exclude subnets:**

**1.** Configure a CISCO ACI tenant with ACI external EPG subnets. **2.** On the FortiGate, configure ACI SDN connector.

```
config system sdn-connector
    edit "aci_direct_van"
        set type aci-direct
        set verify-certificate disable
        set server-list "10.59.8.35"
        set username "admin"
        set password *********
    next
end
```

**3.** Make sure that the ACI SDN connector status is up.

```
# diagnose sys sdn status aci_direct_van
SDN Connector
                                    Type
                                                Status
-------------------------------------------------------------
aci_direct_van
                                    aci-direct
                                                Up
```

<!-- page 5217 -->
**4.** Create dynamic firewall addresses (both IPv4 and IPv6) associated with the ACI SDN connector, and apply specific filters without negation to filter out the required addresses (0.0.0.0/0 and ::/1). The resolved dynamic addresses should appear in the configuration for the dynamic firewall address.

```
config firewall address
    edit "aci_direct_v4_normal"
        set uuid 91e469ac-fe0f-51f0-4de7-6429a66130b0
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext & L3OutSubnet=negate-subnet-v4-1"
        config list
            edit "0.0.0.0/0"
            next
        end
    next
end
config firewall address6
    edit "aci_direct_v6_normal"
        set uuid cf662c1a-fe10-51f0-affc-f317cf137c9d
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext&L3OutSubnet=negate-subnet-v6-2"
        config list
            edit "::/1"
            next
        end
    next
end
```

**5.** Create two more dynamic firewall addresses (both IPv4 and IPv6) associated with the ACI SDN connector, and apply specific filters with negation to negate the resolved addresses in the previous step (0.0.0.0/0 and ::/1). The resolved dynamic addresses should appear in the configuration for the dynamic firewall address.

```
config firewall address
    edit "aci_direct_v4_negation1"
        set uuid 6221b4a8-f8bb-51f0-d612-2c5060e8d37e
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext & L3OutSubnet!=negate-subnet-v4-1"
        config list
            edit "0.0.0.0/1"
            next
            edit "128.0.0.0/1"
            next
            edit "172.16.165.0/24"
            next
            edit "192.168.1.0/24"
            next
        end
    next
end
config firewall address6
    edit "aci_direct_v6_negation1"
        set uuid 8f336364-f8bc-51f0-9ce5-dd75bc837471
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext&L3OutSubnet!=negate-subnet-v6-2"
        config list
            edit "2033::/64"
            next
            edit "8000::/1"
            next
            edit "::/0"
            next
            edit "::/64"
            next
        end
    next
end
```

<!-- page 5218 -->
**6.** Create two more dynamic firewall addresses (both IPv4 and IPv6) associated with the ACI SDN connector, and apply specific filters with negation and a wildcard (*) to negate the specified L3OutSubnet filter. The resolved dynamic addresses should appear in the configuration for the dynamic firewall address.

```
config firewall address
    edit "aci_direct_v4_negation_wild"
        set uuid 5791bd76-fe10-51f0-0df0-fc8b52314ff6
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext & L3OutSubnet!=negate-subnet-v4-*"
        config list
            edit "172.16.165.0/24"
            next
            edit "192.168.1.0/24"
            next
        end
    next
end
config firewall address6
    edit "aci_direct_v6_negation_wild"
        set uuid cf68fa76-fe10-51f0-0111-1c1ba3ae0912
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext&L3OutSubnet!=negate-subnet-v6-*"
        config list
            edit "2033::/64"
            next
            edit "::/64"
            next
        end
    next
end
```

<!-- page 5219 -->
**7.** Create four more dynamic firewall addresses (both IPv4 and IPv6) associated with the ACI SDN connector, and apply specific filters for the supported L3OutSubnetDescription and L3OutSubnetNameAlias. The resolved dynamic addresses should appear in the configuration for the dynamic firewall address.

```
config firewall address
    edit "aci_addr4_L3OutSubnetDescription"
        set uuid 7db47bcc-fe0d-51f0-ed6f-d9606aa2199a
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext & L3OutSubnetDescription=descr 192.168.1.0/24"
        config list
            edit "192.168.1.0/24"
            next
        end
    next
end
config firewall address
    edit "aci_addr4_L3OutSubnetNameAlias"
        set uuid 7db619be-fe0d-51f0-7760-4334cf575bd4
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext & L3OutSubnetNameAlias=alias-172.16.165.0"
        config list
            edit "172.16.165.0/24"
            next
        end
    next
end
config firewall address6
    edit "aci_addr6_L3OutSubnetDescription"
        set uuid 6dfe4df6-fe0e-51f0-4ddf-4d9c2f15ac45
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext&L3OutSubnetDescription=descr 2033::/64"
        config list
            edit "2033::/64"
            next
        end
    next
end
config firewall address6
    edit "aci_addr6_L3OutSubnetNameAlias"
        set uuid b5cb14a2-fe0e-51f0-87f4-ecb5ee03661c
        set type dynamic
        set sdn "aci_direct_van"
        set color 18
        set filter "L3OutName=lzou-ext | L3OutSubnetNameAlias=alias-192.168.1.0"
        config list
            edit "2033::/64"
            next
            edit "8000::/1"
            next
            edit "::/0"
            next
            edit "::/1"
            next
            edit "::/64"
            next
        end
    next
end
```

<!-- page 5220 -->
## Import IPv6 addresses from an APIC controller

IPv6 addresses can be imported from an APIC controller. The ACI direct connection SDN connectors support the `Tenant`, `Application`, `Epg`, `Tag`, and `Esg` filters.

In the following example, an APIC controller with IPv6 addresses is configured. The IPv6 addresses are then imported to the FortiGate through an ACI direct connection SDN connector.

**To import IPv6 addresses from an APIC controller in the CLI:**

**1.** Configure the external APIC controller with IPv6 addresses configured in the subnets. **2.** In the FortiGate, configure the ACI direct connection SDN connector to connector to the APIC controller:

```
config system sdn-connector
    edit "aci_direct_van"
        set type aci-direct
        set verify-certificate disable
        set server-list "10.10.8.35"
        set username "admin"
        set password xxxxxx
    next
end
```

<!-- page 5221 -->
**3.** Confirm that the SDN connector status is up:

```
# diagnose sys sdn status aci_direct_van
SDN Connector
                                    Type
                                                Status
-------------------------------------------------------------
aci_direct_van
                                    aci-direct
                                                Up
```

**4.** Create an IPv6 dynamic firewall address associated with the SDN connector and define specific filters to filter out needed addresses:

```
config firewall address6
    edit "aci_direct_v6_epg_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Epg=*lzou*"
    next
    edit "aci_direct_v6_tenant_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Tenant=lzou-v6"
    next
    edit "aci_direct_v6_app_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Application=*ap*"
    next
    edit "aci_direct_v6_tag_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "tag.lzou-app-key=lzou-app-val"
    next
    edit "aci_direct_v6_esg_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Esg=lzou-esg*"
    next
end
```

**5.** Review the resolved IPv6 addresses that were saved in the IPv6 firewall address configuration:

```
# show firewall address6
config firewall address6
......
    edit "aci_direct_v6_epg_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Epg=*lzou*"
        config list
            edit "fd00:0:0:1::111"
            next
            edit "fd00:0:0:2::222"
            next
        end
    next
    edit "aci_direct_v6_tenant_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Tenant=lzou-v6"
        config list
            edit "fd00:0:0:1::111"
            next
            edit "fd00:0:0:2::222"
            next
        end
    next
    edit "aci_direct_v6_app_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Application=*ap*"
        config list
            edit "2001:db8:3333:4444:cccc:dddd:eeee:ffff"
            next
            edit "2001:db8:85a3::8a2e:370:1122"
            next
        end
    next
    edit "aci_direct_v6_tag_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "tag.lzou-app-key=lzou-app-val"
        config list
            edit "fd00:0:0:1::111"
            next
        end
    next
    edit "aci_direct_v6_esg_1"
        set type dynamic
        set sdn "aci_direct_van"
        set filter "Esg=lzou-esg*"
        config list
            edit "fd00:0:0:1::111"
            next
        end
    next
end
```

<!-- page 5222 -->
**To import IPv6 addresses from an APIC controller in the GUI:**

**1.** Configure the external APIC controller with IPv6 addresses configured in the subnets. **2.** In the FortiGate, configure the ACI direct connection SDN connector to connector to the APIC controller: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*. **c.** Select the SDN type. **d.** Enter a *Name*.

<!-- page 5223 -->

**e.** Set the *Type* to *Direct Connection*. **f.** Enter the IP address. **g.** Configure other fields, as needed. **h.** Click *OK*.

**3.** Confirm that the SDN connector status is up in the CLI:

```
# diagnose sys sdn status aci_direct_van
SDN Connector
                                    Type
                                                Status
-------------------------------------------------------------
aci-direct-van
                                    aci-direct
                                                Up
```

**4.** Create an IPv6 dynamic firewall address associated with the SDN connector: **a.** Go to *Policy & Objects > Addresses*. **b.** Select the *IPv6 Address* tab. **c.** Click *Create New*. **d.** Enter a *Name*. **e.** Set the *Type* to *IPv6 Fabric Connector Address*. **f.** Select the *SDN Connector* previously created. **g.** Set the *Filter* selection to filter out needed addresses. **h.** Click *OK*.

<!-- page 5224 -->

**5.** Review the resolved IPv6 addresses that were saved in the IPv6 firewall address configuration: **a.** Go to *Policy & Objects > Addresses*. **b.** Select the *IPv6 Address* tab. **c.** Edit the new address. **d.** Click *View Matched Addresses*. A list is displayed of resolved IPv6 addresses.

## Retrieve IPv6 dynamic addresses from Cisco ACI SDN connector

IPv6 dynamic addresses can be retrieved from Cisco ACI SDN connectors. IPv6 addresses imported from Cisco ACI to the Fortinet SDN Connector VM can be imported into the FortiGate as IPv6 dynamic addresses. The Fortinet SDN Connector VM must be running version 1.1.10 or later.

```
config firewall address6
    edit <name>
        set type dynamic
        set sdn <ACI_connector>
    next
end
```

The following example assumes the Fortinet SDN Connector VM has already connected to Cisco ACI and learned the IPv6 addresses. See Configuring the SDN Connector in the Cisco ACI Administration Guide for more information. The *Dynamic Address List* values for the DN with the filter *tn-Fortinet/ap-ApplicationProfile/epg-* *App1* is used in this example.

<!-- page 5225 -->

**To configure the Cisco ACI connector and dynamic address:**

**1.** Configure the Cisco ACI SDN connector:

```
config system sdn-connector
    edit "aci_64.115_115"
        set type aci
        set server-list "10.6.30.115"
        set server-port 5671
        set username "admin"
        set password xxxxxxx
    next
end
```

**2.** Verify that the SDN connector status is up:

```
# diagnose sys sdn status "aci_64.115_115"
SDN Connector
                                    Type
                                                Status
-------------------------------------------------------------
aci_64.115_115
                                    aci
                                                Up
```

**3.** Configure the IPv6 dynamic firewall address (filters for tenant and endpoint group are used in this example):

```
config firewall address6
    edit "aci-add6-App1"
        set type dynamic
        set sdn "aci_64.115_115"
        set color 17
        set tenant "Fortinet"
        set epg-name "App1"
    next
end
```

**4.** Verify the list of resolved IPv6 addresses:

<!-- page 5226 -->

```
# diagnose firewall dynamic6 list "aci-add6-App1"
aci_64.115_115.aci.Fortinet.App1.*: ID(220)
        ADDR(2001:cafe:654e:7d1:df4a:5f7c:3ab2:361a)
        ADDR(2001:cafe:da3:69c3:4136:eb69:90ea:9481)
        ADDR(2001:cafe:b9a7:793a:abc4:9c29:385b:6e11)
        ADDR(2001:cafe:1880:e8d5:21af:4837:854:603c)
        ADDR(2001:cafe:f00f:8d5b:f4f9:ab2c:98fe:32c0)
```

## ClearPass endpoint connector via FortiManager

ClearPass Policy Manager (CPPM) is a network access system that can send information about authenticated users to third party systems, such as a FortiGate or FortiManager.

In this example, communications are established between CPPM and FortiManager, and then the FortiManager forwards information to a managed FortiGate. On the FortiGate, the user information can be used in firewall policies and added to FSSO dynamic addresses.

### Configure the FortiManager

Establish communications between FortiManager and CPPM so that FortiManager can synchronize CPPM user groups. See Creating a ClearPass connector in the FortiManager Administration Guide.

FortiManager forwards the group information to managed FortiGates.

### Adding CPPM FSSO user groups to a local user group

**To add CPPM user groups to a local user group in the GUI:**

**1.** On the FortiGate, go to *User & Authentication > User Groups*. **2.** Click *Create New*. **3.** Enter a name for the group and set *Type* to *Fortinet Single Sign-On (FSSO)*.

<!-- page 5227 -->

**4.** Click the *Members* field, and add one or more FSSO groups. FSSO groups can come from multiple sources; CPPM FSSO groups are prefixed with *cp_* and are listed under the *FortiManager* heading.

**5.** Click *OK*.

**To add CPPM user groups to a local user group in the CLI:**

```
config user group
    edit fsso-group
        set group-type fsso-service
        set member "cp_test_[Employee]" "cp_test_FSSOROLE"
    next
end
```

### Using the local FSSO user group in a firewall policy

**To add the local FSSO user group to a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create a new policy, or edit an existing one. **3.** Click in the *Source* field and add the *fsso-group* user group.

<!-- page 5228 -->

CPPM user groups can also be added directly to the policy. **4.** Click *OK*.

**To add the local FSSO user group to a firewall policy in the CLI:**

```
config firewall policy
    edit 1
        set name "pol1"
        set srcintf "port2"
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set groups "fsso-group"
        set nat enable
    next
end
```

### Verification

**To verify that a user was added to the FSSO list on the FortiGate:**

**1.** Log on to the client and authenticate with CPPM. After successful authentication, the user is added to the FSSO list on the FortiGate. **2.** On the FortiGate, go to *Dashboard > Assets & Identities* and look at the *Firewall Users* widget to verify that the user was added.

<!-- page 5229 -->

The user group *cp_test_FSSOROLE* is listed separately because the user is a member of that group on the CPPM.

**To verify that traffic can pass the firewall:**

**1.** Log on to the client and browse to an external website. **2.** On the FortiGate, go to *Dashboard > FortiView Sources*. **3.** Double-click on the user and select the *Destinations* tab to verify that traffic is being passed by the firewall.

**To verify the user address groups:**

```
show user adgrp
    config user adgrp
        edit "cp_test_FSSOROLE"
            set server-name "FortiManager"
        next
        edit "cp_test_[AirGroup v1]"
            set server-name "FortiManager"
        next
        edit "cp_test_[AirGroup v2]"
            set server-name "FortiManager"
        next
        edit "cp_test_[Aruba TACACS read-only Admin]"
            set server-name "FortiManager"
        next
        edit "cp_test_[Aruba TACACS root Admin]"
            set server-name "FortiManager"
        next
        edit "cp_test_[BYOD Operator]"
            set server-name "FortiManager"
        next
        edit "cp_test_[Contractor]"
            set server-name "FortiManager"
        next
        edit "cp_test_[Device Registration]"
            set server-name "FortiManager"
        next
        ...
        edit "CN=group1,OU=Testing,DC=Fortinet-FSSO,DC=COM"
            set server-name "Local FSSO Agent"
                                                <----- !!!
        next
    end
```

## GCP SDN connector using service account

FortiOS automatically updates dynamic addresses for GCP using a GCP SDN connector, including mapping attributes from GCP instances to dynamic address groups in FortiOS.

<!-- page 5230 -->

**To configure GCP connector using the GUI:**

**1.** In FortiOS, go to *Security Fabric > External Connectors*. **2.** Click *Create New*, and select *Google Cloud Platform (GCP)*. Note you can create only one SDN Connector per connector type. For example, you can create one entry for GCP. **3.** Configure the connector as follows: **a.** *Project name*: Enter the name of the GCP project. The VMs whose IP addresses you want to populate should be running within this project. **b.** *Service account email*: Enter the email address associated with the service account that will call APIs to the GCP project specified above. **c.** *Private key*: Enter the private key statement as shown in the text box. For details, see Creating a GCP service account.

Once the connector is successfully configured, a green indicator appears at the bottom right corner. If the indicator is red, the connector is not working. See Troubleshooting GCP SDN Connector. **4.** Create a dynamic firewall address for the configured GCP SDN connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the address: **i.** *Name*: Enter the desired name. **ii.** *Type*: Select *Dynamic*. **iii.** *Fabric Connector Type*: Select *Google Cloud Platform (GCP)*. **iv.** *Filter*: The SDN connector automatically populates and updates only instances that match this filtering condition. Currently GCP supports the following filters:

- `id=<instance id>` : This matches an VM instance ID.

- `name=<instance name>` : This matches a VM instance name.

- `zone=<gcp zones>` : This matches a zone name.

<!-- page 5231 -->

- `network=<gcp network name>` : This matches a network name.

- `subnet=<gcp subnet name>` : This matches a subnet name.

- `tag=<gcp network tags>` : This matches a network tag.

- `label.<gcp label key>=<gcp label value>` : This matches a free form GCP label key and its value. In the example, the filter is set as `'network=default & zone=us-central-1f’`. This configuration populates all IP addresses that belong to the default network in the zone us-central-1f. You can set filtering conditions using multiple entries with AND ("&") or OR ("|"). When both AND and OR are specified, AND is interpreted first, then OR. Note that wildcards (such as the asterisk) are not allowed in filter values.

**v.** Click *OK*. The address has been created. Wait for a few minutes before the setting takes effect. You will know that the address is in effect when the exclamation mark disappears from the address entry. When you hover over the address, you can see the list of populated IP addresses.

If the exclamation mark does not disappear, check the address settings.

## IBM Cloud SDN connector using API keys

FortiOS can automatically update dynamic addresses for IBM Cloud using an SDN connector. For information on creating and managing the API key, see the IBM Cloud documentation.

<!-- page 5232 -->

In 8.0.3, you do not need to specify the generation of IBM Compute Generation.

**To configure an IBM Cloud SDN connector using the GUI:**

**1.** Create an SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*, then select *IBM Cloud*. **c.** In the *Name* field, enter the desired connector name. **d.** For *Status*, select *Enabled*. **e.** For *Update interval*, configure the desired update interval for dynamic object updates. **f.** From the *Region* dropdown list, select the IBM Cloud region. **g.** In the *API key* field, enter the IBM Cloud API key.

**h.** Click *OK*. **2.** Create dynamic firewall addresses for the configured connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** From the *Type* dropdown list, select *Dynamic*. **d.** From the *Sub Type* dropdown list, select *Fabric Connector Address*. **e.** From the *SDN Connector* dropdown list, select the IBM SDN connector. **f.** In the *Filter* field, add the desired filters. The following filters are supported:

<!-- page 5233 -->

- <InstanceId>

- <InstanceName>

- <ImageId>

- <ImageName>

- <Architecture>

- <Profile>

- <Vpc>

- <Zone>

- <Subnet>

- <ResourceGroup>

**g.** Click *OK*. **3.** Ensure that the connector resolves dynamic firewall IP addresses: **a.** Go to *Policy & Objects > Addresses*. **b.** Hover over the addresses created in step 2 to see a list of IP addresses that the connector has resolved:

**To configure an IBM Cloud SDN connector using the CLI:**

**1.** Create SDN connector:

```
config system sdn-connector
    edit "ibm"
        set status enable
        set type ibm
        set api-key xxxxxx
        set ibm-region us-south
        set update-interval 60
    next
end
```

**2.** Create dynamic firewall addresses for the configured connector:

```
config firewall address
    edit "ibm_add"
        set type dynamic
        set sdn "ibm"
        set color 19
        set filter "Vpc=alex-vpc1"
    next
end
```

<!-- page 5234 -->
**3.** Ensure that the connector resolves dynamic firewall IP addresses:

```
# show firewall address ibm_add
config firewall address
    edit "ibm_gen1_add"
        set uuid 586841c4-7f46-51ea-dc66-dbf840af03d3
        set type dynamic
        set sdn "ibm"
        set color 19
        set filter "Vpc=alex-vpc1"
        config list
            edit "10.240.0.49"
            next
            edit "10.240.0.75"
            next
            edit "169.61.227.88"
            next
            edit "52.117.170.31"
            next
        end
    next
end
```

## Kubernetes (K8s) SDN connectors

The following topics provide information about configuring Kubernetes SDN connectors:

- AliCloud Kubernetes SDN connector using access key on page 5234

- EKS SDN connector using access key on page 5237

- Azure Kubernetes (AKS) SDN connector using client secret on page 5239

- GCP Kubernetes (GKE) SDN connector using service account on page 5242

- Oracle Kubernetes (OKE) SDN connector using certificates on page 5245

- Private cloud K8s SDN connector using secret token on page 5248

- Multus CNI for Kubernetes connectors on page 5251

### AliCloud Kubernetes SDN connector using access key

When an AliCloud SDN connector is configured, dynamic address objects can support Kubernetes filters based on cluster, service, node, pod, and more.

The following address filters can be applied:

<!-- page 5235 -->

- K8S_Cluster

- K8S_Namespace

- K8S_ServiceName

- K8S_NodeName

- K8S_PodName

- K8S_Region

- K8S_Zone

- K8S_Label

**To configure an AliCloud SDN connector with a Kubernetes filter in the GUI:**

**1.** Configure the AliCloud SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*, and select *AliCloud*. **c.** Configure the settings as needed and click *OK*.

**2.** Create a dynamic firewall address with the supported Kubernetes filter: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new* and enter a name. **c.** Configure the following settings: **i.** For *Type*, select *Dynamic*. **ii.** For *Sub Type*, select *Fabric Connector Address*. **iii.** For *SDN Connector*, select the connector created in step 1. **iv.** For *SDN address type*, select *Private*. **v.** For *Filter*, select *K8S_Cluster=zhmcluster*. **d.** Click *OK*. The corresponding IP addresses are dynamically updated and resolved after applying the Kubernetes filter. **3.** Confirm that the AliCloud SDN connector resolves dynamic firewall IP addresses using the configured filter: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** In the address table, hover over the address created in step 2 to view which IPs it resolves to:

<!-- page 5236 -->

**To configure an AliCloud SDN connector with a Kubernetes filter in the CLI:**

**1.** Configure the AliCloud SDN connector:

```
config system sdn-connector
    edit "ali1"
        set type alicloud
        set access-key "****************"
        set secret-key xxxxxxxx
        set region "us-west-1"
    next
end
```

**2.** Create a dynamic firewall address with the supported Kubernetes filter:

```
config firewall address
    edit "ali_add1"
        set type dynamic
        set sdn "ali1"
        set color 10
        set filter "K8S_Cluster=zhmcluster1"
    next
end
```

**3.** Confirm that the AliCloud SDN connector resolves dynamic firewall IP addresses using the configured filter:

```
config firewall address
    edit "ali_add1"
        show
            config firewall address
                edit "ali_add1"
                    set uuid c48e4f00-5435-51eb-0547-aced5cf80f1f
                    set type dynamic
                    set sdn "ali1"
                    set color 10
                    set filter "K8S_Cluster=zhmcluster1"
                    config list
                        edit "10.0.0.28"
                        next
                        edit "10.0.0.29"
                        next
                        edit "10.0.0.30"
                        next
                        ...
                    end
                next
            end
    next
end
```

<!-- page 5237 -->
### EKS SDN connector using access key

AWS SDN connectors support dynamic address groups based on AWS Kubernetes (EKS) filters.

If there is an authorization issue with the dynamic address resolution of Kubernetes (K8s) IP addresses and/or the K8s dynamic addresses fail to display, confirm that you have set the correct Identity & Access Management permissions or role assignments. For more information, see How do I provide access to other IAM users and roles after cluster creation in Amazon EKS?.

**To enable an AWS SDN connector to fetch IP addresses from EKS:**

**1.** Go to *Security Fabric > External Connectors*. Click *Create New*, then select *Amazon Web Services (AWS)*. Configure the SDN connector as desired. See AWS SDN connector using access keys on page 5201.

**2.** Go to *Policies & Objects > Addresses* and select *Address*. **3.** Click *Create new* to create a dynamic firewall address for the configured SDN connector using the supported K8s filter. **4.** From the *Type* dropdown list, select *Dynamic*.

<!-- page 5238 -->

**5.** From the *Sub Type* dropdown list, select *Fabric Connector Address*. **6.** From the *SDN Connector* dropdown list, select the desired SDN connector. **7.** In the *Filter* field, add the desired filters. The following filters are supported:

| **Filter** | **Description** |
|---|---|
| k8s_cluster | Name of K8s cluster. |
| k8s_namespace | Namespace of a K8s service or pod. |
| k8s_svcname | Name of a K8s service. |
| k8s_nodename | Name of a K8s node. |
| k8s_zone | Zone of a K8s node. |
| k8s_region | Region of a Kubernetes node. |
| k8s_podname | Name of a Kubernetes pod. |
| k8s_label.xxx | Name of label of a Kubernetes resource (cluster/service/node/pod). |

**8.** Configure the rest of the settings, then click *OK*. **9.** Ensure that the SDN connector resolves the dynamic firewall address IP addresses by going to *Policy* *& Objects > Addresses* and hovering over the newly created address.

<!-- page 5239 -->

**To configure an EKS SDN connector through the CLI:**

**1.** Configure the SDN connector:

```
config system sdn-connector
    edit "aws1"
        set type aws
        set access-key "<aws-access-key-id>"
        set secret-key xxxxx
        set region "us-west-2"
        set update-interval 30
    next
end
```

**2.** Create a dynamic firewall address for the SDN connector with a supported Kubernetes filter:

```
config firewall address
    edit "aws-pod"
        set type dynamic
        set sdn "aws1"
        set filter "K8S_PodName=aws-node-g6zhx"
    next
end
```

The SDN connector resolves the dynamic firewall address IP address:

```
config firewall address
    edit "aws-pod"
        set type dynamic
        set sdn "aws1"
        set filter "K8S_PodName=aws-node-g6zhx"
        config list
            edit "192.168.114.197"
            next
        end
    next
end
```

### Azure Kubernetes (AKS) SDN connector using client secret

Azure SDN connectors support dynamic address groups based on Azure Kubernetes (AKS) filters.

**To enable an Azure SDN connector to fetch IP addresses from Azure Kubernetes:**

**1.** Configure the Azure SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*, and select *Azure*. **c.** Configure as shown substituting the region, tenant and client IDs, and client secret for your deployment. See Azure SDN connector service principal configuration requirements.

<!-- page 5240 -->

**2.** Create a dynamic firewall address for the configured K8s SDN connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** From the *Type* dropdown list, select *Dynamic*. **d.** From the *Sub Type* dropdown list, select *Fabric Connector Address*. **e.** From the *SDN Connector* dropdown list, select the desired SDN connector. **f.** In the *Filter* field, add the desired filter. The following filters are supported:

| **Filter** | **Description** |
|---|---|
| k8s_cluster | Name of Kubernetes cluster. |
| k8s_namespace | Namespace of a Kubernetes service or pod. |
| k8s_svcname | Name of a Kubernetes service. |
| k8s_nodename | Name of a Kubernetes node. |
| k8s_zone | Zone of a Kubernetes node. |
| k8s_region | Region of a Kubernetes node. |
| k8s_podname | Name of a Kubernetes pod. |
| k8s_label.xxx | Name of label of a Kubernetes resource (cluster/service/node/pod). |

In this example, the address is configured to automatically populate and update IP addresses only for instances that belong to the zhmKC cluster:

<!-- page 5241 -->

**3.** Ensure that the K8s SDN connector resolves dynamic firewall IP addresses: **a.** Go to *Policy & Objects > Addresses*. **b.** Hover over the address created in step 2 to see a list of IP addresses for instances that belong to the zhmKC cluster as configured in step 2:

**To configure an Azure Kubernetes SDN connector through the CLI:**

**1.** Configure the SDN connector:

```
config system sdn-connector
    edit "azure1"
        set type azure
        set tenant-id "942b80cd-1b14-42a1-8dcf-4b21dece61ba"
        set client-id "14dbd5c5-307e-4ea4-8133-68738141feb1"
        set client-secret xxxxx
        set update-interval 30
    next
end
```

<!-- page 5242 -->
**2.** Create a dynamic firewall address for the SDN connector with a supported Kubernetes filter. In this example, the address will automatically populate and update IP addresses only for instances that belong to the zhmKC cluster:

```
config firewall address
    edit "az-k8s-cluster"
        set type dynamic
        set sdn "azure1"
        set filter "K8S_Cluster=zhmKC"
    next
end
```

**3.** Confirm that the Azure SDN connector resolves dynamic firewall IP addresses using the configured filter:

```
config firewall address
    edit "az-k8s-cluster"
        set type dynamic
        set sdn "azure1"
        set filter "K8S_Cluster=zhmKC"
        config list
            edit "10.240.0.4"
            next
            edit "10.240.0.5"
            next
            edit "10.244.0.10"
            next
        end
    next
end
```

### GCP Kubernetes (GKE) SDN connector using service account

Google Cloud Platform (GCP) SDN connectors support dynamic address groups based on GCP Kubernetes Engine (GKE) filters.

<!-- page 5243 -->

**To enable a GCP SDN connector to fetch IP addresses from GKE:**

**1.** Go to *Security Fabric > External Connectors*, and configure an SDN connector for GCP.

**2.** Go to *Policies & Objects > Addresses* and create a dynamic firewall address for the configured SDN connector using the supported Kubernetes filter. **3.** To filter out the Kubernetes IP addresses, select the address filter or filters. The following filters are supported:

| **Filter** | **Description** |
|---|---|
| k8s_cluster | Name of Kubernetes cluster. |
| k8s_namespace | Namespace of a Kubernetes service or pod. |
| k8s_svcname | Name of a Kubernetes service. |
| k8s_nodename | Name of a Kubernetes node. |
| k8s_zone | Zone of a Kubernetes node. |
| k8s_region | Region of a Kubernetes node. |
| k8s_podname | Name of a Kubernetes pod. |
| k8s_label.xxx | Name of label of a Kubernetes resource (cluster/service/node/Pod). |

In this example, the GCP SDN connector will automatically populate and update IP addresses only for instances that belong to the zhm-kc3 cluster:

<!-- page 5244 -->

**4.** Configure the rest of the settings, then click *OK*. The dynamic firewall address IP is resolved by the SDN connector.

**To configure a GCP Kubernetes SDN connector through the CLI:**

**1.** Configure an SDN connector for Kubernetes:

```
config system sdn-connector
    edit "gcp1"
        set type gcp
        set gcp-project "dev-project-001-166400"
        set service-account "966517025500-compute@developer.gserviceaccount.com"
        set update-interval 30
    next
end
```

**2.** Create a dynamic firewall address for the SDN connector with a supported Kubernetes filter:

<!-- page 5245 -->

```
config firewall address
    edit "gcp-k8s-cluster"
        set type dynamic
        set sdn "gcp1"
        set filter "K8S_Cluster=zhm-kc3"
    next
end
```

The dynamic firewall address IP is resolved by the SDN connector:

```
config firewall address
    edit "gcp-k8s-cluster"
        set type dynamic
        set sdn "gcp1"
        set filter "K8S_Cluster=zhm-kc3"
        config list
            edit "10.0.2.4"
            next
            edit "10.0.2.7"
            next
            edit "10.28.0.13"
            next
        end
    next
end
```

### Oracle Kubernetes (OKE) SDN connector using certificates

OCI SDN connectors support dynamic address groups based on Oracle Kubernetes (OKE) filters.

**To enable an OCI SDN connector to fetch IP addresses from Oracle Kubernetes:**

**1.** Configure the OCI SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*, and select *Oracle Cloud Infrastructure (OCI)*. **c.** Configure as shown substituting the region, tenant and client IDs, and client secret for your deployment. The update interval is in seconds.

<!-- page 5246 -->

**2.** Create dynamic firewall addresses for the configured SDN connector with supported Kubernetes filter: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** In the *Filter* field, select the desired filters. The following filters are supported:

| **Filter** | **Description** |
|---|---|
| k8s_cluster | Name of Kubernetes cluster. |
| k8s_namespace | Namespace of a Kubernetes service or pod. |
| k8s_svcname | Name of a Kubernetes service. |
| k8s_nodename | Name of a Kubernetes node. |
| k8s_zone | Zone of a Kubernetes node. |
| k8s_region | Region of a Kubernetes node. |
| k8s_podname | Name of a Kubernetes pod. |
| k8s_label.xxx | Name of label of a Kubernetes resource (cluster/service/node/Pod). |

**3.** Confirm that the SDN connector resolves dynamic firewall IP addresses:

<!-- page 5247 -->

**a.** Go to *Policy & Objects > Addresses*. **b.** Hover over the address created in step 2 to see a list of IP addresses for instances:

**To configure an SDN connector through the CLI:**

**1.** Configure the OCI SDN connector:

```
config system sdn-connector
    edit "oci1"
        set type oci
        set tenant-id
"ocid1.tenancy.oc1..aaaaaaaambr3uzztoyhweohbzqqdo775h7d3t54zpmzkp4b2cf35vs55cxxx"
        set user-id
"ocid1.user.oc1..aaaaaaaaq2lfspeo3uetzbzpiv2pqvzzevozccnys347stwssvizqlatfxxx"
        set compartment-id
"ocid1.compartment.oc1..aaaaaaaaelxxdjazqo7nzczpgypyiqcgkmytjry6nfq5345vw7eavpwnmxxx"
        set oci-region ashburn
        set oci-cert "cert-sha2"
        set update-interval 30
    next
end
```

**2.** Create dynamic firewall addresses for the configured SDN connector with supported Kubernetes filter:

```
config firewall address
    edit "k8s_nodename"
        set type dynamic
        set sdn "oci1"
        set filter "K8S_NodeName=129.213.120.172"
    next
end
```

**3.** Confirm that the SDN connector resolves dynamic firewall IP addresses:

<!-- page 5248 -->

```
config firewall address
    edit "k8s_nodename"
        set type dynamic
        set sdn "oci1"
        set filter "K8S_NodeName=129.213.120.172"
        config list
            edit "10.0.32.2"
            next
            edit "10.244.2.2"
            next
            edit "10.244.2.3"
            next
            edit "10.244.2.4"
            next
            edit "10.244.2.5"
            next
        end
    next
end
```

### Private cloud K8s SDN connector using secret token

FortiOS automatically updates dynamic and cluster IP addresses for Kubernetes (K8s) by using a K8s SDN connector, enabling FortiOS to manage K8s pods as global address objects, as with other connectors. This includes mapping the following attributes from K8s instances to dynamic address groups in FortiOS:

| **Filter** | **Description** |
|---|---|
| Namespace | Filter service IP addresses in a given namespace. |
| ServiceName | Filter service IP addresses by the given service name. |
| NodeName | Filter node IP addresses by the given node name. |
| PodName | Filter IP addresses by the pod name. |
| Label.XXX | Filter service or node IP addresses with the given label XXX. For example: `K8S_Label.app=nginx`. |

FortiOS 6.2.3 and later collect cluster IP addresses in addition to external IP addresses for exposed K8s services.

There is no maximum limit for the number of IP addresses populated with the filters.

**To configure K8s SDN connector using the GUI:**

**1.** Configure the K8s SDN connector: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** Select *Kubernetes*. **c.** Enter a name for the connector.

<!-- page 5249 -->

**d.** In the *IP* field, enter the IP address that you obtained in Obtaining the IP address, port, and secret token in Kubernetes. **e.** In the *Port* field, select *Specify*, then enter the port that you obtained in Obtaining the IP address, port, and secret token in Kubernetes. **f.** In the *Secret token* field, enter the token that you obtained in Obtaining the IP address, port, and secret token in Kubernetes. **g.** Configure the remaining fields as needed. **2.** Create a dynamic firewall address for the configured K8s SDN connector: **a.** Go to *Policy & Objects > Addresses* and, on the *Address* tab, click *Create new*. **b.** Set the address name, and configure the interface. **c.** Set *Type* to *Dynamic* and *Sub Type* to *Fabric Connector Address*. **d.** Select the required filter from the *Filter* dropdown list. In this example, the K8s SDN connector will automatically populate and update IP addresses only for node instances that match the specified node name:

**3.** Ensure that the K8s SDN connector resolves dynamic firewall IP addresses: **a.** Go to *Policy & Objects > Addresses*. **b.** Hover over the just created address and click *View Matched Addresses* in the pop up to see a list of IP addresses for node instances that match the node name:

<!-- page 5250 -->

**To configure K8s SDN connector using CLI commands:**

**1.** Configure the K8s SDN connector: See Obtaining the IP address, port, and secret token in Kubernetes.

```
config system sdn-connector
    edit "kubernetes1"
        set type kubernetes
        set server <IP address>
        set server-port <port>
        set secret-token <secret token>
        set update-interval 30
    next
end
```

**2.** Create a dynamic firewall address for the configured K8s SDN connector with the supported K8s filter. In this example, the K8s SDN connector will automatically populate and update IP addresses only for node instances that match the specified node name:

```
config firewall address
    edit "k8s_nodename"
        set type dynamic
        set sdn "kubernetes1"
        set filter "K8S_NodeName=van-201669-pc1"
    next
end
```

**3.** Confirm that the K8s SDN connector resolves dynamic firewall IP addresses using the configured filter:

```
config firewall address
    edit "k8s_nodename"
        set type dynamic
        set sdn "kubernetes1"
        set filter "K8S_NodeName=van-201669-pc1"
        config list
            edit "172.16.65.227"
            next
        end
    next
end
```

**To troubleshoot the connection:**

**1.** In FortiOS, run the following commands:

```
diagnose deb application kubed -1
diagnose debug enable
```

**2.** Reset the connection on the web UI to generate logs and troubleshoot the issue. The following shows the output in the case of a failure:

<!-- page 5251 -->

The following shows the output in the case of a success:

### Multus CNI for Kubernetes connectors

FortiGate now supports Multus CNI (container network interface) for Kubernetes connectors, ensuring that all IP addresses, including those configured at runtime, are accurately retrieved and added to Firewall address dynamic objects, enhancing network security integration.

### Prerequisites

To enable FortiGate to integrate with a Kubernetes cluster using Multus CNI, the following prerequisites must be met:

**Kubernetes cluster setup:**

- A Kubernetes cluster must be deployed and operational.

- The cluster must have Multus CNI configured to support multiple network interfaces per pod.

**Pod deployment with required annotations:**

A pod must be deployed with the appropriate Multus CNI annotations to expose both IPv4 and IPv6 addresses. Ensure the following:

**1.** k8s.v1.cni.cncf.io/network-status This annotation must include a default network interface:

<!-- page 5252 -->

- IPv4 address: **10.244.0.11**

- Interface name: such as **eth0** **2.** k8s.v1.cni.cncf.io/network-extra-info This annotation must define two additional networks:

- Network 1:

- default/bridge-net-static

- IPv4 address: 10.244.1.111

- IPv6 address: 2001:0db8:85a3:0000:0000:8a2e:0370:0033

- Network 2:

- default/bridge-net-static-2

- IPv4 address: 10.244.2.122

- IPv6 address: 2001:db8:85a3::8a2e:370:7334

### FortiGate configuration

**To configure a Kubernetes SDN connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** Select *Kubernetes*. **3.** Set *IP* to *172.19.137.22*. **4.** Set *Port* to *Specify*, then enter the port number *6443*. **5.** In the *Secret token* field, enter the token.

For more information, see Private cloud K8s SDN connector using secret token on page 5248 and Obtaining the IP address, port, and secret token in Kubernetes. **6.** Configure the other fields as needed, then click *OK*. **7.** Hover over the connector and ensure that the *Status* is *Up*.

<!-- page 5253 -->

**To create dynamic firewall addresses associated with the SDN connector in the GUI:**

**1.** Go to *Policy & Objects > Addresses*, and on the *Standard* tab, select *Address* then click *Create New*. **2.** Configure the address:

| **Field** | **Value** |
|---|---|
| Name | kuber_multus_cni_address |
| Interface | any |
| Type | Dynamic |
| Sub Type | Fabric Connector Address |
| SDN Connector | kuber_multi_cni |
| Addresses to collect | Private |
| Filter | K8S_PodName=virt-launcher-testvm3-7q5gl |

**3.** Click *OK*. IPv6 dynamic addresses can only be configure in the CLI.

**To ensure that the connector resolves dynamic firewall IP addresses in the GUI:**

**1.** Go to *Policy & Objects > Addresses*. **2.** Hover over the *kuber_multus_cni_address* address and click *View Matched Addresses* in the pop-up. The resolved addresses are shown. They are the same as the IP addresses configured in the Kubernetes cluster.

<!-- page 5254 -->

You can also view the matched addresses by edit the addresses and clicking *View Matched Addresses* in the right side bar.

**To configure a Kubernetes SDN connector in the CLI:**

```
config system sdn-connector
    edit "kuber_multus_cni"
        set type kubernetes
        set verify-certificate disable
        set server "172.19.137.22"
        set server-port 6443
        set secret-token xxxxxx
    next
end
```

Confirm that the connector is up:

```
# diagnose sys sdn status "kuber_multus_cni"
SDN Connector
                                    Type
                                                Status
-------------------------------------------------------------
kuber_multus_cni
                                    kubernetes
                                                Up
```

**To create dynamic firewall addresses associated with the SDN connector in the CLI:**

```
config firewall address
    edit "kuber_multus_cni_address"
        set type dynamic
        set sdn "kuber_multus_cni"
        set filter "K8S_PodName=virt-launcher-testvm3-7q5gl"
    next
end
config firewall address6
    edit "kuber_multus_cni_address6"
        set type dynamic
        set sdn "kuber_multus_cni"
        set filter "K8S_PodName=virt-launcher-testvm3-7q5gl"
    next
end
```

<!-- page 5255 -->
**To ensure that the connector resolves dynamic firewall IP addresses:**

```
# show firewall address "kuber_multus_cni_address"
config firewall address
    edit "kuber_multus_cni_address"
        set uuid 78cff8c2-53a7-51f0-ced2-eec27f839f7b
        set type dynamic
        set sdn "kuber_multus_cni"
        set color 19
        set filter "K8S_PodName=virt-launcher-testvm3-7q5gl"
        config list
            edit "10.244.0.11"
            next
            edit "10.244.1.111"
            next
            edit "10.244.2.122"
            next
        end
    next
end
# show firewall address6 "kuber_multus_cni_address6"
config firewall address6
    edit "kuber_multus_cni_address6"
        set uuid 40f105f0-53ab-51f0-d04d-21cbd699b4d9
        set type dynamic
        set sdn "kuber_multus_cni"
        set filter "K8S_PodName=virt-launcher-testvm3-7q5gl"
        config list
            edit "2001:db8:85a3::8a2e:370:33"
            next
            edit "2001:db8:85a3::8a2e:370:7334"
            next
        end
    next
end
```

## Nuage SDN connector using server credentials

You can use Nuage SDN connectors in dynamic firewall addresses.

The Fortinet SDN Connector for Cisco ACI and Nuage Networks is a standalone connector that connects to SDN controllers within Cisco ACI and Nuage Networks. You must configure a connection to the Fortinet SDN connector in FortiOS to query the dynamic addresses.

<!-- page 5256 -->

**To configure a Nuage connector in the GUI:**

**1.** Create the Nuage SDN connector: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** In the *Private SDN* section, click *Nuage Virtualized Services Platform*. **c.** Configure the settings as needed. **d.** Click *OK*.

**2.** Create the dynamic firewall address for the connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following settings: **i.** For *Type*, select *Dynamic*. **ii.** For *Sub Type*, select *Fabric Connector Address*. **iii.** For *SDN Connector*, select the Nuage connector. **iv.** Configure the remaining settings as needed. **d.** Click *OK*.

<!-- page 5257 -->

**To verify the SDN connector resolves the dynamic firewall IP addresses in the GUI:**

**1.** Go to *Policy & Objects > Addresses*. **2.** In the address table, hover over an address to view which IP addresses it resolves to.

**To configure a Nuage connector in the CLI:**

**1.** Create the SDN connector:

```
config system sdn-connector
    edit "nuage1"
        set type nuage
        set server "172.18.64.27"
        set server-port 5671
        set username "admin"
        set password xxxxxxx
    next
end
```

**2.** Create the dynamic firewall address for the connector:

```
config firewall address
    edit "nuage-address1"
        set type dynamic
        set sdn "nuage1"
        set color 19
        set organization "nuage/L3"
        set subnet-name "Subnet20"
    next
end
```

**To verify the SDN connector resolves the dynamic firewall IP addresses in the CLI:**

```
# diagnose firewall dynamic list
List all dynamic addresses:
nuage1.nuage.nuage/L3.Subnet20.*: ID(196)
        ADDR(192.168.20.92)
        ADDR(192.168.20.240)
```

<!-- page 5258 -->
## Nutanix SDN connector using server credentials

FortiOS automatically updates dynamic addresses for Nutanix using an Nutanix SDN connector, including mapping the following attributes from Nutanix instances to dynamic address groups in FortiOS:

- Cluster name

- Cluster UUID

- Description

- Host name

- Host UUID

- Hypervisor type

- Image name

- Image UUID

- Subnet name

- Subnet UUID

- VM name

- VM UUID

**To configure a Nutanix connector using the GUI:**

**1.** Configure the Nutanix SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Select *Nutanix*. **c.** In the *IP address* field, enter the IP address for your Nutanix environment. **d.** In the *Port* field, enter the desired port. **e.** In the *Username* and *Password* fields, enter the credentials for your Nutanix environment. **f.** Click *OK*. **2.** Create a dynamic firewall address for the configured Nutanix SDN connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** From the *Type* dropdown list, select *Dynamic*. **d.** From the *Sub Type* dropdown list, select *Fabric Connector Address*. **e.** From the *SDN Connector* dropdown list, select the Nutanix connector. **f.** From the *Filter* dropdown list, select the desired filters. **g.** Click *OK*. **3.** Ensure that the Nutanix SDN connector resolves dynamic firewall IP addresses:

<!-- page 5259 -->

**a.** Go to *Policy & Objects > Addresses*. **b.** Hover over the address created in step 2 to see a list of IP addresses for instances that satisfy the filter requirements configured in step 2. In this example, the configured filter is "ClusterName=Fortinet-Lab":

**To configure a Nutanix connector using the CLI:**

**1.** Configure the Nutanix SDN connector:

```
config system sdn-connector
    edit "nutanix_connector"
        set status disable
        set type nutanix
        set server "172.18.33.59"
        set server-port 9440
        set username "admin"
        set password **********
        set update-interval 60
    next
end
```

**2.** Create a dynamic firewall address for the configured Nutanix SDN connector:

```
config firewall address
    edit "nutanix-addr"
        set uuid 382ceafe-8e72-51eb-7300-0807ee907946
        set type dynamic
        set sdn "nutanix_connector"
        set color 2
        set filter "ClusterName=Fortinet-Lab"
    next
end
```

**3.** Ensure that the Nutanix SDN connector resolves dynamic firewall IP addresses:

```
config firewall address
    edit "nutanix-addr"
        set uuid 382ceafe-8e72-51eb-7300-0807ee907946
        set type dynamic
        set sdn "nutanix_connector"
        set color 2
        set filter "ClusterName=Fortinet-Lab"
        config list
            edit "192.168.10.15"
            next
            edit "192.168.10.16"
            next
            edit "192.168.11.15"
            next
            edit "192.168.11.16"
            next
        end
    next
end
```

<!-- page 5260 -->
## OCI SDN connector using certificates

When configuring SDN connector integration with Oracle Cloud Infrastructure (OCI), administrators have the option to use certificate-based authentication instead of using account information to authenticate. This example shows how to use FortiGate's default Fortinet_Factory certificate to authenticate against OCI. Subsequently, after the connection is made, administrators can use addresses dynamically retrieved from OCI on the FortiGate.

**To configure an OCI SDN connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *Public SDN* section, select *Oracle Cloud Infrastructure (OCI)*. **3.** Configure the connector: **a.** *User ID*: Enter the OCID of the OCI user who belongs to the administrator group. See Certificate-based SDN connector requirements. **b.** For the *OCI Certificate* field, you must select a certificate that satisfies OCI key size limits. The minimum size is 2048 bits. Do one of the following: **i.** Select the built-in default certificate called Fortinet_Factory. **ii.** Follow steps 1-2 in Using custom certificates to configure a custom certificate. **4.** Click *OK*. **5.** At this stage, you must register the certificate's fingerprint to the specified OCI user. **a.** Go to the OCI user, then *API Keys > Add Public Key*. **b.** If you previously selected the Fortinet_Factory certificate, do the following: **i.** In FortiOS, go to *System > Certificate*. Select Fortinet_Factory, then click *Download*. **ii.** You now have the Fortinet_Factory.cer file. Create a public key file in PEM format from it, using a freely available tool of your choice such as OpenSSL. **c.** Copy and paste the content of the certificate PEM key file in the *Add Public Key* window in OCI. Click *Add*. **d.** You now see the fingerprint.

<!-- page 5261 -->

You can configure the following for the fingerprint: **i.** *Update Interval*: The default value is 60 seconds. You can change the value to between 1 and 3600 seconds. **ii.** *Status*: Green means that the connector is enabled. You can disable it at any time by toggling the switch. **e.** Click *OK*. **6.** Go to *Policy & Objects > Addresses* and select *Address*. **7.** Click *Create new*. **8.** Configure the address, selecting the OCI connector in the *SDN Connector* field. The following filters are supported: `'vm_name=<vm name>'`: matches VM instance name. `'instance_id=<instance id>'`: matches instance OCID. `'tag.<key>=<value>'`: matches freeform tag key and its value. `'definedtag.<namespace>.<key>=<value>'`: matches a tag namespace, tag key, and its value.

**9.** Click *OK*.

**To configure an OCI SDN connector in the CLI:**

**1.** Configure an SDN connector:

```
config system sdn-connector
    edit "oci1"
        set status enable
        set type oci
        set tenant-id
"ocid1.tenancy.oc1..aaaaaaaaaaa3aaaaaaaaaaaaaaaaa77xxxxxx54bbbbbb4xxxx35xx55xxxx"
        set user-id
"ocid1.user.oc1..aaaaaaaaa2laaaaa3aaaaaaaaaabbbbbbbbbbcccc3ccccccccccxxxxxxxx"
        set compartment-id
"ocid1.compartment.oc1..aaaaaaaaaaaaaaaaaa7bbbbbbbbbbcccccccccc6xxx53xxxx7xxxxxxxxxx"
        set oci-region "us-ashburn-1"
        set oci-region-type commercial
        set oci-cert "cert-sha2"
        set update-interval 30
    next
end
```

<!-- page 5262 -->
**2.** Create a dynamic firewall address for the SDN connector with a supported filter:

```
config firewall address
    edit "oci-address-1"
        set type dynamic
        set sdn "oci1"
        set filter "CompartmentName=DevelopmentEngineering"
    next
end
```

**To confirm that dynamic firewall addresses are resolved by the SDN connector:**

**1.** In the CLI, check that the addresses are listed:

```
config firewall address
    edit "oci-address-1"
        set type dynamic
        set sdn "oci1"
        set filter "CompartmentName=DevelopmentEngineering"
        config list
            edit "10.0.0.11"
            next
            edit "10.0.0.118"
            next
            ...
            next
        end
    next
end
```

**2.** In the GUI, go to *Policy & Objects > Addresses* and hover the cursor over the address name.

<!-- page 5263 -->

## OpenStack SDN connector using node credentials

**To configure OpenStack SDN connector using node credentials:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*, then select *OpenStack (Horizon)*. **3.** Configure the fields as follows: **a.** *Name*: Name the connector as desired. **b.** *IP*: Enter the OpenStack management component's IP address. Generally you can find it in the OpenStack identity.

**c.** *User name*: Enter the specified node's administrator name. **d.** *Password*: Enter the administrator password.

**4.** Click *OK*. The SDN connector is now configured.

<!-- page 5264 -->

**To configure a dynamic firewall address:**

The next step is to create an address that will be used as an address group or single address that acts as the source/destination for firewall policies. The address is based on IP addresses and contains VM instances' IP addresses.

No matter what changes occur to the instances, the SDN connector populates and updates the changes automatically based on the specified filtering condition so that administrators do not need to reconfigure the address content manually. Appropriate firewall policies using the address are applied to instances that are members of the address.

**1.** Go to *Policy & Objects > Address*. Click *Create New*, then select *Address*. **2.** Configure the address as follows: **a.** *Name*: Name the address as desired. **b.** *Type*: Select *Dynamic*. **c.** *Sub Type*: Select *Fabric Connector Address*. **d.** *SDN Connector*: Select *openstack*. **e.** *Filter*: The SDN connector automatically populates and updates only IP addresses belonging to the specified filter that matches the condition. OpenStack Horizon connectors support the following filters: **i.** `id=<instance id>`: This matches a VM instance ID. **ii.** name=<instance name>: This matches a VM instance name. **iii.** `flavor=<instance flavor name>`: This matches an instance flavor name. **iv.** `keypair=<key pair name>`: This matches a key pair name. **v.** `network=<net name>`: This matches a network name. **vi.** `project=<project name>`: This matches a project name. **vii.** `availabilityzone=<zone name>`: This matches an availability zone name. **viii.** `servergroup=<group name>`: This matches a server group name. **ix.** `securitygroup=<security group name>`: This matches a security group name. **x.** `metadata.<key>=<value>`: This matches metadata with its key and value pair. You can set filtering conditions using multiple entries with AND ("&") or OR ("|"). When both AND and OR are specified, AND is interpreted first, then OR. For example, you could enter `flavor=m1.nano&project=admin`. In this case, IP addresses of instances that match both the flavor name and project name are populated. Wildcards (asterisks) are not allowed in values.

<!-- page 5265 -->

In this example, let's use project=admin, assuming the project name is admin.

**3.** Click *OK* after completing all required fields. **4.** Ensure that the address was created.

**5.** After a few minutes, the new address takes effect. Hover your cursor on the address to see a list of IP addresses and instances with the project name "admin".

<!-- page 5266 -->

## SAP SDN connector

The SAP external Fabric connector allows the FortiGate to connect to an SAP instance to synchronize dynamic address objects and ports for SAP workloads. These address objects can be used in firewall policies to grant access control to dynamic SAP workloads.

**To configure an SAP connector in the GUI:**

**1.** Configure the SAP SDN connector: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** In the *Private SDN* section, select *SAP*. **c.** Enter a *Name* (*sap-s4-docker*). **d.** Enter the *IP* for the SAP instance. **e.** Enter the *Username* and *Password*.

**f.** Click *OK*. **2.** Configure a network service associated with the configured SAP SDN connector:

<!-- page 5267 -->

**a.** Go to *Policy & Objects > Internet Service Database*, select the *Network Services* tab, and click *Create* *New*. **b.** Enter a *Name* (*sap-instance1*). **c.** Set *SDN connector* to *sap-s4-docker*. **d.** Select a filter, such as *InstanceNumber=1*. The available filters are for HostName, InstanceNumber, and ServiceName.

**e.** Click *OK*. **3.** Ensure that the SAP SDN connector resolves dynamic network services: **a.** Go to *Policy & Objects > Internet Service Database*, select the *Network Services* tab. **b.** Hover over the *sap-instance1* and click *View Resolved Entries*.

A list of resolved internet services is displayed.

Click *OK* to close the list. **4.** Configure a firewall policy with the resolved dynamic network service as the destination: **a.** Go to *Policy & Objects >Firewall Policy* and click *Create New*. **b.** Set the *Destination* to the *sap-instance1* network service. **c.** Configure the other settings as needed. **d.** Click *OK*.

<!-- page 5268 -->

**To configure an SAP connector in the CLI:**

**1.** Configure the SAP SDN connector:

```
config system sdn-connector
    edit "sap-s4-docker"
        set type sap
        set verify-certificate disable
        set server "20.124.134.109"
        set server-port 50014
        set username "a4hadm"
        set password ************
    next
end
```

**2.** Configure a network service associated with the configured SAP SDN connector (available filters are HostName, InstanceNumber, and ServiceName):

```
config firewall network-service-dynamic
    edit "sap-instance1"
        set sdn "sap-s4-docker"
        set filter "InstanceNumber=1"
    next
end
```

**3.** Ensure that the SAP SDN connector resolves dynamic network services:

```
# diagnose firewall network-service-dynamic list "sap-instance1"
List internet service in kernel(custom):
name=sap-instance1 id=4294770689 reputation=0 (null) singularity=0 flags=0x0 protocol=6
port=8101-8101
addr ip range(1): 172.17.0.2-172.17.0.2
name=sap-instance1 id=4294770689 reputation=0 (null) singularity=0 flags=0x0 protocol=6
port=50114-50114
addr ip range(1): 172.17.0.2-172.17.0.2
name=sap-instance1 id=4294770689 reputation=0 (null) singularity=0 flags=0x0 protocol=6
port=50113-50113
addr ip range(1): 172.17.0.2-172.17.0.2
name=sap-instance1 id=4294770689 reputation=0 (null) singularity=0 flags=0x0 protocol=6
port=3901-3901
addr ip range(1): 172.17.0.2-172.17.0.2
name=sap-instance1 id=4294770689 reputation=0 (null) singularity=0 flags=0x0 protocol=6
port=3601-3601
addr ip range(1): 172.17.0.2-172.17.0.2
name=sap-instance1 id=4294770689 reputation=0 (null) singularity=0 flags=0x0 protocol=6
port=3201-3201
addr ip range(1): 172.17.0.2-172.17.0.2
```

**4.** Configure a firewall policy with the resolved dynamic network service as the destination:

```
config firewall policy
    edit 2
        set name "FGT97-service-dynamic"
        set srcintf "port3"
        set dstintf "port10"
        set action accept
        set srcaddr "all"
        set internet-service enable
        set network-service-dynamic "sap-instance1"
        set schedule "always"
        set nat enable
    next
end
```

<!-- page 5269 -->
## VMware ESXi SDN connector using server credentials

Dynamic addresses for VMware ESXi and vCenter servers can be automatically updated by using a VMware ESXi SDN connector, including mapping the following attributes from VMware ESXi and vCenter objects to dynamic address groups in FortiOS:

- vmid

- host

- name

- uuid

- vmuuid

- vmnetwork

- guestid

- guestname

- annotation

- datacenter

- tag

**To configure VMware ESXi SDN connector using the GUI:**

**1.** Configure the VMware ESXi SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*, and select *VMware ESXi*. **c.** Configure as shown, substituting the server IP address, username, and password for your deployment. The update interval is in seconds. The password cannot contain single or double quotes.

<!-- page 5270 -->

**2.** Create a dynamic firewall address for the configured VMware ESXi SDN connector: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the address as shown, selecting the desired filter in the *Filter* dropdown list. In this example, the VMware ESXi fabric connector will automatically populate and update IP addresses only for instances that belong to VLAN80:

**3.** Ensure that the VMware ESXi SDN connector resolves dynamic firewall IP addresses: **a.** Go to *Policy & Objects > Addresses*. **b.** Hover over the address created in step 2 to see a list of IP addresses for instances that belong to VLAN80 as configured in step 2.

**To configure VMware ESXi SDN connector using CLI commands:**

**1.** Configure the VMware ESXi SDN connector:

```
config system sdn-connector
    edit "vmware1"
        set type vmware
        set server "172.17.48.222"
        set username "example_username"
        set password xxxxx
        set update-interval 30
    next
end
```

**2.** Create a dynamic firewall address for the configured VMware ESXi SDN connector with the supported VMware ESXi filter. In this example, the VMware ESXi SDN connector will automatically populate and update

<!-- page 5271 -->

IP addresses only for instances that belong to the specified VLAN:

```
config firewall address
    edit "vmware-network"
        set type dynamic
        set sdn "vmware1"
        set filter "vmnetwork=VLAN80"
    next
end
```

**3.** Confirm that the VMware ESXi SDN connector resolves dynamic firewall IP addresses using the configured filter:

```
config firewall address
    edit "vmware-network"
        set type dynamic
        set sdn "vmware1"
        set filter "vmnetwork=VLAN80"
        config list
            edit "192.168.8.240"
            next
        end
    next
end
```

## VMware NSX-T Manager SDN connector using NSX-T Manager credentials

This feature provides SDN connector configuration for VMware NSX-T manager. You can import specific groups, or all groups from the NSX-T Manager.

**To configure SDN connector for NSX-T Manager in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *Private SDN* section, click *VMware NSX*.

<!-- page 5272 -->

**3.** Configure the settings and click *OK*.

**To configure SDN connector for NSX-T Manager in the CLI:**

```
config system sdn-connector
    edit "nsx_t24"
        set type nsx
        set server "172.18.64.205"
        set username "admin"
        set password xxxxxx
    next
end
```

**To import a specific group from the NSX-T Manager:**

```
# execute nsx group import nsx_t24 root csf_ns_group
[1] 336914ba-0660-4840-b0f1-9320f5c5ca5e csf_ns_group:
  Name:csf_ns_group
  Address:1.1.1.0
  Address:1.1.1.1
  Address:172.16.10.104
  Address:172.16.20.104
  Address:172.16.30.104
  Address:2.2.2.0
  Address:2.2.2.2
  Address:4.4.4.0
  Address:5.5.5.0
  Address:6.6.6.6
  Address:7.7.7.7
```

**To import all groups from NSX-T Manager:**

```
# execute nsx group import nsx_t24 root
[1] 663a7686-b9a3-4659-b06f-b45c908349a0 ServiceInsertion_NSGroup:
  Name:ServiceInsertion_NSGroup
  Address:10.0.0.2
[2] 336914ba-0660-4840-b0f1-9320f5c5ca5e csf_ns_group:
  Name:csf_ns_group
  Address:1.1.1.0
  Address:1.1.1.1
  Address:172.16.10.104
  Address:172.16.20.104
  Address:172.16.30.104
  Address:2.2.2.0
  Address:2.2.2.2
  Address:4.4.4.0
  Address:5.5.5.0
  Address:6.6.6.6
  Address:7.7.7.7
[3] c462ec4d-d526-4ceb-aeb5-3f168cecd89d charlie_test:
  Name:charlie_test
  Address:1.1.1.1
  Address:2.2.2.2
  Address:6.6.6.6
  Address:7.7.7.7
[4] ff4dcb08-53cf-46bd-bef4-f7aeda9c0ad9 fgt:
  Name:fgt
  Address:172.16.10.101
  Address:172.16.10.102
  Address:172.16.20.102
  Address:172.16.30.103
[5] 3dd7df0d-2baa-44e0-b88f-bd21a92eb2e5 yongyu_test:
  Name:yongyu_test
  Address:1.1.1.0
  Address:2.2.2.0
  Address:4.4.4.0
  Address:5.5.5.0
```

<!-- page 5274 -->
**To view the dynamic firewall IP addresses that are resolved by the SDN connector in the GUI:**

**1.** Go to *Policy & Objects > Addresses* to view the IP addresses resolved by an SDN connector.

**To view the dynamic firewall IP addresses that are resolved by the SDN connector in the CLI:**

```
# show firewall address csf_ns_group
config firewall address
    edit "csf_ns_group"
        set uuid ee4a2696-bacd-51e9-f828-59457565b880
        set type dynamic
        set sdn "nsx_t24"
        set obj-id "336914ba-0660-4840-b0f1-9320f5c5ca5e"
        config list
            edit "1.1.1.0"
            next
            edit "1.1.1.1"
            next
            edit "172.16.10.104"
            next
            edit "172.16.20.104"
            next
            edit "172.16.30.104"
            next
            edit "2.2.2.0"
            next
            edit "2.2.2.2"
            next
            edit "4.4.4.0"
            next
            edit "5.5.5.0"
            next
            edit "6.6.6.6"
            next
            edit "7.7.7.7"
            next
        end
    next
end
```

<!-- page 5275 -->
## Multiple concurrent SDN connectors

This guide shows how to configure SDN connectors and resolve dynamic firewall addresses through the configured SDN connector in FortiOS.

FortiOS supports multiple SDN connectors including public connectors (AWS, Azure, GCP, OCI, AliCloud) and private connectors (Kubernetes, VMware ESXi, VMware NSX, OpenStack, Cisco ACI, Nuage). FortiOS also supports multiple instances for each type of SDN connector.

This guide uses an Azure SDN connector as an example. The configuration procedure for all supported SDN connectors is the same. In the following topology, the FortiGate accesses the Azure public cloud through the Internet:

This process consists of the following:

**1.** Configure the interface. **2.** Configure a static route to connect to the Internet. **3.** Configure two Azure SDN connectors with different client IDs. **4.** Check the configured SDN connectors. **5.** Create two firewall addresses. **6.** Check the resolved firewall addresses after the update interval. **7.** Run diagnose commands.

**To configure the interface:**

**1.** In FortiOS, go to *Network > Interfaces*. **2.** Edit port1: **a.** From the *Role* dropdown list, select *WAN*. **b.** In the *IP/Network Mask* field, enter 10.6.30.4/255.255.255.0 for the interface connected to the Internet.

**To configure a static route to connect to the Internet:**

**1.** Go to *Network > Static Routes*. Click *Create New*. **2.** In the *Destination* field, enter 0.0.0.0/0.0.0.0. **3.** From the *Interface* dropdown list, select *port1*. **4.** In the *Gateway Address* field, enter 10.60.30.254.

<!-- page 5276 -->

**To configure two Azure SDN connectors with different client IDs:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*. Configure the first SDN connector: **a.** Select *Microsoft Azure*. **b.** In the *Name* field, enter azure1. **c.** In the *Status* field, select *Enabled*. **d.** From the *Server* region dropdown list, select *Global*. **e.** In the *Directory ID* field, enter the directory ID. In this example, it is 942b80cd-1b14-42a1-8dcf-4b21dece61ba. **f.** In the *Application ID* field, enter the application ID. In this example, it is 14dbd5c5-307e-4ea4-8133-68738141feb1. **g.** In the *Client secret* field, enter the client secret. **h.** Leave the *Resource path* disabled. **i.** Click *OK*.

**3.** Click *Create New*. Configure the second SDN connector: **a.** Select *Microsoft Azure*. **b.** In the *Name* field, enter azure2. **c.** In the *Status* field, select *Enabled*. **d.** From the *Server* region dropdown list, select *Global*. **e.** In the *Directory ID* field, enter the directory ID. In this example, it is 942b80cd-1b14-42a1-8dcf-4b21dece61ba. **f.** In the *Application ID* field, enter the application ID. In this example, it is 3baf0a6c-44ff-4f94-b292-07f7a2c36be6. **g.** In the *Client secret* field, enter the client secret.

<!-- page 5277 -->

**h.** Leave the *Resource path* disabled. **i.** Click *OK*.

**To check the configured SDN connectors:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click the *Refresh* icon in the upper right corner of each configured SDN connector. A green up arrow appears in the lower right corner, meaning that both SDN connectors are connected to the Azure cloud using different client IDs.

**To create two firewall addresses:**

This process creates two SDN connector firewall addresses to associate with the configured SDN connectors.

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. Configure the first SDN connector firewall address: **a.** In the *Name* field, enter azure-address-1. **b.** From the *Type* dropdown list, select *Dynamic*. **c.** From the *Sub Type* dropdown list, select *Fabric Connector address*. **d.** From the *SDN Connector* dropdown list, select *azure1*. **e.** For *SDN address type*, select *Private*. **f.** From the *Filter* dropdown list, select the desired filter. **g.** For *Interface*, select *any*.

<!-- page 5278 -->

**h.** Click *OK*.

**3.** Click *Create new*. Configure the second SDN connector firewall address: **a.** In the *Name* field, enter azure-address-1. **b.** From the *Type* dropdown list, select *Dynamic*. **c.** From the *Sub Type* dropdown list, select *Fabric Connector address*. **d.** From the *SDN Connector* dropdown list, select *azure2*. **e.** For *SDN address type*, select *Private*. **f.** From the *Filter* dropdown list, select the desired filter. **g.** For *Interface*, select *any*. **h.** Click *OK*.

**To check the resolved firewall addresses after the update interval:**

By default, the update interval is 60 seconds.

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Hover over the created addresses. The firewall address that the configured SDN connectors resolved display.

**To run diagnose commands:**

Run the `show sdn connector status` command. Both SDN connectors should appear with a status of `connected`.

Run the `diagnose debug application azd -1` command. The output should look like the following:

```
Level2-downstream-D # diagnose debug application azd -1
...
azd sdn connector azure1 start updating IP addresses
azd checking firewall address object azure-address-1, vd 0
IP address change, new list:
10.18.0.4
...
```

To restart the Azure SDN connector daemon, run the `diagnose test application azd 99` command.

<!-- page 5279 -->

## Filter lookup in SDN connectors

When configuring dynamic address mappings for filters in SDN connectors for Azure, GCP, OpenStack, Kubernetes, and AliCloud, FortiGate can query the filters automatically.

**To use the filter lookup:**

**1.** Navigate to *Policy & Objects > Addresses*. **2.** Create or edit an SDN connector type dynamic IP address. Supported SDN connector types include: AWS, Azure, GCP, OpenStack, Kubernetes, and AliCloud. The example below is for an Azure SDN connector. **3.** In the address *Filter* field, you can perform the following actions:

- List all available filters.

- Search the available filters.

<!-- page 5280 -->

- Create custom filters.

<!-- page 5281 -->

- Set filter logic [and|or].

## Support for wildcard SDN connectors in filter configurations

Wildcards are supported for SDN connectors when configuring dynamic address filters.

The following SDN connector types are currently supported:

- AWS

- Azure

- Google Cloud Platform

- Kubernetes

- OpenStack

- Oracle Cloud Infrastructure

- VMware ESXi

**To configure a dynamic address filter for AWS in the GUI:**

**1.** Create the SDN connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*. **c.** In the *Public SDN* section, click *Amazon Web Services (AWS)*. **d.** Configure the settings as needed. **e.** Click *OK*. **2.** Create the dynamic firewall address: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Enter a name for the address, then configure the following settings:

<!-- page 5282 -->

- Set *Type* to *Dynamic*.

- Set *Sub Type* to *Fabric Connector Address*.

- Set *SDN Connector* to *aws1*.

- Set *SDN address type* to *Private*.

- For *Filter*, click *Create*, enter `Tag.Name=aws*`, the click *OK*.

**d.** Click *OK*. **3.** In the address table, hover over the address to view what IPs it resolves to.

**4.** In AWS, verify to confirm the IP addresses match.

**To configure a dynamic address filter for AWS in the CLI:**

**1.** Configure the SDN connector:

```
config firewall address
    edit "aws-address-1"
        set type dynamic
        set sdn "aws1"
        set filter "Tag.Name=aws*"
        set sdn-addr-type public
    next
end
```

**2.** Create the dynamic firewall address and verify where the IP addresses resolve to:

<!-- page 5283 -->

```
config firewall address
    edit "aws-address-1"
        set type dynamic
        set sdn "aws1"
        set filter "Tag.Name=aws*"
        set sdn-addr-type public
        config list
            edit "18.234.167.123"
            next
            edit "3.81.41.167"
            next
            edit "52.87.157.127"
            next
        end
    next
end
```

**3.** In AWS, verify that the IP addresses match.
