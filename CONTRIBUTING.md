# Contributing

Thank you for your interest in contributing! This guide will help you get started.

## Getting Started

### Fork & Clone

1. Fork this repository to your GitHub account
2. Clone your fork locally:
   ```bash
   git clone https://github.com/\<your-username\>/\<repo-name\>.git
   cd <repo-name>
   ```
3. Add the upstream remote:
   ```bash
   git remote add upstream https://github.com/Jai-Gogineni/\<repo-name\>.git
   ```

### Branch Strategy

- `main` — stable, production-ready code
- Feature branches — all development work

Create a feature branch from `main`:
```bash
git checkout -b feat/your-feature-name
```

### Branch Naming Convention

| Prefix | Purpose | Example |
|--------|---------|---------|
| `feat/` | New feature | `feat/add-retry-logic` |
| `fix/` | Bug fix | `fix/flaky-login-test` |
| `docs/` | Documentation | `docs/update-readme` |
| `refactor/` | Code refactoring | `refactor/page-objects` |
| `test/` | Adding tests | `test/api-validation` |
| `chore/` | Maintenance | `chore/update-deps` |

## Commit Conventions

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

### Types

- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, semicolons)
- `refactor`: Code restructuring without behavior change
- `test`: Adding or updating tests
- `chore`: Build process or tooling changes
- `perf`: Performance improvements
- `ci`: CI/CD pipeline changes

### Examples

```
feat(auth): add login page object with retry support
fix(api): handle 429 rate limit responses gracefully
docs(readme): add architecture diagram
test(checkout): add BDD scenarios for guest checkout
```

## Pull Request Process

### Before Submitting

1. Ensure your branch is up to date with `main`:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```
2. Run the test suite locally and ensure all tests pass
3. Run the linter and fix any issues
4. Update documentation if your change affects public APIs or usage

### PR Guidelines

- Fill out the pull request template completely
- Keep PRs focused — one feature or fix per PR
- Include screenshots or test output for UI changes
- Link related issues using `Closes #123` or `Fixes #123`
- Ensure CI passes before requesting review

### Review Process

1. Submit your PR against `main`
2. At least one maintainer will review your code
3. Address any feedback with additional commits
4. Once approved, a maintainer will merge your PR

## Code Style

- Follow the existing code style in the repository
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions small and focused
- Write tests for new functionality

## Reporting Issues

- Use the issue templates provided (Bug Report or Feature Request)
- Include reproduction steps for bugs
- Be as specific as possible
- Check existing issues before creating a new one

## Code of Conduct

Be respectful and constructive. We are all here to learn and build great software together.

## Questions?

If you have questions about contributing, open a Discussion or reach out via the issue tracker.

---

Thank you for helping make this project better!
