---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "Configuration and management"
pages: [107, 122]
---

# Configuration and management

<!-- page 107 -->

FortiOS can be managed through the graphical user interface (GUI) or the Command Line Interface (CLI) as well as other tools.

| **For** | **Use** |
|---|---|
| Direct or individual configuration | FortiOS GUI and CLI: see Using the GUI on page 56 and Using the CLI on page 80. |
| **For** | **Use** |
|  | FortiExplorer Go: see FortiExplorer Go on page 108. |
| Mass provisioning, management, and orchestration | FortiManager and FortiGate Cloud: see the FortiManager page and the FortiGate Cloud page on the Fortinet Document Library. |
| Automation | REST API accessible through Fortinet KYC Network: see Accessing Fortinet KYC Network on page 114 and REST API administrator on page 4174. Automation tools, such as Terraform and Ansible: see Terraform: FortiOS as a provider on page 117. |
| Other tools and FortiConverter | The FortiConverter service helps you migrate a configuration from one FortiGate to another FortiGate, or from a third-party firewall to a FortiGate: see Migrating a configuration with FortiConverter on page 108. |

<!-- page 108 -->

## FortiExplorer Go

FortiExplorer Go is a free mobile application that provisions and deploys BLE capable FortiGates with the BLE Autodiscovery feature. You can also use FortiExplorer Go to remotely manage FortiGates registered to your FortiCare account and deployed in FortiGate Cloud.

For more information, refer to the FortiExplorer Go User Guide for your respective device OS.

## Migrating a configuration with FortiConverter

A configuration can be migrated from an older FortiGate device to a new FortiGate device directly from the FortiGate GUI, without having to access the FortiConverter portal.

Both the source and target FortiGates must be registered under the same FortiCare account and have internet connectivity to reach the FortiConverter server. The target FortiGate must also have a valid FortiConverter license.

In this example, FortiGate A (FGTA) is replacing FortiGate B (FGTB). The configuration is migrated using FortiConverter, but without accessing the FortiConverter portal.

**To migrate the configuration from FGTB to FGTA in the GUI:**

**1.** On FGTB, go to *System > Settings > Device*, enable *Allow FortiConverter to obtain config file once*, then click *Apply*.

<!-- page 109 -->

**2.** Log in to FGTA and on the GUI startup menu click *Begin* to start *Migrate Config with FortiConverter*.

**3.** Click *Convert* to start the conversion process. If the device does not have a FortiConverter license, a warning will be shown and the *Convert* button will be unclickable. The license status is shown in the GUI on the *System > FortiGuard* page in the *License* *Information* table.

You can toggle the *Don't show again* option and click *Later* to turn off reminders about the migration process. **4.** Enter the user contact information, then click *Save and continue*.

The FortiConverter ticket is created.

<!-- page 110 -->

**5.** The source configuration can be uploaded from a file, or from another FortiGate. In this example, the configuration is uploaded from FGTB.

- To upload from a file, set *Source config* to *Upload* then click *Browse* to locate the file.

- To import from FGTB, set *Source config* to *Import from source FortiGate* then select the FGTB. *Allow* *FortiConverter to obtain config file once* must be enabled in *System > Settings > Device* on FGTB.

**6.** Click *Save and continue*, then wait for the FGTB configuration file to be uploaded to FortiConverter and processed. After the configuration is uploaded, the *Allow FortiConverter to obtain config file once* is automatically disabled on FGTB.

<!-- page 111 -->

**7.** Define the interface mapping between the source and target configuration, then click *Save and continue*. The target interfaces are prepopulated.

**8.** Optionally, configure management access on the target FortiGate (FGTA), then click *Save and continue*.

<!-- page 112 -->

**9.** Enter conversion notes in the *Comments* field, then click *Save and continue*.

**10.** Review the content, then click *Submit*.

<!-- page 113 -->

The conversion request is sent, an email is sent to confirm that the conversion process has started in FortiConverter, and the ticket status is shown. The estimated conversion time is one business day.

