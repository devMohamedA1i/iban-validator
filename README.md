# fin-iban-validator

ISO-13616 IBAN (mod-97), ISO-9362 BIC, and Luhn payment-card checksum validator and formatter. Written in Python for fintech, ledgers, pricing, and risk mathematics, it runs locally and its test suite is fully testable offline.

## Problem

Payment identifiers fail expensively when mistyped. This validator checks IBAN mod-97 with country lengths, BIC structure, and Luhn card checksums with brand detection.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Validate an IBAN:

```bash
fin-iban-validator iban GB29NWBK60161331926819 --json
```

3. Validate a card:

```bash
fin-iban-validator card "4111 1111 1111 1111"
```

## Architecture

IBANs rearrange country+check digits to the end for mod-97. BICs parse bank/country/location/branch components. Cards strip separators, run Luhn, detect brand by prefix ranges, and format Amex 4-6-5 vs standard 4-groups.

## Usage

```python
from fin_iban_validator import validate_iban

print(validate_iban("GB29NWBK60161331926819")["valid"])
```

CLI commands: `iban VALUE`, `bic VALUE`, and `card VALUE`, each with `--json`. Exit `1` when invalid.

## License

Apache-2.0. See [LICENSE](LICENSE).
