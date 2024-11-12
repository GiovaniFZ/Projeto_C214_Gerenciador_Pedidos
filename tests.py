import unittest
from manager.manager import Manage
from HtmlTestRunner import HTMLTestRunner

class TestClass(unittest.TestCase):
    
    # Positive tests
    def test_correct_age(self):
        name = 'Giovani'
        age = 12
        register = 123
        month_value = 12.50
        manager = Manage(name, age, register, month_value)
        self.assertEqual(manager.checkAge(), 12)
        
    def test_name(self):
        name = 'Giovani'
        age = 12
        register = 123
        month_value = 12.50
        manager = Manage(name, age, register, month_value)
        self.assertEqual(manager.checkName(), 'Giovani')
        
    def test_register(self):
        manager = Manage(name='Giovani', age=12, register=123, month_value=12.50)
        self.assertEqual(manager.checkRegister(), 123)
        
    def test_value(self):
        manager = Manage(name='Giovani', age=12, register=123, month_value=12.50)
        self.assertEqual(manager.checkValue(), 12.50)

    # Negative tests
    def test_incorrect_age(self):
        manager = Manage(name='Giovani', age=15, register=123, month_value=12.50)
        self.assertNotEqual(manager.checkAge(), 12)
        
    def test_negative_age(self):
        name = 'Giovani'
        age = -12
        register = 123
        value = 12.50
        manager = Manage(name, age, register, value)
        self.assertEqual('Negative age!', manager.checkAge())
        
    def test_empty_name(self):
        name = ''  # Nome vazio
        age = 12
        register = 123
        value = 12.50
        manager = Manage(name, age, register, value)
        self.assertEqual('Name is too small!', manager.checkName())

    def test_name_first_letter_capital(self):
        name = 'giovani'
        age = 12
        register = 123
        value = 12.50
        manager = Manage(name, age, register, value)
        self.assertEqual(manager.checkName(), "First letter must be capital!")

    def test_incorrect_register(self):
        name = 'Giovani'
        age = 12
        register = 456
        value = 12.50
        manager = Manage(name, age, register, value)
        self.assertNotEqual(manager.checkRegister(), 123)

    def test_incorrect_value(self):
        name = 'Giovani'
        age = 12
        register = 123
        value = 15.00
        manager = Manage(name, age, register, value)
        self.assertNotEqual(manager.checkValue(), 12.50)

    def test_zero_value(self):
        name = 'Giovani'
        age = 12
        register = 123
        value = 0.0
        manager = Manage(name, age, register, value)
        self.assertEqual(manager.checkValue(), 0.0)

if __name__ == '__main__':
    with open("test_report.html", "w") as f:
        runner = HTMLTestRunner(stream=f, report_title="Test Report")
        unittest.main(testRunner=runner)
