# Security policy

## Supported use

SentinelScan is an educational passive scanner. Use it only against systems you own or are explicitly authorized to assess.

## Reporting a vulnerability

Please do not publish exploit details, credentials, private URLs, or personal data in a public issue. Contact the repository maintainer privately through the security contact configured in the GitHub repository's **Security** tab. If no private contact is configured, open a minimal issue asking for a private reporting channel without including sensitive details.

## Scope and limitations

The scanner performs limited HTTP GET requests and inspects response metadata. Its URL checks and request limits reduce risk but do not guarantee protection from every DNS, proxy, routing, or infrastructure-level issue. The heuristic score is not an official CVSS rating and the application is not a penetration-testing or compliance product.
