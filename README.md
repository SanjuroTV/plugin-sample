# Sanjuro sample plugin

A plugin that does next to nothing, for trying Sanjuro's plugins out: installing it in **Library → Plugins →
Manage**, turning it off and on, and uninstalling it. It has a table, a settings page that saves itself and refuses
a bad value, and a file in its folder. Each save adds a greeting to its table and a line to `greetings.txt`, so
uninstalling visibly drops the table and deletes the file.

It's also the smallest example of a plugin published outside Sanjuro. Sanjuro's `docs/plugins.md` says how to
write one.

## Trying it

Install it into Sanjuro's own environment, then restart Sanjuro. It shows on **Manage**, ready to install there.

```
cd path/to/sanjuro
.venv/bin/pip install git+ssh://git@github.com/SanjuroTV/sanjuro-sample-plugin.git
bin/dev run
```

`.venv/bin/pip uninstall sanjuro-sample-plugin` takes it away again. Uninstall it in **Manage** first, so its table
and folder go too.

Sanjuro finds it through its `sanjuro.plugins` entry point (`pyproject.toml`), named `sample`, which must be the
plugin's name.

## What's here

| Path | What it is |
|---|---|
| `sanjuro_sample/__init__.py` | The plugin: its manifest (`PLUGIN`), table, settings page and status line. |
| `sanjuro_sample/migrations/` | Its Alembic branch, labelled `sample`: makes and drops its table. |
| `sanjuro_sample/templates/sample/` | Its settings page, which extends Sanjuro's layout. |
| `tools/package.py` | Makes `dist/sample-<version>.zip`, the file a release carries. |

## Releasing

1. Change `VERSION` in `sanjuro_sample/__init__.py`, and commit.
2. Tag the commit `v` and the version (`v1.0.1`), and push the tag.

The **Release** workflow checks the tag against `VERSION`, makes `sample-<version>.zip` and publishes the release
with it attached. Turn on immutable releases in the repository's settings first.

Sanjuro can't install plugins from a release yet. The file is laid out the way it will: the package at the top.
When Sanjuro has its manifest file (`plugin.json`), `tools/package.py` will add it.

## Licence

Apache License 2.0: see `LICENSE`.
