---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Fabric View"
title: "Cloud Orchestration"
pages: [860, 866]
---

# Cloud Orchestration

<!-- page 860 -->

FortiManager supports the ability to orchestrate the deployment of FortiGate autoscaling groups (ASG) on Amazon Web Services (AWS). This allows administrators to use FortiManager as a single-pane to deploy all resources required to implement FortiGate ASG in the public cloud.

You can deploy cloud orchestration on FortiManager for the following deployment types:

- FortiGate ASG on AWS for existing virtual private clouds.

- FortiGate ASG on AWS for new virtual private clouds.

- FortiGate ASG on AWS for new virtual private clouds with a transit gateway (TGW).

<!-- page 861 -->

**To deploy cloud orchestration with FortiManager:**

**1.** Configure a cloud connector to connect to the AWS server. See Creating cloud connectors on page 861. **2.** Configure a cloud deployment template to configure the VPC and FortiGate ASG settings. See Creating cloud deployment templates on page 862. **3.** Create a new cloud orchestration and deploy it to the public cloud. See Deploying cloud orchestration on page 864.

Once created, cloud connectors, deployment templates, and cloud orchestrations can be cloned, edited and deleted.

## Creating cloud connectors

In order to use cloud orchestration with FortiManager, you must first configure a corresponding cloud orchestration connector to connect to the AWS server. After the cloud connector is created, you can select it from within a cloud orchestration configuration.

**To create a cloud orchestration AWS connector:**

**1.** Go to *Fabric View > Cloud Orchestration > Cloud Connectors*. **2.** Click *Create New*. The *Create New Cloud Orchestration AWS Connector* dialog opens.

**3.** Configure the connector settings:

| **Name** | Enter a name for the cloud orchestration connector. |
|---|---|
| **Use Metadata IAM** | When this setting is enabled, FortiManager will use the IAM information provided in metadata to access the cloud service, and you do not need to provide the *Access Key ID* or *Secret Access Key* for the cloud service. This setting is disabled by default. |
| **Access Key ID** | Enter your access key ID created from the AWS IAM console. |
| **Secret Access Key** | Enter your secret access key created from the AWS IAM console. |

<!-- page 862 -->

**4.** Click *OK* to save your configuration.

## Creating cloud deployment templates

Cloud orchestration uses cloud deployment templates to specify the VPC and FortiGate ASG settings.

You can configure the following types of cloud deployment templates:

- AWS Autoscale Existing VPC Template.

- AWS Autoscale New VPC Template.

- AWS Autoscale TGW New VPC Template.

You can view a tooltip with information about each configurable setting in the GUI.

**To create a cloud deployment template:**

**1.** Go to *Fabric View > Cloud Orchestration > Cloud Deployment Templates*. **2.** Click *Create New* and select a cloud deployment template. Settings vary depending on the template selected. You can configure the following types of templates:

- *AWS Autoscale Existing VPC Template.*

<!-- page 863 -->

- *AWS Autoscale New VPC Template.*

- *AWS Autoscale TGW New VPC Template.*

**3.** Enter a name for the template. **4.** Configure the settings for your AWS VPC. **5.** Configure the settings for your FortiGate ASG including the PAYG and/or BYOL pool size. **6.** Optionally, provide an *Autoscale Notification Subscriber Email* to receive autoscale notifications. If provided, an email will be sent to the address to confirm the subscription. **7.** Optionally, open the *Advanced Options* menu to see additional options including FortiAnalyzer integration options and advanced FortiGate ASG options.

- When *FortiAnalyzer Integration Options* are enabled, cloud orchestrations using the template will deploy a FortiAnalyzer-VM on AWS in addition to the FortiGate ASG.

<!-- page 864 -->

**8.** Click *OK* to save the template.

**Upload BYOL licenses to the AWS bucket:**

When configuring a cloud deployment template which includes any BYOL VMs, you must manually upload your BYOL license file(s) to AWS in the following location before deploying the cloud orchestration: *<S3Bucket>/assets/license-files/fortigate/* where *<S3Bucket>* is the default bucket created in each region, or the bucket specified in the Cloud Orchestration Template under *Advanced Options > Misc > S3 Bucket Name*.

## Deploying cloud orchestration

Once you have configured a cloud connector to access the public cloud server and a deployment template to configure the deployment settings, you can create a cloud orchestration. Once the orchestration profile is created, you can deploy the cloud orchestration to the AWS public cloud to automatically create the FortiGate ASG and optional FortiAnalyzer-VM.

**To configure cloud orchestration:**

**1.** Go to *Fabric View > Cloud Orchestration*. **2.** Click *Create New* to create a new cloud orchestration.

**3.** Enter the following information:

| **Name** | Enter a name for the cloud orchestration. |
|---|---|
| **Type** | Select the cloud orchestration type. |
| **Description** | Optionally, enter a description. |
| **Region Name** | Select a region to deploy the cloud orchestration. |
| **Connector** | Choose a previously configured Cloud Orchestration Connector or click the plus icon to configure a new connector. |
| **Deployment** **Template** | Choose a previously configured Deployment Template or click the plus icon to configure a new template. |

<!-- page 865 -->

**4.** Click *OK* to save the cloud orchestration. The cloud orchestration appears in the table with a *Status* of *New*.

**To deploy cloud orchestration:**

**1.** In *Cloud Orchestration*, right-click on a cloud orchestration and click *Deploy to Cloud*.

**2.** On AWS, you can see the CloudFormation status as in progress.

**3.** Once the CloudFormation process is complete, you can see the cloud orchestration *Status* as *Deployed* on FortiManager.

**To undeploy and delete a cloud orchestration from Cloud:**

**1.** In *Cloud Orchestration*, right-click on a cloud orchestration and click *Undeploy/Delete from Cloud*. The cloud orchestration is undeployed in AWS CloudFormation.

**The query the status from the cloud:**

**1.** In *Cloud Orchestration*, right-click on a cloud orchestration and click *Query Status from Cloud*. The *Getting Status Information from Cloud* window opens. **2.** The Status of the selected cloud orchestration is updated.

<!-- page 866 -->
