"""
Test suite for the Calculator class.
"""

import pytest

from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (-1_000_000, 0, -1_000_000),
            (1_000_000, 0, 1_000_000),
            (0, -1_000_000, -1_000_000),
            (0, 1_000_000, 1_000_000),
        ],
    )
    def test_add_accepts_input_limits(self, a, b, expected):
        """Both operands may equal either inclusive limit."""
        calc = Calculator()

        assert calc.add(a, b) == expected

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 4
        expected = 6

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 6
        b = 3
        expected = 18

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 7
        b = 2
        expected = 3.5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_by_zero(self):
        """Reject division by zero."""
        calc = Calculator()

        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(10, 0)


@pytest.mark.parametrize(
    "operation",
    [
        Calculator.add,
        Calculator.subtract,
        Calculator.multiply,
        Calculator.divide,
    ],
)
@pytest.mark.parametrize(
    "a, b, invalid_operand",
    [
        (1_000_001, 5, "a"),
        (-1_000_001, 5, "a"),
        (5, 1_000_001, "b"),
        (5, -1_000_001, "b"),
    ],
)
def test_invalid_input(operation, a, b, invalid_operand):
    """Each operation should identify the operand outside the allowed range."""
    calc = Calculator()
    expected = f"Input {invalid_operand} is out of range"

    with pytest.raises(InvalidInputException) as error:
        operation(calc, a, b)

    assert str(error.value) == expected
