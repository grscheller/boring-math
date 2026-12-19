# CHANGELOG

PyPI **boring-math** projects.

Daddy's boring math projects. Mathematical hobby projects. All done
under the Python boring_math namespace.

## Release versioning

Unlike the PyPI projects that make up Boring Math, which use strict
semantic versioning, the release string for the overall `boring-math`
effort changes when

- **MAJOR:** a new rolling release series starts (formally paradigm shifts)
- **MINOR:** api additions, homepage changes, additional integration tests
- **PATCH:** typos, git/pypi thrashing, major eye-candy or wordsmithing

The pythonic-fp version `5.0.0` coordinated release will mark the first
rolling release in a series of rolling releases. Each series will have
the same major number, say `x`. Each Pythonic FP project will have a its
own lower cap of`>=x.y.z` and an upper cap of `<(x+1)`. Major releases
will be opportunities for API changes.

The boring -math version `5.0.0` coordinated release will mark the first
rolling release in a series of rolling releases. The projects will
use `>=5.x.y` lower caps and will be capped at `<6`. Major releases will
be opportunities for API changes.

## Important Milestones

### PyPI Release 5.1.1 - 2026-12-19

Removed `releases.rst` from the docs for all boring-math projects except
for boring-math-abstract-algebra. That was done on the previous release.

Redundant with the PyPI release history and an ongoing maintenance
burden. No API changes for any of the projects.

### PyPI Release 5.1.0 - 2026-12-07

Publish boring-math-abstract-algebra version 5.1.0 fixing two bugs and
ensuring algebra elements are hashable and can be used in sets.

`BaseSet` and `BaseElement` are no longer implementation details.


### PyPI Release 5.0.0 - 2026-12-04

Modeled boring-math homepage and integration tests after what
was done for pythonic-fp. Intend to backport several improvements
back to pythonic-fp. Removed redundancies and made graphviz dependency
graph much more useful and discoverable.

Used Claude Opus 5.5 to help with the graphviz dependency graph and
to generate patch sets for making the pythonic-fp inspired homepage
changes.

### PyPI release 3.0.0, Major Paradigm shift - 2026-09-13

Transitioned the management of my virtual environments from pyenv to uv.
Unlike pyenv, which is shell based, uv is project based. I can treat the
individual projects making up the Boring Math effort as independent
projects with regards to calculating their dependencies. With uv there
is no need to have coordinated releases of known consistent versions of
the projects.

### Sphinx autosummary boring-math-special-functions example - 2026-04-02

Two new example branches created.

- branch **parts**
  - just using automodule
  - direction I went
- branch **whole**
  - working auto-module example
  - just gives function signatures, looses docstring info

### PyPI Boring Math release 2.2.0 - 2026-03-24

Released boring-math.special-functions PyPI release 4.0.0.

- minor tweaks to Boring Math homepage.

### Updated docs and homepage - 2026-03-03

For boring-math-special-functions release 3.0.0

- better trig function names
- no longer have to :no-index: trig modules

### Updated docs and homepage - 2026-03-02

For boring-math-special-functions release 2.0.0

### 2026-02-25 - Update

Updated boring-math-special-functions for its 1.0.0 release.

### Proposed PyPI Boring Math 2.2.0 release

Preparing for the boring-math-abstract-algebra PyPI 2.1.0 release,
decided it was time for Boring Math 2.2.0 and Pythonic FP 3.4.0
coordinated Releases.

boring-math-abstract-algebra/src 0.1.0 -> 2.1.0
boring-math-number-theory/src 2.0.0 -> 2.0.1

### PYPI Boring Math Release 2.1.0 - 2025-12-02

Initial released project boring-math-abstract-algebra 0.1.0 to PyPI.

### Update - 2025-12-05

Began work on boring-math-abstract-algebra tentative PyPI 1.1.0 version.

### Update - 2025-10-18

Plumbed in boring-math-abstract-algebra docs and integrated into
homepage.

### PyPI Boring Math release 2.0.1 - 2025-10-12

Minor homepage consistency changes with Pythonic FP.

### PyPI Boring Math release 2.0.0 - 2025-10-11

Decided to make this a consistent coordinated release anyway. I want to
get the documentation in a more or less final structural form so that I
can concentrate on further software development.

Updated for boring-math-recursive-functions (API changes - minor bump)
First release boring-math-special-functions (still empty shell - patch bump)

| PyPI and GitHub Name | Version |
|:-------------------- |:-------:| 
| boring-math-combinatorics | 2.0.0 |
| boring-math-number-theory | 2.0.0 |
| boring-math-probability-distributions | 0.8.1 |
| boring-math-pythagorean-triples | 0.8.3 |
| boring-math-recursive-functions | 1.0.0 |
| boring-math-special-functions | 0.1.0 |

