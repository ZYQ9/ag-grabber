---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Feature visibility"
pages: [426, 427]
---

# Feature visibility

<!-- page 426 -->

The policy and objects that are displayed on the *Policy & Objects* pane can be customized. Not all policy and object types are enabled by default.

To adjust the policies and objects that are displayed, go to *Tools > Feature Visibility*.

You can turn the options on or off (visible or hidden). To turn on an option, select the checkbox beside the option name. To turn off an option, clear the checkbox beside the option name. You can turn on all of the options in a category by selecting the checkbox beside the category name. For example, you can turn on all firewall objects by selecting the checkbox beside *Firewall Objects*. You can also turn on all of the categories by clicking the *Check All* button at the bottom of the window.

Some feature visibility options are enabled by default and cannot be turned off.

<!-- page 427 -->

Once turned on, you can configure the corresponding options from the appropriate location on the *Policy &* *Objects > Object Configurations* pane.

Reset all of the options by clicking the *Reset to Default* button at the bottom of the screen, or reset only the options in a category by clicking the *Reset to Default* button beside the category name.

## Setting feature visibility settings per-admin

By default, feature visibility settings are applied to the ADOM. All administrators using the ADOM will share the same visibility settings. Optionally, you can change this by making feature visibility settings applicable per-administrator. Changing between these modes can be done using the FortiManager CLI:

```
config system global
    set gui-feature-visibility-mode {per-admin | per-adom}
end
```

The settings configured using the `gui-feature-visibility-mode` command are applicable to the Feature Visibility settings available for *Policy & Objects* and *Provisioning Templates*.
