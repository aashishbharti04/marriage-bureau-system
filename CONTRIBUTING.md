# Contributing to Marriage Bureau System

First off — thank you for taking the time to contribute! 🎉 This project is open source and
welcomes contributions of all kinds: bug fixes, features, documentation, design, and ideas.

## Code of Conduct

By participating, you agree to uphold our [Code of Conduct](CODE_OF_CONDUCT.md). Please report
unacceptable behaviour to **aashish@marketdoctorsonline.com**.

## Ways to contribute

- 🐛 **Report bugs** using the [bug report template](.github/ISSUE_TEMPLATE/bug_report.yml)
- 💡 **Request features** using the [feature request template](.github/ISSUE_TEMPLATE/feature_request.yml)
- 📖 **Improve docs** — even fixing a typo helps
- 🧑‍💻 **Submit code** via a Pull Request

## Development setup

```bash
git clone https://github.com/aashishbharti04/marriage-bureau-system.git
cd marriage-bureau-system
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env
python run.py --seed
python run.py
```

See [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md) for a deeper guide.

## Making changes

1. **Fork** the repository and create a topic branch:
   ```bash
   git checkout -b feat/short-description      # or fix/…, docs/…, chore/…
   ```
2. **Write code** that matches the existing style (small, focused, well-named).
3. **Add or update tests** for any behaviour change.
4. **Run the checks** locally — they must pass:
   ```bash
   pytest
   ruff check .
   black --check .
   ```
5. **Commit** using clear, conventional messages:
   ```
   feat: add candidate match suggestions
   fix: correct phone validation regex
   docs: clarify MySQL setup
   ```
6. **Push** and open a **Pull Request** using the PR template. Link any related issues.

## Pull request checklist

- [ ] Tests pass (`pytest`) and lint is clean (`ruff check .`)
- [ ] New code has tests where it makes sense
- [ ] Docs updated if behaviour or config changed
- [ ] No secrets, credentials, or large binaries committed
- [ ] PR description explains the *what* and the *why*

## Coding standards

- **Python:** PEP 8, enforced by `ruff` and `black` (line length 100).
- **Architecture:** keep HTTP concerns in `routes.py`, business logic in `service.py`,
  validation in `forms.py`. Never build SQL by string concatenation — use the ORM.
- **Security:** validate all input, never log secrets, keep templates auto-escaped.
- **Commits:** small and atomic; one logical change per commit where possible.

## Reporting security issues

**Do not** open a public issue for security vulnerabilities. Follow
[`SECURITY.md`](SECURITY.md) instead.

Thanks again — happy hacking! 💍
