# Automação Selenium - DemoQA

## 1. Criar ambiente virtual

python -m venv venv
source venv/bin/activate   # mac/linux
venv\Scripts\activate     # windows

## 2. Instalar dependências

pip install -r requirements.txt

## 3. Executar os testes

pytest -v

## 4. Gerar relatório HTML

pytest -v --html=report.html
