---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Web application firewall"
pages: [2960, 2963]
---

# Web application firewall

<!-- page 2960 -->

Web application firewall (WAF) profiles can detect and block known web application attacks. You can configure WAF profiles to use signatures and constraints to examine web traffic. You can also enforce an HTTP method policy, which controls the HTTP method that matches the specified pattern.

You can customize the default profile, or you can create your own profile to apply access rules and HTTP protocol constraints to traffic. You can apply WAF profiles to firewall policies when the inspection mode is set to proxy-based.

WAF signatures are pre-loaded on the FortiGate and do not require a license to use. However, signatures are static and do not receive updates. For most updated WAF signatures, please use FortiWeb.

<!-- page 2961 -->

Web application firewall profiles cannot be used in NGFW policy-based mode. See NGFW policy on page 2135 for more information. This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

The following topic provides information about WAF profiles:

- Protecting a server running web applications on page 2961

## Protecting a server running web applications

You can use a web application firewall profile to protect a server that is running a web application, such as webmail.

Web application firewall profiles are created with a variety of options called signatures and constraints. Once these options are enabled, the action can be set to allow, monitor, or block. The severity can be set to high, medium, or low.

In the following example, the default profile will be targeted to block SQL injection attempts and generic attacks.

The web application firewall feature is only available when the policy inspection mode is proxy-based.

**To protect a server running web applications:**

**1.** Enable the web application firewall: **a.** Go to *System > Feature Visibility*. **b.** Search for and enable *Web Application Firewall*. **c.** Click *Apply*. **2.** Edit the default web application firewall profile (*Trojans* and *Known Exploits* are blocked by default): **a.** Go to *Security Profiles > Web Application Firewall* and edit the *default* profile signature. **b.** Select *SQL Injection (Extended)* and edit it so that it is enabled, the *Action* is set to *Block*, and the *Severity* is set to *High*.

<!-- page 2962 -->

**c.** Click *OK*.

**d.** Enable *Generic Attacks (Extended)* and edit it so that it is enabled, the *Action* is set to *Block*, and the *Severity* is set to *High*. **e.** Click *OK*.

**f.** Click *OK*. **3.** Apply the profile to a security policy: **a.** Go to *Policy & Objects > Firewall Policy* and edit the policy that allows access to the web server. **b.** For  *Firewall / Network Options*, select the appropriate *Protocol Option*. **c.** For  *Security Profiles*, enable *Web Application Firewall* and set it to use the *default* profile. **d.** Set the *SSL Inspection* to use the *deep-inspection* profile. **e.** Configure the other settings as needed. **f.** Click *OK*.

<!-- page 2963 -->

**4.** Verify that the web application firewall blocks traffic: **a.** Use the following URL to simulate an attack on your web server and substitute the IP address of your server: `http://<server` `IP>/index.php?username=1'%20or%20'1'%20=%20'1&password=1'%20or%20'1'%20=%20'1` An error message appears, stating that the web application firewall has blocked the traffic:

### Using FortiWeb for protection

Another way of protecting web applications is to forward HTTP traffic to a FortiWeb for scanning and inspection. A typical use case is to use a one-arm topology with FortiWeb running in reverse proxy mode to scan traffic before accessing the webpage on the web servers. See Planning the network topology in the FortiWeb Administration Guide for more information.
