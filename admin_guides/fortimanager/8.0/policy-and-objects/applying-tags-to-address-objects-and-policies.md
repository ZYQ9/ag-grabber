---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Applying tags to address objects and policies"
pages: [655, 659]
---

# Applying tags to address objects and policies

<!-- page 655 -->

You can apply tags to firewall address objects and policies. This feature can be used to help administrators easily identify and filter configured address objects and policies.

## Creating tags

**To create a tag:**

**1.** Go to *Policy & Objects > Tags*. **2.** Click *Create New*. **3.** Configure the following information:

| **Name** | Enter a name for the tag. |
|---|---|
| **Abbreviation** | Optionally, enter an abbreviation. The abbreviation field must be alphanumeric, formatted in uppercase, and limited to a maximum of three characters. |
| **Color** | Select a color. |
| **Advanced Options** | Configure advanced options. |

**4.** Click *OK* to save the tag.

## Applying tags to address objects and policies

Tags can be applied to firewall address objects and policies.

<!-- page 656 -->

You must enable *Policy Tagging* in Feature Visibility before you can apply a tag to a policy.

**To apply a tag to an firewall address object:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses.* **2.** Edit an address in the table. **3.** In the *Organization & Display* section, select a tag in the *Tags* dropdown. **4.** Optionally, choose the display method as one of the following: **a. All tags**: Displays the entry using the prefix of the first tag member and the number of other tags configured. **b. First tag only**: Displays the entry using the prefix of the first tag member. **c. Icon**: Displays the entry using its default icon. When this option is selected, you can choose a color for the icon. The *Preview* section shows a preview of the selected display method.

**5.** Click *OK* to save the object. The tags are displayed in the object table based on your chosen display method. In this example, the all tags are displayed.

<!-- page 657 -->

When selecting the object from within a policy, the tag is displayed.

Objects with tags applied to them are displayed in the *Policy Package* table.

**To apply a tag to a policy:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the toolbar, click *More > Feature Visibility*. **3.** Enable *Policy Tagging*, and click *OK*. **4.** In a Policy Package, edit a policy. **5.** In the *Workflow Management* section, add *Tags*.

<!-- page 658 -->

Tags applied to policies can be viewed in the *Tags* column.

When a tag has been applied to a policy or object, you can click the filter icon in the Tag column header to filter the results by specific tags.

<!-- page 659 -->