**11.** Click *Done*. When the conversion process completes, you will receive an email and a notifications in the FortiGate GUI. **12.** In the GUI, click your administrator name and select *Configurations> FortiConverter*. The migrated configuration is shown for review, and can be downloaded.

<!-- page 114 -->

**13.** Click *Apply migrated config* to apply the converted configuration to the FortiGate. This will cause the FortiGate to reboot. The existing configuration will be backed up before the converted configuration is applied. **14.** To manually load to configuration file: **a.** Click your administrator name and select *Configuration > Restore*.

**b.** Upload the converted configuration file, then click *OK*. This will cause the FortiGate to reboot.

**To see the visibility status of the FortiConverter wizard:**

```
diagnose sys forticonverter get-prompt-visibility
```

**To set the visibility status of the FortiConverter wizard:**

```
diagnose sys forticonverter set-prompt-visibility {visible | hidden}
```

## Accessing Fortinet KYC Network

The Fortinet Know Your Customer Network (FKYC) is a subscription-based community that helps administrators enhance and increase the effectiveness of Fortinet products. Administrators can access the FortiAPI forum in FKYC to help create applications that interact with Fortinet products, such as custom web portals, automated deployment and provisioning systems, and scripted tasks. FKYC makes it easy for administrators and Fortinet professionals to interact, share sample code, and upload their own tools. The FortiOS REST API documentation is available within the FortiAPI forum.

<!-- page 115 -->

All FKYC users must be sponsored by two Fortinet employees. The sponsors must be able to confirm the user’s identity and need for access. Approvals from both sponsors are required before access is granted to new users. The sponsors' email addresses are required to create a new FKYC account.

Basic and licensed access options are available. Refer to the Fortinet KYC Network data sheet for more information.

**To create an FKYC account:**

**1.** Obtain sponsorship from two Fortinet employees. **2.** Go to the Fortinet KYC Network website, https://fndn.fortinet.net/. The log in page appears.

**3.** Click *Create a new account*. The *Sign Up* page appears. **4.** Enter the information in the form fields and agree to the *Terms of Use*.

<!-- page 116 -->

**5.** Click *Create my Account*.

<!-- page 117 -->

New accounts are reviewed and approved by an FKYC administrator. After both sponsors approve the request, an FKYC administrator reviews the request and approves account access in around one business day if all requirements are met.

## Terraform: FortiOS as a provider

Fortinet's Terraform support provides customers with more ways to efficiently deploy, manage, and automate security across physical FortiGate appliances and virtual environments. You can use Terraform to automate various IT infrastructure needs, thereby diminishing mistakes from repetitive manual configurations.

For example, if Fortinet is releasing a new FortiOS version, your organization may require you to test a new functionality to determine how it may impact the environment before globally deploying the new version. In this case, the ability to rapidly stand up environments and test these functions prior to production environment integration provides a resource-efficient and fault-tolerant approach.

The following example demonstrates how to use the Terraform FortiOS provider to perform simple configuration changes on a FortiGate unit. It requires the following:

- FortiOS 6.0 or later

- FortiOS Provider: This example uses terraform-provider-fortios 1.0.0.

- Terraform: This example uses Terraform 0.11.14.

- REST API administrator created on the FortiGate with the API key

For more information, see the Terraform FortiOS Provider at https://www.terraform.io/docs/providers/fortios/index.html.

**To create a REST API administrator:**

**1.** On the FortiGate, go to *System > Administrators* and click *Create New > REST API Admin*. **2.** Enter the *Username* and, optionally, enter *Comments*. **3.** Select an *Administrator Profile*. **4.** We recommend that you create a new profile with minimal privileges for this terraform script: **a.** In the *Administrator Profile* drop down click *Create New*. **b.** Enter a name for the profile. **c.** Configure the *Access Permissions*:

- *None*: The REST API is not permitted access to the resource.

- *Read*: The REST API can send read requests (`HTTP GET`) to the resource.

- *Read/Write*: The REST API can send read and write requests (`HTTP GET`/`POST`/`PUT`/`DELETE`) to the resource. **d.** Click *OK*. **5.** Enter *Trusted Hosts* to specify the devices that are allowed to access this FortiGate. **6.** Click *OK*. An API key is displayed. This key is only shown once, so you must copy and store it securely.

