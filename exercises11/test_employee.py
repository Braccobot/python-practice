from employee import Employee
import pytest

@pytest.fixture
def employee():
    employee = Employee('Mario', 'Mario', 420_000)
    return employee

def test_give_default_raise(employee):
    employee.give_raise()
    assert employee.salary == 425_000

def test_give_custom_raise(employee):
    employee.give_raise(10_000)
    assert employee.salary == 430_000