### PyPI Boring Math release 1.2.1 - 2025-10-09

Updated for boring-math-pythagorean-triples 1.8.3

In retrospect, last version bump boring-math should
have been 1.2.0 and not the 1.1.4 version.
      
### PyPI Boring Math release 1.1.4 - 2025-10-09

- released boring-math-combinatorics 2.0.0
- released boring-math-number-theory 2.0.0

### Split up boring-math-integer-math - 2025-10-09

Deprecating boring-math-integer-math, split it into 2 PyPI projects.

- boring-math-combinatorics
- boring-math-number-theory

### Converted from Piccolo to Furo Theme - 2025-10-05

Furo a bit old school, but very readable. Some tweaking will be needed.


### Finished initial Sphinx migration - 2025-10-04

Things are good enough content-wise until I do some real work.

TODO:

- finish Boring Math homepage
- find another Sphinx dark theme
  - Piccolo theme does not make tables, code blocks, and separators stand out too well
  - heard good things about the Furo theme
    - simple, uncluttered design without a lot of built-in components.
    - maximum readability for your content.
    - ability to easily customize colors and fonts using modern CSS variables. 

### Redoing infrastructure - 2025-09-29 

Redoing entire project's infrastructure along the lines of `pythonic-fp`.

- update code
  - no code changes needed for updated version of Pythonic FP
  - removed all `from __future__ import annotation` from the code
    - made the necessary typing changes to accomplish this
    - should not require a bump in major version
- created a Sphinx based homepage for the overall Boring Math effort
  - still need to update to Sphinx the individual Boring Math PyPI projects
  - still need to plumb in the old pdoc documentation
- both Boring Math and Pythonic FP use .github/workflows/static.yml
  - both configured to use GitHub Actions
  - quite a bit of thrashing to get things straightened out

### PyPI Boring Math release 1.1.3 - 2025-08-04

I created a separate CHANGELOG for the `boring_math.special_functions`
package. It is in Markdown format. The entire Boring Math effort and
the special functions package will share the same version number.

I am adopting what I did for for my Pythonic Functional Programming
namespace (pythonic-fp) projects. I will keep the information I maintain
in README files to a minimum and driver Sphinx based documentation based
on the content of docstrings. 

Here is what got installed when I downloaded boring-math namespace packages.

```fish
    $ pip list | grep boring
    boring-math                           1.1.3
    boring-math-integer-math              1.0.2
    boring-math-probability-distributions 0.8.0
    boring-math-pythagorean-triples       0.8.2
    boring-math-recursive-functions       0.8.0

    $ pip list | grep pythonic
    pythonic-fp                           1.1.0
    pythonic-fp-circulararray             5.3.1
    pythonic-fp-fptools                   5.0.0
    pythonic-fp-iterables                 5.0.0
    pythonic-fp-singletons                1.0.0
```

### PyPI releases boring-math & boring-math-integer-math - 2025-08-04

Released boring-math 1.1.2 & boring-math-integer-math 0.8.1. Using these
two to iron out the release process. Still need to bootstrap Sphinx
documentation. As I correct problems with these, I update the rest of
the boring math repos.

### changing namespace to boring-math - 2025-07-30

The boring-math name is not claimed on PyPI. I set up a stub project
under that name like I did with pythonic-fp. I will also move the
recursive-functions project to it. The other 3 will have to wait until
I deploy the next parallel release of my pythonic-fp PyPI projects.

### pythonic-fp migration complete - 2025-07-14 

Migration complete, all dtools PyPI projects and corresponding GitHub
repos have been archived. 

Latest PyPI Releases for

- bm.integer-math 0.7.1
- bm.probability-distributions 0.7.1
- bm.pythagorean-triples 0.6.1
- bm.recursive-functions 0.6.1

Also got rid of links to the old grscheller.bm documentation.

### pythonic-fp migration - 2025-07-13

Migrating dependencies from dtools to pythonic-fp PyPI namespace. Once
completed, I plan to archive my PyPI and GitHub dtools namespace repos.

### Renamed repo - 2025-04-22

This project is a collection of PyPI namespace projects all under
the `bm` namespace name.

Future self: Did not realize at the time that the `bm` name was already
taken on PyPI.

- renamed `grscheller/boring-math-docs` GitHub repo to `grscheller/bm-docs` 
- created this CHANGELOG.md file
- is not associated with
  - either the `https://pypi.org/project/bm` PyPI project
  - or the `https://github.com/cym13/bookmark` GitHub repo
