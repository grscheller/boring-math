"""
Development Practices
=====================

Only the latest major release series is supported.

Documentation for each Boring Math project is generated on GH-Pages for
the current and previous PyPI releases.

Project Dependencies
--------------------

The dependency graph on the :doc:`landing page <index>` shows what each
Boring Math project depends on at runtime: other Boring Math projects,
Pythonic FP projects, third party packages and Python standard library
modules. Imports used only for typing are left out.

The graph is drawn by hand from the ``dependencies`` in each project's
``pyproject.toml`` and from each project's imports, so update it
whenever either changes.

Semantic Versioning and Rolling Releases
----------------------------------------

For the individual projects strict 3 digit semantic versioning has
been adopted, see `semantic versioning <https://semver.org>`_. Even
though the author does not like putting `caps on dependencies
<https://iscinumpy.dev/post/bound-version-constraints>`_ for library
modules, caps have been found to be necessary to prevent Boring Math
API changes from leaking back to prior releases.

To accomplish this, a series of rolling releases ``>=X.0.0,<X+1`` for
each Boring Math project is used.

- **MAJOR** for incompatible API changes across the projects
- **MINOR** for backward compatible added functionality
- **PATCH** for backward compatible bug fixes

All Boring Math projects, and the overall boring-math effort, share
the same ``MAJOR`` release number to indicate a rolling release
series. Changes in ``MAJOR`` provide opportunities for breaking API
changes based on lessons learned from library use. The current rolling
release started at ``5.0.0``.

Within a rolling release, the boring-math project itself uses

- **MINOR** for homepage changes and additional integration tests
- **PATCH** for typos and pure eye-candy

This allows for more package management flexibility for software
developers using these libraries, and provides easier access to the
latest features.

Changelog
---------

Boring Math overarching
`CHANGELOG <https://github.com/grscheller/boring-math/blob/main/CHANGELOG.md>`_.

Each individual Boring Math project has its own CHANGELOG too.

Test suites
-----------

Pytest based test suites are provided for unit and integration tests.
Each project has its own pytest based unit test suite. Integration
tests, which exercise the Boring Math projects together, are provided
by the boring-math project itself.

Any necessary dependency changes are made in pyproject.toml.

Unit test example
~~~~~~~~~~~~~~~~~

Test one project locally.

Clone the Boring Math combinatorics GitHub repo and the repos of the
projects it depends on, all in the same parent directory.

  - grscheller/boring-math-combinatorics
  - grscheller/boring-math-number-theory
  - grscheller/pythonic-fp-circulararray
  - grscheller/pythonic-fp-iterables

Then,

.. code-block:: console

   $ cd boring-math-combinatorics/
   $ uv lock --upgrade
   $ uv sync --group test
   $ uv run pytest

Integration tests
~~~~~~~~~~~~~~~~~

Clone the grscheller/boring-math GitHub repo and all the Boring Math
projects, all in the same parent directory.

.. code-block:: console

   $ cd boring-math/
   $ uv lock --upgrade
   $ uv sync --group test
   $ uv run pytest

Building documentation
----------------------

Both the Boring Math homepage and documentation for each project are
automatically built with GitHub actions on pushing to GitHub.
Documentation for the current and previous PyPI releases is on GitHub
Pages.

The Sphinx based documentation can also be built locally.

Build prerelease development docs locally
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Clone, say the ``grscheller/boring-math-number-theory`` repo.

.. code-block:: console

   $ cd boring-math-number-theory
   $ uv lock --upgrade
   $ uv sync --group docs
   $ cd docs/
   $ uv run make devel

Docs are built in the ``docs/devel`` directory. Development
documentation is not published on GH-Pages.

Build homepage locally
~~~~~~~~~~~~~~~~~~~~~~

Documentation builds use Sphinx from the docs dependency group, and
the dependency graph needs Graphviz's ``dot`` command. The simplest
way to build locally is using uv to manage your python environments.
Any environment with the docs group installed will work; ``make`` will
error out if sphinx-build is not on the PATH.

Clone ``grscheller/boring-math``.

.. code-block:: console

   $ cd boring-math
   $ uv lock --upgrade
   $ uv sync --group docs
   $ cd docs/
   $ uv run make homepage

The homepage is built in ``docs/build/``.

View homepage locally
~~~~~~~~~~~~~~~~~~~~~

To view the Boring Math homepage locally,

  - from the docs/ directory: ``$ python -m http.server 8080 -d build``
  - go to in browser: ``http://localhost:8080/``

Publishing on PyPI
------------------

Let's say we want to publish boring-math-combinatorics on PyPI.

- Make sure you are on the main branch, all PyPI releases are
  pushed from there.
- Update pyproject.toml to the next release, say version `5.0.1`.
- Update docs/Makefile to the current `5.0.1` release and the
  previous `5.0.0` release.
- Update CHANGELOG.md
- Then from a shell (Fish used below)

.. code-block:: console

   $ uv lock --upgrade
   $ uv run --group test pytest
   $ rm -rf dist; and uv build; and uv publish dist/boring_math_combinatorics-5.0.1*
   $ git commit  # usually commit message based on CHANGELOG.md
   $ git tag -s v5.0.1 -m 'boring-math-combinatorics 5.0.1'; and git push --atomic --follow-tags origin main

"""
