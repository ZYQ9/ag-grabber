---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Enabling SAML authentication in a Security Fabric"
pages: [221, 224]
---

# Enabling SAML authentication in a Security Fabric

<!-- page 221 -->

When FortiGate is configured as a SAML SSO IdP in a Security Fabric, FortiAnalyzer can register itself to FortiGate as an SAML service provider, allowing for simplified configuration of SAML authentication.

When FortiAnalyzer is configured as a Fabric SP, a default SSO administrator is automatically created for each Security Fabric. When a user logs in through Fabric SSO, the Fabric IdP provides the user's profile name. If FortiAnalyzer has a profile with a matching name, the profile is assigned to the user. Otherwise, the profile of the SSO administrator is assigned to the user by default.

Before configuring FortiAnalyzer as a Fabric SP, *Security Fabric Connection* and *FortiAnalyzer Logging* must be configured on the root FortiGate.

When ADOMs are enabled, SSO users can only access the ADOM that includes the root FortiGate.

**To configure FortiAnalyzer as a Fabric SP:**

**1.** Before configuring FortiAnalyzer as a Fabric SP, configure the following on the root FortiGate: **a.** To enable *FortiAnalyzer Logging* on the root FortiGate, see Logging to FortiAnalyzer in the FortiGate / FortiOS Administration Guide. **b.** To configure a *Security Fabric Connection* on the root FortiGate, see Configuring the root FortiGate and downstream FortiGates in the FortiGate / FortiOS Administration Guide.

<!-- page 222 -->

**c.** To enable *SAML Single Sign-on* on the root FortiGate, see Configuring the root FortiGate as the IdP in the FortiGate / FortiOS Administration Guide. **2.** In the FortiAnalyzer GUI, enable the *Fabric SP Single Sign-On Mode*. **a.** Go to *System Settings > SAML SSO*. **b.** Select *Fabric SP* as the *Single Sign-On Mode*. **c.** Enter the address of the FortiAnalyzer SP. **d.** Select a *Default Admin Profile*. The *Auto Create Admin* setting is enabled by default for Fabric SP. SSO admins will be created automatically if they do not exist. The admins can be found in the FortiAnalyzer GUI under *System* *Settings > Administrators* with the name "`CSF_SSO_FG<serial number>`". **e.** Click *Apply*. The FortiAnalyzer will automatically detect the IdP FortiGate and register itself as a SAML SP. This process may take up to ten minutes. Once completed, IdP information is displayed in the Fabric IdPs table on FortiAnalyzer, and SP information can be viewed in FortiOS.

<!-- page 223 -->

**3.** When logging into FortiAnalyzer, the Fabric SSO user can click *Login via Fabric Single Sign-On*.

The user can then select which Fabric IdP to use. In this example, theruser selects *csf-v64b*.

The user is then logged into FortiAnalyzer with access according to the admin profile.

<!-- page 224 -->
