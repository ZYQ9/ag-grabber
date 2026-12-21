---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Feature visibility"
pages: [4435, 4437]
---

# Feature visibility

<!-- page 4435 -->

The *Feature Visibility* pane controls which features are visible in the GUI. Unused features can be hidden to keep the GUI focused on the features you use.

Some features are hidden in the GUI by default, and you can use the *Feature Visibility* pane to make them visible in the GUI.

The visibility of a feature in the GUI does not affect its functionality or configuration. Hidden features can still be configured using the CLI.

<!-- page 4436 -->

**To change the visibility of features:**

**1.** Go to *System > Feature Visibility*. The *Feature Visibility* pane opens. Feature organization matches the FortiGate navigation structure in the tree menu.

**2.** Locate the feature using the *Search* bar or manual navigation. In the *Search* bar:

- Type the name of the feature and press `Enter` to search for it across all sections.

- Click *+* to select a section, type the name of the feature, and press `Enter` to search for it in the selected section. On the *Feature Visibility* pane, manually expand the following sections that match the tree menu to view the features in each section:

- *Network*

- *Policy & objects*

- *Security profiles*

- *VPN*

- *WiFi & switch controller*

- *System*

- *Security Fabric*

- *Log & report* **3.** Enable a feature: **a.** Locate the feature, such as, *Switch Controller*, by using one of the following options:

- In the Search bar, type `Switch Controller` and press `Enter`.

- Expand *WiFi & switch controller*, and then expand *Switch Controller*. Information about the feature is displayed. When dependencies are unmet, they are listed with instructions. **b.** If required, enable dependencies. **c.** Enable *Advanced Wireless Features*. **d.** Click *Apply*.

<!-- page 4437 -->

Changes are listed on the right side of the content pane, and the feature is visible in the GUI.
