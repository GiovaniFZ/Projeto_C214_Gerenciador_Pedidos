# Projeto de Gerenciamento

Este projeto implementa uma classe Manage em Python, que inclui métodos para gerenciar informações de uma pessoa, como nome, idade, registro, e valor mensal. Os testes unitários foram desenvolvidos utilizando o módulo unittest, e o relatório é gerado em HTML usando HtmlTestRunner.

# Pré-requisitos
Python 3.8+: Certifique-se de ter o Python 3.8 ou superior instalado em seu sistema.
Git (opcional): Para clonar o repositório (ou baixe diretamente o código em um arquivo zip).

# Instalação
# 1- Clone o Repositório 

git clone https://github.com/GiovaniFZ/Projeto_C214_Teoria

cd seu-repositorio

# 2- Instale as Dependências

Use o pip para instalar as dependências do projeto, incluindo o HtmlTestRunner:

pip install -r requirements.txt


# Executando os Testes
Os testes são escritos com a biblioteca unittest e o HtmlTestRunner para gerar um relatório HTML.

Para executar os testes:
Execute o Arquivo de Testes a partir do diretório raiz do projeto, execute o seguinte comando para rodar os testes e gerar o relatório HTML:

python -m unittest tests/test_manager.py

Esse comando executará os testes e criará uma pasta reports onde será gerado o relatório HTML do HtmlTestRunner.

# Visualizar o Relatório HTML

Após a execução dos testes, acesse o relatório HTML localizado na pasta reports. Abra o arquivo .html gerado para visualizar o relatório dos testes.
Exemplo de Uso
O código a seguir mostra como instanciar a classe Manage e utilizar o método checkAge():

from manager.manager import Manage

# Cria uma instância da classe Manage
manager = Manage(name='Giovani', age=12, register=123, month_value=12.50)

# Verifica a idade e exibe o valor mensal
print(manager.checkAge())  # Saída esperada: 12.50
Estrutura do Teste
O arquivo test_manager.py inclui uma série de testes, como mostrado no exemplo abaixo:

import unittest
from manager.manager import Manage
from HtmlTestRunner import HTMLTestRunner

class TestClass(unittest.TestCase):
    
    # Teste positivo: verifica se a idade está correta
    def test_correct_age(self):
        name = 'Giovani'
        age = 12
        register = 123
        month_value = 12.50
        manager = Manage(name, age, register, month_value)
        self.assertEqual(manager.checkAge(), 12.50)

if __name__ == "__main__":
    unittest.main(testRunner=HTMLTestRunner(output='reports'))
Esse arquivo de teste define casos de teste para a classe Manage e usa o HTMLTestRunner para gerar relatórios.

Licença
Este projeto é distribuído sob a licença MIT. Consulte o arquivo LICENSE para obter mais detalhes.
