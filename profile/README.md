![PrivyDNS. Every lookup, sealed. Encrypted DNS lookups for Python. An envelope closed with a wax seal that carries a shield.](https://raw.githubusercontent.com/PrivyDNS/.github/main/assets/brand/profile-banner.png)

PrivyDNS looks up DNS names from Python over an encrypted connection, so the name you ask for doesn't cross the network as plain text.

```python
import asyncio
from privydns import DNSResolver

async def main():
    resolver = DNSResolver()
    answer = await resolver.query("example.com", protocol="doh")
    print(answer)

asyncio.run(main())
```

## Three ways to send a lookup

![Three stamps. DoH: sent over HTTPS. DoT: sent over TLS. mTLS: TLS, with your certificate.](https://raw.githubusercontent.com/PrivyDNS/.github/main/assets/brand/transports.png)

Pick one for each lookup with `protocol`: `"doh"` uses HTTPS, `"dot"` uses TLS, and `"mtls"` uses TLS with your own certificate.

## What it handles for you

- Answers stay in a cache, so asking again soon doesn't need the network.
- A failed lookup is tried again, then raises `DNSQueryError`.
- Lookups run with `asyncio`, and each one is logged.

## Availability

The code is private for now, and there is no package on PyPI yet. Follow the organization to hear when that changes.
