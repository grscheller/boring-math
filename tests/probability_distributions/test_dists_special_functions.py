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

import pytest
from boring_math.probability_distributions.distributions.beta import Beta
from boring_math.probability_distributions.distributions.poisson import Poisson
from boring_math.special_functions.exponential.exp import exp
from boring_math.special_functions.gamma_family.beta import beta_real
from boring_math.special_functions.gamma_family.gamma import gamma_real


class Test_dists_special_functions:
    """Test probability_distributions against special_functions"""

    def test_beta_pdf(self) -> None:
        """Beta pdf is x^(α-1)·(1-x)^(β-1) / B(α, β)"""
        for a, b in ((2.0, 3.0), (0.5, 0.5), (4.0, 1.5)):
            dist = Beta(a, b)
            for x in (0.1, 0.25, 0.5, 0.75, 0.9):
                expected = x ** (a - 1) * (1 - x) ** (b - 1) / beta_real(a, b)
                assert dist.pdf(x) == pytest.approx(expected, rel=1e-9)

    def test_beta_cdf_endpoints(self) -> None:
        """Beta cdf runs from 0 to 1 over its sample space"""
        dist = Beta(2.0, 3.0)
        assert dist.cdf(0.0) == pytest.approx(0.0, abs=1e-12)
        assert dist.cdf(1.0) == pytest.approx(1.0, abs=1e-6)

    def test_poisson_pdf(self) -> None:
        """Poisson pdf is λ^k·e^(-λ) / Γ(k+1)"""
        for lam in (0.5, 1.0, 3.0, 7.5):
            dist = Poisson(lam)
            for k in range(15):
                expected = lam**k * exp(-lam) / gamma_real(k + 1.0)
                assert dist.pdf(k) == pytest.approx(expected, rel=1e-9)