<!-- page 118 -->

**To configure FortiGate with Terraform Provider module support:**

**1.** Download the terraform-provider-fortios file to a directory on the management computer. **2.** Create a new file with the .tf extension for configuring your FortiGate:

```
root@mail:/home/terraform# ls
terraform-provider-fortios_v1.0.0_x4
                                      test.tf
```

**3.** Edit the test.tf Terraform configuration file: In this example, the FortiGate's IP address is 10.6.30.5, and the API user token is 17b********************63ck. Your provider information must also be changed.

```
# Configure the FortiOS Provider
provider "fortios" {
hostname = "10.6.30.5"
token = "17b********************63ck"
}
```

**4.** Create the resources for configuring your DNS object and adding a static route:

```
resource "fortios_system_setting_dns" "test1" {
primary = "172.16.95.16"
secondary = "8.8.8.8"
}
resource "fortios_networking_route_static" "test1" {
dst = "110.2.2.122/32"
gateway = "2.2.2.2"
blackhole = "disable"
distance = "22"
weight = "3"
priority = "3"
device = "port2"
comment = "Terraform test"
}
```

**5.** Save your Terraform configuration file. **6.** In the terminal, enter `terraform init` to initialize the working directory. It reads the provider if the name follows the convention `terraform-provider-[name]`:

```
root@mail:/home/terraform# terraform init
Initializing the backend...
Terraform has been successfully initialized!
You may now begin working with Terraform. Try running "terraform plan" to see
any changes that are required for your infrastructure. All Terraform commands
should now work.
If you ever set or change modules or backend configuration for Terraform,
rerun this command to reinitialize your working directory. If you forget, other
commands will detect it and remind you to do so if necessary.
```

**7.** Run `terraform -v` to verify the version of loaded provider module:

<!-- page 119 -->

```
root@mail:/home/terraform# terraform -v
Terraform v0. 11.14
+ provider.fortios v1.0.0
```

**8.** Enter `terraform plan` to parse the configuration file and read from the FortiGate configuration to see what Terraform changes: This example create a static route and updates the DNS address. You can see that Terraform reads the DNS addresses from the FortiGate and then lists them.

```
root@mail:/home/terraform# terraform plan
Refreshing Terraform state in-memory prior to plan...
The refreshed state will be used to calculate this plan, but will not be
persisted to local or remote state storage.
fortios_networking_route_static.test1: Refreshing state... (ID: 2)
fortios_system_setting_dns.test1: Refreshing state... (ID: 96.45.45.45)
------------------------------------------------------------------------
An execution plan has been generated and is shown below.
Resource actions are indicated with the following symbols:
+ create
~ update in-place
Terraform will perform the following actions:
+ fortios_networking_route_static.test1
id: <computed>
blackhole: "disable"
comment: "Terraform test"
device: "port2"
distance: "22"
dst: "110.2.2.122/32"
gateway: "2.2.2.2"
priority: "3"
weight: "3"
~ fortios_system_setting_dns.test1
primary: "96.45.45.45" => "172.16.95.16"
secondary: "208.91.112.22" => "8.8.8.8"
Plan: 1 to add, 1 to change, 0 to destroy.
------------------------------------------------------------------------
Note: You didn't specify an "-out" parameter to save this plan, so Terraform
can't guarantee that exactly these actions will be performed if
"terraform apply" is subsequently run.
```

If you are running terraform-provider-fortios 1.1.0, you may see the following error:

```
Error: Error getting CA Bundle, CA Bundle should be set when insecure is false.
```

In this case, add the following line to the FortiOS provider configuration in the test.tf file:

```
insecure = "true"
```

**9.** Enter `terraform apply` to continue the configuration:

<!-- page 120 -->

