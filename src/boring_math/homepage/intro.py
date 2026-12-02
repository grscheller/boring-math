"""
A collection of my mathematical hobby projects. The name "Daddy's
Boring Math Library" was suggested by my then 13 year old daughter
Mary.

Below is a clickable dependency graph for the PyPI projects making up
the overall effort. Click each node for more information on each
Boring Math PyPI project.

.. graphviz::
    :caption: Arrows point from each Boring Math project to its
              dependencies. Heavy arrows link Boring Math projects.
              Click any node for more information.

    digraph BoringMath {
        bgcolor="#957fb8";
        rankdir=LR; nodesep=0.25; ranksep=0.9;
        node [style=filled, fillcolor="#181616", fontcolor="#dcd7ba",
              color="#181616", target="_top"];
        edge [color="#4b4266", penwidth=1];

        abstract_algebra          [label="abstract-algebra",          URL="https://grscheller.github.io/boring-math-abstract-algebra/", tooltip="boring-math-abstract-algebra"];
        combinatorics             [label="combinatorics",             URL="https://grscheller.github.io/boring-math-combinatorics/", tooltip="boring-math-combinatorics"];
        number_theory             [label="number-theory",             URL="https://grscheller.github.io/boring-math-number-theory/", tooltip="boring-math-number-theory"];
        probability_distributions [label="probability-distributions", URL="https://grscheller.github.io/boring-math-probability-distributions/", tooltip="boring-math-probability-distributions"];
        pythagorean_triples       [label="pythagorean-triples",       URL="https://grscheller.github.io/boring-math-pythagorean-triples/", tooltip="boring-math-pythagorean-triples"];
        recursive_functions       [label="recursive-functions",       URL="https://grscheller.github.io/boring-math-recursive-functions/", tooltip="boring-math-recursive-functions"];
        special_functions         [label="special-functions",         URL="https://grscheller.github.io/boring-math-special-functions/", tooltip="boring-math-special-functions"];

        subgraph cluster_pythonic_fp {
            label="Pythonic FP"; URL="https://grscheller.github.io/pythonic-fp/"; target="_top";
            style=dashed; penwidth=2.5; color="#181616"; fontcolor="#181616"; labelloc=b;
            node [shape=box, style="filled,dashed", penwidth=2, fillcolor="#957fb8", fontcolor="#181616"];
            fp_circulararray [label="circulararray", URL="https://grscheller.github.io/pythonic-fp-circulararray/", tooltip="pythonic-fp-circulararray"];
            fp_fptools       [label="fptools",       URL="https://grscheller.github.io/pythonic-fp-fptools/", tooltip="pythonic-fp-fptools"];
            fp_iterables     [label="iterables",     URL="https://grscheller.github.io/pythonic-fp-iterables/", tooltip="pythonic-fp-iterables"];
        }

        subgraph cluster_stdlib {
            label="Python standard library"; URL="https://docs.python.org/3/library/"; target="_top";
            style=dotted; penwidth=2.5; color="#181616"; fontcolor="#181616"; labelloc=b;
            node [shape=box, style="filled,dotted", penwidth=2, fillcolor="#957fb8", fontcolor="#181616"];
            std_abc   [label="abc",   URL="https://docs.python.org/3/library/abc.html", tooltip="abc"];
            std_cmath [label="cmath", URL="https://docs.python.org/3/library/cmath.html", tooltip="cmath"];
            std_math  [label="math",  URL="https://docs.python.org/3/library/math.html", tooltip="math"];
            std_sys   [label="sys",   URL="https://docs.python.org/3/library/sys.html", tooltip="sys"];
        }

        matplotlib [label="matplotlib (third party)", shape=box,
                    style="filled,dashed", penwidth=2, fillcolor="#957fb8",
                    fontcolor="#181616", URL="https://matplotlib.org/", tooltip="matplotlib"];

        abstract_algebra          -> fp_fptools;
        abstract_algebra          -> std_abc;
        combinatorics             -> number_theory [color="#000000", penwidth=3];
        combinatorics             -> fp_circulararray;
        combinatorics             -> fp_iterables;
        number_theory             -> fp_circulararray;
        number_theory             -> fp_iterables;
        probability_distributions -> special_functions [color="#000000", penwidth=3];
        probability_distributions -> fp_fptools;
        probability_distributions -> fp_iterables;
        probability_distributions -> matplotlib;
        probability_distributions -> std_abc;
        probability_distributions -> std_math;
        probability_distributions -> std_sys;
        pythagorean_triples       -> number_theory [color="#000000", penwidth=3];
        pythagorean_triples       -> std_sys;
        recursive_functions       -> fp_iterables;
        recursive_functions       -> std_sys;
        special_functions         -> std_cmath;
        special_functions         -> std_math;
    }

Installation
------------

Boring Math requires Python 3.14 or later. Install each project you
need from PyPI, for example:

.. code-block:: console

    $ pip install boring-math-number-theory

Or, in a uv-managed project:

.. code-block:: console

    $ uv add boring-math-number-theory

Each project brings along only the Boring Math and Pythonic FP
projects it depends on.

.. note::

    Do not install the ``boring-math`` package itself. It exists only
    to host this homepage and the integration tests.

Versioning
----------

All Boring Math projects share a major version number, currently 5,
and projects within the same major version work together. Constrain
each dependency to the current major version, for example
``boring-math-number-theory>=5.0,<6``. See :doc:`development` for the
full versioning policy.

"""
