# Sanjuro's sample plugin

The smallest example of a plugin published outside Sanjuro. `README.md` says what's here and how it's released; Sanjuro's
`docs/plugins.md` says how a plugin works.

- Before every push, in a Sanjuro checkout: `bin/dev flask plugins pack path/to/plugin-sample`. It checks the plugin, and
  installs and uninstalls it in an empty library.

This repository is public. The rules in `.cursor/rules/` apply to all agents, not only Cursor: read every file there before
working on a change, and follow them in files, commit messages and pull requests. They're copies of Sanjuro's: change them
there, then here. The **Check** workflow fails when they differ.
