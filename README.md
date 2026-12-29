# Pakistan Utils 🇵🇰

[![CI](https://github.com/mfarhan077/pakistan-utils/actions/workflows/ci.yml/badge.svg)](https://github.com/mfarhan077/pakistan-utils/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)

**Dependency-free Python validators and formatters for building apps for Pakistan** — CNIC numbers, mobile numbers with network detection, IBANs, postal codes, vehicle plates, and PKR currency formatting in the lakh/crore system.

Every Pakistani fintech, e-commerce, clinic, or government-facing app re-implements the same checks: Is this CNIC valid? Which network is this number? Is this IBAN's checksum right? How do I print 150000 as `1,50,000`? This library does it once, correctly, with tests.

## Live demo

Try it in the browser — the demo runs this exact library code on the server:
**[pakistan-utils.vercel.app](https://pakistan-utils.vercel.app)**
(`POST /api/validate` with any of `cnic`, `mobile`, `iban`, `postal`, `plate`, `amount`).
Source in [`web-demo/`](web-demo/). All checks are structural validation only, not official verification.

## Install

```bash
pip install git+https://github.com/mfarhan077/pakistan-utils.git
```

Or vendor the `pakistan_utils/` package — it has zero dependencies (Python 3.10+ standard library only).

## Quickstart

```python
from pakistan_utils import (
    is_valid_cnic, parse_cnic,
    normalize_mobile, parse_mobile,
    is_valid_iban, parse_iban,
    format_pkr, amount_to_words,
    is_valid_postal_code, format_plate,
)

# CNIC
is_valid_cnic("35202-1234567-1")        # True
parse_cnic("35202-1234567-2")           # CnicInfo(formatted='35202-1234567-2', gender='female')

# Mobile numbers — any written form, network detection included
normalize_mobile("0300-1234567")        # '+923001234567'
parse_mobile("0345-1234567")            # MobileInfo(e164='+923451234567', local='0345-1234567', network='Telenor')

# IBAN (mod-97 checksum)
is_valid_iban("PK36SCBL0000001123456702")   # True
parse_iban("PK36SCBL0000001123456702")      # IbanInfo(..., bank_code='SCBL', account_number='0000001123456702')

# Currency — lakh/crore grouping and words
format_pkr(150000)                      # 'PKR 1,50,000'
amount_to_words(150000)                 # 'one lakh fifty thousand'

# Postal codes and plates
is_valid_postal_code("54000")           # True
format_plate("lea1234")                 # 'LEA-1234'
```

## Command line

After installation, check one value at a time with `python -m pakistan_utils`.
Quote values containing spaces. For example, using sample data:

```bash
python -m pakistan_utils cnic 35202-1234567-1
python -m pakistan_utils mobile "+92 300 1234567"
python -m pakistan_utils iban "PK36 SCBL 0000 0011 2345 6702"
```

The mobile example prints:

```json
{"valid": true, "e164": "+923001234567", "local": "0300-1234567", "network": "Jazz"}
```

Valid input returns the parser's fields and exits with `0`. Invalid input
prints `{"valid": false}` and exits with `1`. Missing arguments or an
unknown command produce a usage error (exit `2`).

## Features

- **CNIC** — structural validation (13 digits, dashed or plain), canonical formatting, gender from the final digit
- **Mobile numbers** — accepts `0300-1234567`, `+92 300 1234567`, `0092...`; normalizes to E.164/local/international; detects the issuing network (Jazz, Zong, Ufone, Onic, Telenor, SCOM) from the PTA prefix allocation
- **IBAN** — Pakistani IBAN validation with the ISO 13616 mod-97 checksum, bank code and account extraction
- **Currency** — `format_pkr` with lakh/crore digit grouping, `amount_to_words` in the lakh/crore system (for cheques and invoices)
- **Postal codes & vehicle plates** — basic format validation and plate formatting

> **Note on network detection:** prefixes identify the network a number was *originally issued on*. With Mobile Number Portability, the current network may differ.

> **Note on CNIC:** validation is structural only. It cannot confirm a number was issued by NADRA.

## Roadmap

- Landline (PTCL area code) validation
- NTN (National Tax Number) validation
- Urdu amount-to-words
- Bank name lookup from IBAN bank code

## Contributing

Contributions are welcome — especially from developers building for Pakistan. Check the [good first issues](https://github.com/mfarhan077/pakistan-utils/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22), comment to claim one, and see [CONTRIBUTING.md](CONTRIBUTING.md). Please use only clearly fake example numbers in tests and issues — never real CNICs or phone numbers.

If this saves you time, a ⭐ helps other developers find it.

## License

MIT — see [LICENSE](LICENSE).
