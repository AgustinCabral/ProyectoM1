import pytest
from finance import (
    calculate_compound_interest,
    calculate_annuity_payment,
    calculate_internal_rate_of_return
)


# ============================================
# Tests para calculate_compound_interest
# ============================================

class TestCompoundInterest:
    """Pruebas para la función de interés compuesto."""

    def test_compound_interest_normal_case(self):
        """Test 1: Caso normal con valores típicos."""
        # Principal: 1000, tasa: 5%, períodos: 10
        result = calculate_compound_interest(1000, 0.05, 10)
        assert round(result, 2) == 1628.89

    def test_compound_interest_one_period(self):
        """Test 2: Un solo período de capitalización."""
        result = calculate_compound_interest(1000, 0.10, 1)
        assert result == 1100.0

    def test_compound_interest_zero_rate(self):
        """Test 3: Caso extremo - tasa de interés cero."""
        result = calculate_compound_interest(1000, 0, 10)
        assert result == 1000.0

    def test_compound_interest_zero_periods(self):
        """Test 4: Caso extremo - cero períodos."""
        result = calculate_compound_interest(1000, 0.05, 0)
        assert result == 1000.0

    def test_compound_interest_high_rate(self):
        """Test 5: Caso extremo - tasa de interés muy alta (100%)."""
        result = calculate_compound_interest(1000, 1.0, 3)
        assert result == 8000.0  # 1000 * 2^3

    def test_compound_interest_small_principal(self):
        """Test 6: Principal muy pequeño."""
        result = calculate_compound_interest(0.01, 0.05, 10)
        assert round(result, 4) == 0.0163


# ============================================
# Tests para calculate_annuity_payment
# ============================================

class TestAnnuityPayment:
    """Pruebas para la función de pago de anualidad."""

    def test_annuity_payment_normal_case(self):
        """Test 7: Caso normal - préstamo típico."""
        # Préstamo de 10000, tasa 5%, 12 períodos
        result = calculate_annuity_payment(10000, 0.05, 12)
        assert round(result, 2) == 1128.25

    def test_annuity_payment_zero_rate(self):
        """Test 8: Caso especial - tasa cero (pago simple)."""
        result = calculate_annuity_payment(1200, 0, 12)
        assert result == 100.0

    def test_annuity_payment_one_period(self):
        """Test 9: Un solo período de pago."""
        result = calculate_annuity_payment(1000, 0.10, 1)
        assert round(result, 2) == 1100.0

    def test_annuity_payment_high_rate(self):
        """Test 10: Caso extremo - tasa muy alta."""
        result = calculate_annuity_payment(1000, 0.50, 5)
        assert round(result, 2) == 575.83

    def test_annuity_payment_many_periods(self):
        """Test 11: Muchos períodos (hipoteca a 30 años = 360 meses)."""
        # Aproximación mensual: tasa anual 6% -> mensual ~0.5%
        result = calculate_annuity_payment(200000, 0.005, 360)
        assert round(result, 2) == 1199.10


# ============================================
# Tests para calculate_internal_rate_of_return
# ============================================

class TestInternalRateOfReturn:
    """Pruebas para la función de TIR."""

    def test_irr_normal_case(self):
        """Test 12: Caso normal con flujos de caja típicos."""
        cash_flows = [-1000, 300, 400, 500, 600]
        result = calculate_internal_rate_of_return(cash_flows)
        # TIR aproximada ~25%
        assert 0.20 < result < 0.30

    def test_irr_break_even(self):
        """Test 13: Caso donde se recupera exactamente la inversión."""
        cash_flows = [-1000, 500, 500]
        result = calculate_internal_rate_of_return(cash_flows)
        # TIR debería ser cercana a 0
        assert -0.05 < result < 0.05

    def test_irr_high_return(self):
        """Test 14: Inversión con retorno muy alto."""
        cash_flows = [-100, 200, 300]
        result = calculate_internal_rate_of_return(cash_flows)
        # TIR muy alta
        assert result > 1.0

    def test_irr_single_return(self):
        """Test 15: Un solo flujo de retorno."""
        cash_flows = [-1000, 1500]
        result = calculate_internal_rate_of_return(cash_flows)
        # TIR = 50%
        assert round(result, 2) == 0.50

    def test_irr_zero_derivative(self):
        """Test 16: Caso extremo - derivada cero (todos flujos iguales a cero excepto el primero)."""
        # Cuando todos los flujos después del primero son 0, la derivada será 0
        cash_flows = [-1000, 0, 0, 0]
        result = calculate_internal_rate_of_return(cash_flows, iterations=10)
        # La función debe retornar sin error cuando derivative == 0
        assert result is not None