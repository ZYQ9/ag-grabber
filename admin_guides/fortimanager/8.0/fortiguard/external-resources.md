---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiGuard"
title: "External resources"
pages: [1060, 1062]
---

# External resources

<!-- page 1060 -->

FortiManager can manage external resources that can be used to create FortiManager hosted resources for threat feeds. FortiManager hosted threat feeds can be managed in one of two ways:

| **Manual upload** | You can manually import a file, such as a list of IP addresses, as an external resource to FortiManager which can be used when creating a threat feed. Updates to the file must be done manually on FortiManager by reuploading the updated file or by editing the file directly using the FortiManager GUI. |
|---|---|
| **Import from a URL using a** **connector** | A connector can be created to point to a URL which contains the external resource, and FortiManager will fetch the resource based on the configured refresh interval. This allows the resource to be updated outside of FortiManager and does not require an administrator to manually update the resource on FortiManager with each change. The file must be in the `.txt` file format. Files imported from a connector are ready only. |

After external resources are added to FortiManager, they can be used in threat feeds. For more information on threat feeds, see Threat Feeds on page 914.

## Importing external resources manually

**To import files to FortiManager:**

**1.** Go to *FortiGuard > External Resource > Files*. **2.** Click *Import* in the toolbar. **3.** Drag and drop a file into the selection window or browse to your file location.

<!-- page 1061 -->

**4.** Click *OK*. Uploaded files are displayed in the *Files* table.  You can edit imported files directly in the FortiManager GUI.

## Importing external resources from a URL using a connector

**To import files using an external resource connector:**

**1.** Go to *FortiGuard > External Resource > Connectors*. **2.** Click *Create New*, and configure the following information:

| **Name** | Enter a name for the connector. |
|---|---|
| **Status** | Enable or disable the connector. The connector will retrieve updates based on the configured *Refresh Rate* when it is enabled. |
| **URL of External Resource** | Enter the URL of the external resource where the file is hosted. The URL must begin with *http://* or *https://*. Click *Check Connectivity* to test connectivity to the external resource URL. |
| **HTTP Basic Authentication** | If the resource has authentication, enable this setting and enter the required *User Name* and *Password*. |
| **Refresh Rate** | Configure the rate at which FortiManager will fetch updates from the external resource between 1 and 43200 minutes (default 5 minutes). |
| **Description** | Enter an optional description of the connector to help identify it. |
| **Use Web Proxy** | Enable this setting to access the resource using the FortiManager web proxy. This feature also requires that web proxy settings are configured and enabled on the FortiManager in *System Settings > Advanced* *> Miscellaneous Settings*. To configure FortiManager web proxy in the system settings, see Enabling updates through a web proxy on page 1091. |

**3.** Click *OK* to save the connector. If FortiManager is able to successfully connect to the URL of the external resource, the resource will be imported to FortiManager and displayed in *FortiGuard > External Resource > Files* with the *Remote* tag for *Source*. The name of the file displayed in FortiManager is the same as the file's name that was uploaded to the external resource.

Remote files are ready only and cannot be deleted individually. Deleting the connector will delete the remote files automatically.

<!-- page 1062 -->

## Editing external resource files

**To edit external resource file content:**

**1.** In the external resource file list, select a file and do one of the following: **a.** Click *Edit* in the toolbar. **b.** Right-click and select *Edit* from the context menu. **2.** The content of the file is displayed and can be edited directly in the *Content* pane. **3.** Click *OK* to save changes to the external resource.

## Creating threat feeds using external resources

**To create a threat feed using a FortiManager hosted resource:**

**1.** Go to *Policy & Objects > Security Fabric > Threat Feeds*.

If the *Threat Feeds* tab is not visible, it must first be enabled in *Tools > Feature Visibility*. You can also create Threat Feeds in *Fabric View > External Connectors*.

**2.** Create a new threat feed. **3.** Select the threat feed type. For example, if the uploaded file is a list of IP addresses, you must select *Type >* *IP Address*. **4.** In the *URL of external resource* field, select *From FortiManager* and choose the uploaded file from the dropdown menu. **5.** Once the threat feed is created, you can use it in a policy and install it to a device. **6.** Details about the threat feed can be viewed on FortiGate. **a.** On FortiGate, go to *Security Fabric > External Connectors*. The content can be refreshed automatically or manually on this page. **b.** Click *View Entries* to see the content from the external resource.
