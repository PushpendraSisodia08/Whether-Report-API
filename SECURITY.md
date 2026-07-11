# Security Policy

## Supported Versions

Currently, the latest version of this project is supported with security updates.

| Version | Supported |
| ------- | --------- |
| Latest  | ✅ Yes |
| Older versions | ❌ No |

---

## Reporting a Security Vulnerability

If you discover a security vulnerability in this project, please do not create a public GitHub issue.

Instead, report it privately by:

- Opening a GitHub Security Advisory (if available), or
- Contacting the repository owner through GitHub.

Please include:

- A description of the vulnerability
- Steps to reproduce the issue
- Possible impact
- Any suggested fixes (if available)

---

## API Key Security

This project uses the OpenWeather API.

To keep API keys secure:

- API keys should never be committed to the repository.
- Store API keys in a `.env` file.
- Use `.env.example` as a template for required environment variables.
- If an API key is accidentally exposed, revoke it immediately and generate a new one.

---

## Security Best Practices

Users are encouraged to:

- Keep dependencies updated.
- Use their own API keys.
- Avoid sharing sensitive configuration files.
- Review code changes before running them.

---

Thank you for helping keep this project secure.
