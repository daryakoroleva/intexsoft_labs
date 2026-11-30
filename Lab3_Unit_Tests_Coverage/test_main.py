import pytest

from main import (
    add_product,
    apply_coupon,
    apply_threshold_discount,
    final_price,
    subtotal,
)


class TestAddProduct:
    def test_add_valid_product(self):
        order = []
        add_product(order, 10.5)
        assert order == [10.5]

    def test_add_zero_price(self):
        order = []
        add_product(order, 0.0)
        assert order == [0.0]

    def test_add_multiple_products(self):
        order = [1.0]
        add_product(order, 2.0)
        add_product(order, 3.0)
        assert order == [1.0, 2.0, 3.0]

    def test_add_negative_price_raises(self):
        order = []
        with pytest.raises(ValueError, match="price must be >= 0"):
            add_product(order, -0.01)
        assert order == []


class TestSubtotal:
    def test_empty_order(self):
        assert subtotal([]) == 0

    def test_single_item(self):
        assert subtotal([42.5]) == 42.5

    def test_multiple_items(self):
        assert subtotal([10.0, 20.0, 5.5]) == 35.5


class TestApplyCoupon:
    def test_zero_percent(self):
        assert apply_coupon(100.0, 0.0) == 100.0

    def test_full_discount(self):
        assert apply_coupon(100.0, 100.0) == 0.0

    def test_typical_discount(self):
        assert apply_coupon(200.0, 10.0) == pytest.approx(180.0)

    def test_negative_percent_raises(self):
        with pytest.raises(ValueError, match="percent must be in \\[0, 100\\]"):
            apply_coupon(100.0, -1.0)

    def test_percent_above_100_raises(self):
        with pytest.raises(ValueError, match="percent must be in \\[0, 100\\]"):
            apply_coupon(100.0, 101.0)

    def test_zero_subtotal(self):
        assert apply_coupon(0.0, 25.0) == 0.0


class TestApplyThresholdDiscount:
    def test_below_threshold_no_discount(self):
        assert apply_threshold_discount(99.99, 100.0, 5.0) == 99.99

    def test_at_threshold_applies_discount(self):
        assert apply_threshold_discount(100.0, 100.0, 5.0) == pytest.approx(95.0)

    def test_above_threshold_applies_discount(self):
        assert apply_threshold_discount(200.0, 100.0, 10.0) == pytest.approx(180.0)

    def test_invalid_percent_propagates(self):
        with pytest.raises(ValueError, match="percent must be in \\[0, 100\\]"):
            apply_threshold_discount(200.0, 100.0, 150.0)


class TestFinalPrice:
    def test_default_parameters_no_discount(self):
        # subtotal 50 < threshold 100, coupon 0 => 50
        assert final_price([20.0, 30.0]) == pytest.approx(50.0)

    def test_default_threshold_discount_applies(self):
        # subtotal 120, coupon 0, >= 100 => 5% off => 114
        assert final_price([60.0, 60.0]) == pytest.approx(114.0)

    def test_coupon_and_threshold(self):
        # base 200, coupon 10% => 180, threshold 100 met => 5% off => 171
        assert final_price([100.0, 100.0], coupon_percent=10.0) == pytest.approx(171.0)

    def test_coupon_makes_below_threshold(self):
        # base 120, coupon 20% => 96, threshold 100 not met => 96
        assert final_price([120.0], coupon_percent=20.0) == pytest.approx(96.0)

    def test_empty_order(self):
        assert final_price([]) == 0.0

    def test_custom_threshold_and_percent(self):
        result = final_price([50.0, 50.0], coupon_percent=0.0, threshold=80.0, threshold_percent=10.0)
        assert result == pytest.approx(90.0)

    def test_invalid_coupon_raises(self):
        with pytest.raises(ValueError):
            final_price([10.0], coupon_percent=-5.0)

    def test_invalid_threshold_percent_raises(self):
        with pytest.raises(ValueError):
            final_price([200.0], threshold_percent=101.0)
