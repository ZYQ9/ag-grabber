---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Policy & Objects"
pages: [419, 421]
---

# Policy & Objects

<!-- page 419 -->

*Policy & Objects* enables centralized management of the policy packages, policies, and objects used by managed devices. To ensure configuration consistency, make all policy and object changes in FortiManager rather than directly on managed devices.

The specific features available in *Policy & Objects* varies depending on the ADOM version selected, as each ADOM version aligns with a specific FortiOS syntax version. Features introduced in later FortiOS versions may not appear in ADOMs of an earlier version. See ADOM versions on page 1209.

**Policy and objects covered in this guide** Not all policy and object configurations are covered in this guide. For more detailed information on the configuration of specific policy and object types related to FortiOS, you can see the FortiGate/FortiOS Administration Guide that aligns with your ADOM version.

Below is the list of features supported by FortiManager in the 8.0 ADOM, as well as related topics available in this guide.

You can manage feature visibility using the *Tools > Feature Visibility* menu. See Feature visibility on page 426.

| **Feature** | **Description** | **Related topics** |
|---|---|---|
| **Policy Packages** | View and configure policy packages and the associated policies and policy blocks. | • About policies on page 423 • Policy workflow on page 425 • Managing policy packages on page 427 • Managing policies on page 445 • Using policy blocks on page 546 |
| **Feature** | **Description** | **Related topics** |
| **Normalized** **Interfaces** | Normalized interfaces provide a consistent, logical interface name across different FortiGate models by mapping local interface names to predefined logical names. | • Normalized interfaces on page 590 |
| **Tags** | Apply tags to firewall address objects and policies to help easily identify and filter configured address objects and policies. | • Applying tags to address objects and policies on page 655 |
| **Object** **management** | FortiManager supports the creation and management of reusable objects that can be referenced in policies. | • Managing objects and dynamic objects on page 574 • Creating objects on page 575 • Managing objects on page 579 • Viewing objects on page 583 • Dynamic mapping on page 606 |
| **Firewall Objects** | Firewall-related objects used in policies and traffic handling, including addresses, services, schedules, virtual IPs, IP pools, traffic shaping profiles, health checks, authentication schemes, and other network objects. | • Shaping profiles on page 629 • Default address space objects on page 639 • VIP mapping on page 629 • FortiProxy explicit web proxy objects on page 647 • Creating an IPv6 address template on page 577 |
| **ZTNA** | Zero Trust Network Access (ZTNA) objects used to control and secure access to applications and resources. | • Zero Trust Network Access (ZTNA) objects on page 640 |
| **Security Profiles** | Security profiles and related objects used to inspect, control, and protect network traffic. | • Intrusion prevention (IPS) on page 632 • FortiProxy content analysis objects on page 645 |
| **User** **& Authentication** | User definitions, authentication services, and access control objects. | • Configuring per-device mapping for local users - EXAMPLE on page 615 • FortiToken configuration on page 623 |
| **Security Fabric** | Security Fabric components and integrations, including fabric connectors, SDN connectors, endpoint and identity integrations, user-managed scaling, and external threat feeds to enhance visibility and coordinated security across the network. | • FSSO user groups on page 624 • Fabric Connectors on page 859 • External Connectors on page 874 |
| **Feature** | **Description** | **Related topics** |
| **Advanced** | View and configure advanced objects including metadata variables and CLI configurations. | • ADOM-level metadata variables on page 617 • Dynamic local certificates on page 608 • Configuring default mapping for dynamic local certificates - Example on page 610 • Dynamic VPN tunnels on page 609 • CLI configurations on page 616 |

<!-- page 420 -->

<!-- page 421 -->

**Editing policies and objects with workspace and workflow mode**

- If workspace is enabled, the ADOM must be locked before changes can be made. See Locking an ADOM on page 1207.

- If workflow is enabled, the ADOM must be locked and a session must be started before changes can be made. See Workflow mode on page 1318.

**Administrator permissions** Administrators require the appropriate admin permissions to create or modify policies and objects. If the administrator account you logged on with does not have the appropriate permissions, you may not be able to edit or delete settings, apply any changes, or view policies and objects. To modify these settings, see Administrator profiles on page 1288.

## Sections

- [Policy & Object configuration menu options](policy-and-object-configuration-menu-options.md) (p. 421)
- [About policies](about-policies.md) (p. 423)
- [Policy workflow](policy-workflow.md) (p. 425)
- [Feature visibility](feature-visibility.md) (p. 426)
- [Managing policy packages](managing-policy-packages.md) (p. 427)
- [Managing policies](managing-policies.md) (p. 445)
- [Using policy blocks](using-policy-blocks.md) (p. 546)
- [Managing objects and dynamic objects](managing-objects-and-dynamic-objects.md) (p. 574)
- [ADOM revisions](adom-revisions.md) (p. 650)
- [Changing object selection pane display mode](changing-object-selection-pane-display-mode.md) (p. 653)
- [Applying tags to address objects and policies](applying-tags-to-address-objects-and-policies.md) (p. 655)
