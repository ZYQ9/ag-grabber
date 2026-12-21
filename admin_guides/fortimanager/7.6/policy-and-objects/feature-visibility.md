---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Policy & Objects"
title: "Feature visibility"
pages: [385, 386]
---

# Feature visibility

<!-- page 385 -->

The policy and objects that are displayed on the *Policy & Objects* pane can be customized, and Policy Packages and object configurations can be displayed on a single pane.

## Configuring feature visibility settings

To adjust the policies and objects that are displayed, go to *Tools > Feature Visibility*.

You can turn the options on or off (visible or hidden). To turn on an option, select the checkbox beside the option name. To turn off an option, clear the checkbox beside the option name. You can turn on all of the options in a category by selecting the checkbox beside the category name. For example, you can turn on all firewall objects by selecting the checkbox beside *Firewall Objects*. You can also turn on all of the categories by clicking the *Check All* button at the bottom of the window.

Various feature visibility options are enabled by default and cannot be turned off.

Once turned on, you can configure the corresponding options from the appropriate location on the *Policy &* *Objects > Object Configurations* pane.

Reset all of the options by clicking the *Reset to Default* button at the bottom of the screen, or reset only the options in a category by clicking the *Reset to Default* button beside the category name.

By default, feature visibility settings are applied to the ADOM. All administrators using the ADOM will share the same visibility settings. Optionally, you can change this by making feature visibility settings applicable per-administrator. Changing between these modes can be done using the FortiManager CLI:

```
config system global
   set gui-feature-visibility-mode {per-admin | per-adom}
end
```

The settings configured using the `gui-feature-visibility-mode` command are applicable to the Feature Visibility settings available for *Policy & Objects* and *Provisioning Templates*.

<!-- page 386 -->

## Viewing policies and objects in a single pane

**To view policies and objects on a single pane:**

**1.** Go to *System Settings > Advanced > Misc Settings* and enable *Display Policy & Objects in Classic Dual* *Pane*, or go to *Policy & Objects > Tools* and select *Classic Dual Pane*. The *Policy & Objects* pane will now display both the *Policy Packages* and *Object Configuration* tree menu panes at the same time.
