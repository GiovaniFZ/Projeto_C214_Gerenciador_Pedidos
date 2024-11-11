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
        self.assertEqual(manager.checkAge(), 12.50)
        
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

    def test_incorrect_age(self):
        manager = Manage(name='Giovani', age=15, register=123, month_value=12.50)
        self.assertNotEqual(manager.checkAge(), 12)  # Esperando que a idade 15 não seja igual a 12

    # Teste para validar todos os atributos
    def test_full_registration(self):
        manager = Manage(name='Giovani', age=12, register=123, month_value=12)
        self.assertEqual(manager.checkName(), 'Giovani')
        self.assertEqual(manager.checkAge(), 12)
        self.assertEqual(manager.checkRegister(), 123)
        self.assertEqual(manager.checkValue(), 12.50)

    def test_negative_age(self):
        name = 'Giovani'
        age = -12  # Idade inválida
        register = 123
        value = 12.50
        manager = Manage(name, age, register, value)
        self.assertRaises(ValueError, manager.checkAge)  # Espera-se que um ValueError seja lançado

    # Teste negativo para nome vazio
    def test_empty_name(self):
        name = ''  # Nome vazio
        age = 12
        register = 123
        value = 12.50
        manager = Manage(name, age, register, value)
        self.assertRaises(ValueError, manager.checkName)

if __name__ == '__main__':
    with open("test_report.html", "w") as f:
        runner = HTMLTestRunner(stream=f, report_title="Test Report")
        unittest.main(testRunner=runner)