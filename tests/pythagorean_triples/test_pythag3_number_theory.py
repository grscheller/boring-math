# Copyright 2026 Geoffrey R. Scheller
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from boring_math.number_theory import gcd, iSqrt, isSqr
from boring_math.pythagorean_triples.pythag3 import Pythag3


class Test_pythag3_number_theory:
    """Test pythagorean_triples against number_theory"""

    def test_triples_are_primitive_and_pythagorean(self) -> None:
        """Every generated triple is primitive and satisfies a² + b² = c²"""
        triples = list(Pythag3().triples(3, 100))
        assert (3, 4, 5) in triples
        assert (20, 21, 29) in triples
        for a, b, c in triples:
            assert a * a + b * b == c * c
            assert gcd(a, b) == 1
            assert isSqr(a * a + b * b)
            assert iSqrt(a * a + b * b) == c
