# tests/e2e/test_e2e.py

import pytest


@pytest.mark.e2e
def test_hello_world(page, fastapi_server):
    """Test that the homepage displays the Hello World heading."""
    page.goto('http://localhost:8000')
    assert page.inner_text('h1') == 'Hello World'


@pytest.mark.e2e
def test_page_title(page, fastapi_server):
    """Test that the page title is correct."""
    page.goto('http://localhost:8000')
    assert 'Calculator' in page.title()


@pytest.mark.e2e
def test_calculator_inputs_present(page, fastapi_server):
    """Test that both number input fields exist on the page."""
    page.goto('http://localhost:8000')
    assert page.locator('#a').is_visible()
    assert page.locator('#b').is_visible()


@pytest.mark.e2e
def test_calculator_buttons_present(page, fastapi_server):
    """Test that all four operation buttons are visible."""
    page.goto('http://localhost:8000')
    for label in ['Add', 'Subtract', 'Multiply', 'Divide']:
        assert page.locator(f'button:text("{label}")').is_visible()


@pytest.mark.e2e
def test_calculator_add(page, fastapi_server):
    """Test that adding 10 + 5 displays 'Calculation Result: 15'."""
    page.goto('http://localhost:8000')
    page.fill('#a', '10')
    page.fill('#b', '5')
    page.click('button:text("Add")')
    page.wait_for_selector('#result:not(:empty)')
    assert page.inner_text('#result') == 'Calculation Result: 15'


@pytest.mark.e2e
def test_calculator_subtract(page, fastapi_server):
    """Test that subtracting 10 - 3 displays 'Calculation Result: 7'."""
    page.goto('http://localhost:8000')
    page.fill('#a', '10')
    page.fill('#b', '3')
    page.click('button:text("Subtract")')
    page.wait_for_selector('#result:not(:empty)')
    assert page.inner_text('#result') == 'Calculation Result: 7'


@pytest.mark.e2e
def test_calculator_multiply(page, fastapi_server):
    """Test that multiplying 6 * 7 displays 'Calculation Result: 42'."""
    page.goto('http://localhost:8000')
    page.fill('#a', '6')
    page.fill('#b', '7')
    page.click('button:text("Multiply")')
    page.wait_for_selector('#result:not(:empty)')
    assert page.inner_text('#result') == 'Calculation Result: 42'


@pytest.mark.e2e
def test_calculator_divide(page, fastapi_server):
    """Test that dividing 20 / 4 displays 'Calculation Result: 5'."""
    page.goto('http://localhost:8000')
    page.fill('#a', '20')
    page.fill('#b', '4')
    page.click('button:text("Divide")')
    page.wait_for_selector('#result:not(:empty)')
    assert page.inner_text('#result') == 'Calculation Result: 5'


@pytest.mark.e2e
def test_calculator_divide_by_zero(page, fastapi_server):
    """Test that dividing by zero shows the appropriate error message."""
    page.goto('http://localhost:8000')
    page.fill('#a', '10')
    page.fill('#b', '0')
    page.click('button:text("Divide")')
    page.wait_for_selector('#result:not(:empty)')
    assert page.inner_text('#result') == 'Error: Cannot divide by zero!'


@pytest.mark.e2e
def test_calculator_add_negative_numbers(page, fastapi_server):
    """Test that adding negative numbers works correctly."""
    page.goto('http://localhost:8000')
    page.fill('#a', '-5')
    page.fill('#b', '-3')
    page.click('button:text("Add")')
    page.wait_for_selector('#result:not(:empty)')
    assert page.inner_text('#result') == 'Calculation Result: -8'


@pytest.mark.e2e
def test_calculator_multiply_by_zero(page, fastapi_server):
    """Test that multiplying by zero returns zero."""
    page.goto('http://localhost:8000')
    page.fill('#a', '999')
    page.fill('#b', '0')
    page.click('button:text("Multiply")')
    page.wait_for_selector('#result:not(:empty)')
    assert page.inner_text('#result') == 'Calculation Result: 0'


@pytest.mark.e2e
def test_calculator_result_updates_on_new_operation(page, fastapi_server):
    """Test that the result updates correctly when a new operation is performed."""
    page.goto('http://localhost:8000')
    page.fill('#a', '2')
    page.fill('#b', '3')
    page.click('button:text("Add")')
    page.wait_for_selector('#result:not(:empty)')
    first_result = page.inner_text('#result')
    assert '5' in first_result

    page.fill('#a', '10')
    page.fill('#b', '2')
    page.click('button:text("Multiply")')
    page.wait_for_function("document.getElementById('result').innerText.includes('20')")
    assert page.inner_text('#result') == 'Calculation Result: 20'
