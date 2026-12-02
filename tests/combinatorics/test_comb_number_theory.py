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

from boring_math.combinatorics import comb, perm
from boring_math.number_theory import gcd, primes


class Test_comb_number_theory:
    """Test combinatorics against number_theory"""

    def test_prime_divides_interior_binomials(self) -> None:
        """A prime p divides comb(p, k) for 0 < k < p"""
        for p in primes(2, 200):
            for k in range(1, p):
                assert comb(p, k) % p == 0

    def test_perm_is_comb_times_factorial(self) -> None:
        """perm(n, m) == comb(n, m) * perm(m, m)"""
        for n in range(40):
            for m in range(n + 1):
                assert perm(n, m) == comb(n, m) * perm(m, m)

    def test_adjacent_binomials_share_factors(self) -> None:
        """gcd of comb(n, k) and comb(n, k+1) divides both"""
        for n in range(2, 60):
            for k in range(n):
                a, b = comb(n, k), comb(n, k + 1)
                g = gcd(a, b)
                assert a % g == 0 and b % g == 0
