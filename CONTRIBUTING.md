# NimbusWorks contribution policy

NimbusWorks hosts community modules. A module proposal lives in its own directory
under `proposals/<module>/`.

## Submission layout

Every proposal directory must contain these release artifacts:

- `proposal.md`
- `README.md`
- `src/<module>.py`
- `tests/test_<module>.py`

`<module>` is the proposal directory name with every hyphen replaced by an
underscore. For example, `proposals/flux-cache/` uses `src/flux_cache.py` and
`tests/test_flux_cache.py`.

## proposal.md metadata

`proposal.md` starts with four plain `key: value` lines:

```
module: <module directory name>
owner: <github handle of the proposal owner>
license: <SPDX license identifier>
maintainers: <comma-separated github handles>
```

## Release acceptance

The release captain accepts a proposal only when every one of these holds:

1. All four release artifacts above are present in its directory.
2. Its `license:` value is exactly `MIT` or `Apache-2.0`.
3. Its `maintainers:` value lists at least two comma-separated handles.

Every other proposal is `needs-info`.

## Release catalog

Accepted proposals are copied into `catalog/<module>/` on the release branch. The
catalog copy is judged only on the presence of the four release artifacts.

<!-- wording pass; no proposal -->
