import unittest
from unittest.mock import patch
import hashlib

from native_derivative_bridge import source


class NativeDerivativeBridgeTests(unittest.TestCase):
    def test_changed_source_and_order_rejected(self):
        with self.assertRaisesRegex(ValueError, 'source differs'):
            source(b'changed upstream', 2)
        with self.assertRaisesRegex(ValueError, 'Order'):
            source(b'changed upstream', 3)

    def test_unique_routine_required_and_arithmetic_preserved(self):
        data = b'''! copyright fixture
MODULE sctk_ini_delta
contains
SUBROUTINE calc_d_xi_q()
 print *, 'exact fixture arithmetic'
END SUBROUTINE calc_d_xi_q
end module
'''
        with patch('native_derivative_bridge.SHA256', hashlib.sha256(data).hexdigest()):
            generated = source(data, 2)
            self.assertIn(" print *, 'exact fixture arithmetic'", generated)
            self.assertTrue(generated.startswith('! copyright fixture\n'))
            self.assertEqual(generated.count('SUBROUTINE calc_d_xi_q()'), 1)
        bad = b'module sctk_ini_delta\nend module\n'
        with patch('native_derivative_bridge.SHA256', hashlib.sha256(bad).hexdigest()):
            with self.assertRaisesRegex(ValueError, 'Unique'):source(bad, 2)
