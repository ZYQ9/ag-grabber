---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "System Settings"
title: "Fabric Management"
pages: [534, 536]
---

# Fabric Management

<!-- page 534 -->

In *System Settings > Fabric Management*, you can create and manage a FortiAnalyzer Fabric and storage connectors.

Use the FortiAnalyzer Fabric tab to create or join a FortiAnalyzer Fabric. For more information, see the FortiAnalyzer Fabric Deployment Guide.

Use the *Fabric Connectors* tab to create storage connectors.

## Storage connectors

You can use the *Fabric Connectors* tab to create the following types of storage connectors:

- Amazon S3

- Azure Blob Container

- Google Cloud Storage

<!-- page 535 -->

### Creating or editing storage connectors

You can create storage connectors for Amazon S3, Azure Blob, and Google Cloud. Once you have created a storage connector, you can upload FortiAnalyzer logs to cloud storage. You must also import the CA certificate from the cloud service provider. See Upload logs to cloud storage on page 572

**To create a storage connector:**

**1.** Go to *Fabric View > Fabric Connectors*, and click *Create New*. **2.** Under *Storage*, click *Amazon S3*, *Azure Blob*, or *Google*, and click *Next*. **3.** Configure the following options, and click *OK*.

| **Property** | **Description** |
|---|---|
| **Name** | Type a name for the fabric connector. |
| **Description** | (Optional) Add a description for the fabric connector. |
| **Title** | Type a title for the fabric connector. |
| **Status** | Toggle *On* to enable the fabric connector. Toggle *Off* to disable the fabric connector. |

| **Amazon S3** | Provider | Type AWS. |
|---|---|---|

| Region | Select a region. |
|---|---|
| Access Key ID | Paste the access key from the IAM user account. |
| Secret Access Key | Paste the secret access key from the IAM user account. Click the eye icon to Show or Hide the key. |

| **Azure Blob** | Storage Account Name | Paste the storage account name from the Microsoft Azure account. |
|---|---|---|

| Account Key | Paste the account key from the Microsoft Azure account. |
|---|---|

| **Google** | Cloud Project Number | Paste the project number from the Google account. |
|---|---|---|

| Service Account Credentials | Paste the entire Google account JSON key into the field. Click the eye icon to Show or Hide the key. |
|---|---|
| Cloud Location | Select a Google Cloud location. For information about Google locations, visit the product help. |

**4.** Advanced options will differ between the various types of storage connectors.

**To edit a storage connector:**

**1.** Go to *System Settings > Fabric Management > Fabric Connectors*. **2.** Right-click a storage connector, and select *Edit*. The *Edit Connectors* dialog box is displayed. **3.** Edit the settings, and click *OK*.

<!-- page 536 -->