```
root@mail:/home/terraform# terraform apply
fortios_system_setting_dns.test1: Refreshing state... (ID: 96.45.45.45)
fortios_networking_route_static.test1: Refreshing state... (ID: 2)
An execution plan has been generated and is shown below.
Resource actions are indicated with the following symbols:
+ create
~ update in-place
Terraform will perform the following actions:
+ fortios_networking_route_static.test1
id: <computed>
blackhole: "disable"
comment: "Terraform test"
device: "port2"
distance: "22"
dst: "110.2.2.122/32"
gateway: "2.2.2.2"
priority: "3"
weight: "3"
~ fortios_system_setting_dns.test1
primary: "96.45.45.45" => "172.16.95.16"
secondary: "208.91.112.22" => "8.8.8.8"
Plan: 1 to add, 1 to change, 0 to destroy.
Do you want to perform these actions?
Terraform will perform the actions described above.
Only 'yes' will be accepted to approve.
Enter a value: yes
fortios_networking_route_static.test1: Creating...
blackhole: "" => "disable"
comment: "" => "Terraform test"
device: "" => "port2"
distance: "" => "22"
dst: "" => "110.2.2.122/32"
gateway: "" => "2.2.2.2"
priority: "" => "3"
weight: "" => "3"
fortios_system_setting_dns.test1: Modifying... (ID: 96.45.45.45)
primary: "96.45.45.45" => "172.16.95.16"
secondary: "208.91.112.22" => "8.8.8.8"
fortios_networking_route_static.test1: Creation complete after 0s (ID: 2)
fortios_system_setting_dns.test1: Modifications complete after 0s (ID: 172.16.95.16)
Apply complete! Resources: 1 added, 1 changed, 0 destroyed.
```

The FortiGate is now configured according to the configuration file. **10.** To change or delete something in the future, edit the configuration file and then apply it again. In supported cases, it deletes, adds, or updates new entries as configured. For instance, in this example you can remove the static route and revert the DNS address to its original configuration by changing the .tf file: **a.** Edit the configuration file:

```
# Configure the FortiOS Provider
provider "fortios" {
hostname = "10.6.30.5"
token = "17b********************63ck"
}
resource "fortios_system_setting_dns" "test1" {
primary = "96.45.45.45"
secondary = "208.91.112.22"
}
#resource "fortios_networking_route_static" "test1" {
# dst = "110.2.2.122/32"
# gateway = "2.2.2.2"
# blackhole = "disable"
# distance = "22"
# weight = "3"
# priority = "3"
# device = "port2"
# comment = "Terraform test"
#}
```

<!-- page 121 -->
**b.** Entering `terraform apply` deletes the static route that is commented out of the configuration file, and reverts the DNS address to the old address:

```
root@mail:/home/terraform# terraform apply
fortios_system_setting_dns.test1: Refreshing state... (ID: 172.16.95.16)
fortios_networking_route_static.test1: Refreshing state... (ID: 2)
An execution plan has been generated and is shown below.
Resource actions are indicated with the following symbols:
~ update in-place
- destroy
Terraform will perform the following actions:
- fortios_networking_route_static.test1
~ fortios_system_setting_dns.test1
primary: "172.16.95.16" => "96.45.45.45"
secondary: "8.8.8.8" => "208.91.112.22"
Plan: 0 to add, 1 to change, 1 to destroy.
Do you want to perform these actions?
Terraform will perform the actions described above.
Only 'yes' will be accepted to approve.
Enter a value: yes
fortios_networking_route_static.test1: Destroying... (ID: 2)
fortios_system_setting_dns.test1: Modifying... (ID: 172.16.95.16)
primary: "172.16.95.16" => "96.45.45.45"
secondary: "8.8.8.8" => "208.91.112.22"
fortios_networking_route_static.test1: Destruction complete after 0s
fortios_system_setting_dns.test1: Modifications complete after 0s (ID: 96.45.45.45)
Apply complete! Resources: 0 added, 1 changed, 1 destroyed.
```

### Troubleshooting

Use the HTTPS daemon debug to begin troubleshooting why a configuration was not accepted:

```
# diagnose debug enable
# diagnose debug application httpsd -1
```

<!-- page 122 -->
The REST API 403 error means that your administrator profile does not have sufficient permissions. The REST API 401 error means that you do not have the correct token or trusted host.
