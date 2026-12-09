import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))

from seedkey_ref import ROUNDS, calc_key, calc_key_source, key_bytes  # noqa: E402


class TestSeedKey:
    def test_rounds_constant_matches_source(self):
        assert ROUNDS == 109

    @pytest.mark.parametrize("seed", [0x00000000, 0x00000001, 0x80000000, 0xDEADBEEF, 0x12345678, 0xFFFFFFFF])
    def test_capl_algorithm_matches_source_lower_32_bits(self, seed):
        seed_bytes = [(seed >> 24) & 0xFF, (seed >> 16) & 0xFF, (seed >> 8) & 0xFF, seed & 0xFF]
        assert calc_key(seed) == calc_key_source(seed_bytes) & 0xFFFFFFFF

    def test_zero_seed_gives_zero_key(self):
        assert calc_key(0) == 0

    def test_key_bytes_msb_first(self):
        assert key_bytes(0xA1B710A6) == [0xA1, 0xB7, 0x10, 0xA6]

    def test_source_sample_value_is_consistent_with_request_bytes(self):
        # Sample stored in the source: seed_x = 9430799125805732006 -> PDU [0x27, 4, 161, 183, 16, 166]
        assert key_bytes(9430799125805732006 & 0xFFFFFFFF) == [161, 183, 16, 166]
