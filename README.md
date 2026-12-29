# Sanjuro sample plugin

A plugin that does next to nothing, for trying Sanjuro's plugins out: installing it in **Library → Plugins →
Manage**, turning it off and on, and uninstalling it. It has a table, a settings page that saves itself and refuses
a bad value, and a file in its folder. Each save adds a greeting to its table and a line to `greetings.txt`, so
uninstalling visibly drops the table and deletes the file.

It's also the smallest example of a plugin published outside Sanjuro. Sanjuro's `docs/plugins.md` says how to
write one.

## Trying it

From its checkout, for working on it. It shows on **Manage**, ready to install there:

```
cd path/to/sanjuro
SANJURO_PLUGIN_PATH=path/to/plugin-sample bin/dev run
```

As a server gets it, from its file. A running server loads it at once; otherwise start Sanjuro again:

```
bin/dev flask plugins pack path/to/plugin-sample
bin/dev flask plugins install dist/sample-1.0.0.zip
```

## What's here

| Path | What it is |
|---|---|
| `sanjuro_sample/__init__.py` | The plugin: its manifest (`PLUGIN`), table, settings page and status line. |
| `sanjuro_sample/migrations/` | Its migrations: they make and drop its table. |
| `sanjuro_sample/templates/sample/` | Its settings page, which extends Sanjuro's layout. |
| `sanjuro_sample/static/css/sample.css` | Its stylesheet, for its own classes, which start with `sample-`. |

`AGENTS.md`, `.cursor/` and the step in the **Check** workflow that compares its rules with Sanjuro's are for Sanjuro's own
repositories. Leave them out of a plugin you start from this one.

## Releasing

1. Change `VERSION` in `sanjuro_sample/__init__.py`, and commit.
2. Tag the commit `v` and the version (`v1.0.1`), and push the tag.

The release's notes are the titles of the pull requests since the one before that changed the plugin itself. People read
them when they're offered the update, so write those titles for them.

The **Release** workflow checks the tag against `VERSION`, makes `sample-<version>.zip` with Sanjuro's own
`flask plugins pack`, and publishes the release with it attached. Turn on immutable releases in the repository's settings
first.

## Licence

Apache License 2.0: see `LICENSE`.
